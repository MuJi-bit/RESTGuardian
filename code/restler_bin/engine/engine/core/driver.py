# Copyright (c) Microsoft Corporation.
# Licensed under the MIT License.

""" Implements core sequence generation logic. """
from __future__ import print_function
import sys, os
import traceback
import copy
import time
import inspect
import itertools
import functools
import multiprocessing
from multiprocessing.dummy import Pool as ThreadPool
from collections import deque
import re
from random import Random
import random

from restler_settings import Settings
from restler_settings import TokenAuthMethod
import utils.logger as logger
from utils.logging.trace_db import SequenceTracker, get_sequences_from_db
import utils.saver as saver
import utils.formatting as formatting
import engine.dependencies as dependencies
import engine.core.sequences as sequences
import engine.core.requests as requests
import engine.primitives as primitives
import engine.core.fuzzing_monitor as fuzzing_monitor
from engine.core.fuzzing_requests import FuzzingRequestCollection
from engine.core.requests import GrammarRequestCollection
from engine.core.requests import FailureInformation
from engine.core.request_utilities import execute_token_refresh
from engine.core.request_utilities import get_hostname_from_line
from engine.core.fuzzing_monitor import Monitor
from engine.errors import TimeOutException
from engine.errors import ExhaustSeqCollectionException
from engine.errors import InvalidDictionaryException
from engine.transport_layer import messaging
from utils.logger import raw_network_logging as RAW_LOGGING

from engine.core.tree import _init_APItree_, prepare_phase2_branch_plans, initialize_runtime_dependencies, update_mab_scores
# PPO modules are imported lazily (inside Phase 3) to avoid crashing
# when torch/NumPy is unavailable. Phase 1 & Phase 2 run without PPO.

def validate_dependencies(consumer_req, producer_seq):
    """ Validates that the dependencies required by a consumer are a subset of
    those produced by a set of requests. This routine is useful to decide whether
    it is reasonable to append a request at the end of a sequence or not.

    @param consumer_req: A request.
    @type  consumer_req: Request class object.
    @param producer_seq: A sequence.
    @type  producer_seq: Sequence class object.

    @return: True if producer sequence satisfies consumer request's dependencies.
    @rtype : Bool

    """
    producer_requests = []
    for req in producer_seq:
        producer_requests.extend(req.produces)
    return consumer_req.consumes <= set(producer_requests)


def extend(seq_collection, fuzzing_requests, lock, random_gen):
    """ Extends each sequence currently present in collection by any request
    from request collection whose dependencies can be resolved if appended at
    the end of the target sequence.

    @param seq_collection: List of sequences in sequence collection.
    @type  seq_collection: List
    @param fuzzing_requests: The collection of requests to fuzz.
    @type  fuzzing_requests: FuzzingRequestCollection.
    @param lock: Lock object used for sync of more than one fuzzing jobs.
    @type  lock: thread.Lock object
    @param seq_constraints: List of sequences with which to constrain when extending.
    @type  seq_constraints: List

    @return: The list of newly enxtended sequences.
    @rtype : List

    """
    prev_len = len(seq_collection)
    extended_requests = []

    # The functions that access the monitor of renderings (e.g.,
    # "is_fully_rendered_request" and "num_fully_rendered_requests") answer
    # based on the latest _completed_ generation and the internal
    # counter that tracks the latest completed fuzzing generation is increased
    # after the end of @function render. However, inside the driver main-loop we
    # first run @function extend (since initially we start by an empty
    # sequence) and then run @function render, and thus, we need to temporarily
    # increase the generation counter in order to get a proper behaviour
    # when invoking "is_fully_rendered_request" in here after the first iteration
    # of the main-loop.
    Monitor().current_fuzzing_generation += 1

    for req in fuzzing_requests:
        for i in range(prev_len):
            seq = seq_collection[i]

            # Extend sequence collection by adding requests that have
            # valid dependencies and skip the rest
            if not validate_dependencies(req, seq)\
                    and not Settings().ignore_dependencies:
                continue

            extended_requests.append(req)
            req_copy = copy.copy(req)
            req_copy._current_combination_id = 0
            if seq.is_empty_sequence():
                new_seq = sequences.Sequence(req_copy)
            else:
                new_seq = seq + sequences.Sequence(req_copy)

            seq_collection.append(new_seq)

            # In 'quick' modes, append each request to exactly one sequence
            if Settings().fuzzing_mode in \
                    ['bfs-fast', 'bfs-minimal']:
                break

    # See comment above...
    Monitor().current_fuzzing_generation -= 1

    # In case of random walk, truncate sequence collection to
    # one randomly selected sequence
    if Settings().fuzzing_mode == 'random-walk':
        if len(seq_collection) > 0:
            rand_int = random_gen.randint(prev_len, len(seq_collection) - 1)
            return seq_collection[rand_int: rand_int + 1], extended_requests[rand_int: rand_int + 1]
        else:
            return [], []

    # Drop previous generation and keep current extended generation
    return seq_collection[prev_len:], extended_requests


def apply_checkers(checkers, renderings, global_lock):
    """ Calls each enabled checker from a list of Checker objects

    @param checkers: A list of checkers to apply
    @type  checkers: List[Checker]
    @param renderings: Object containing the rendered sequence information
    @type  renderings: RenderedSequence
    @param global_lock: Lock object used for sync of more than one fuzzing jobs.
    @type  global_lock: thread.Lock

    @return: None
    @rtype : None

    """
    for checker in checkers:
        try:
            if checker.enabled:
                RAW_LOGGING(f"Checker: {checker.__class__.__name__} kicks in\n")
                # Clear the sequence trace since each checker will have its own sequence trace
                SequenceTracker.clear_sequence_trace()
                SequenceTracker.set_origin(checker.__class__.__name__)
                checker.apply(renderings, global_lock)
                RAW_LOGGING(f"Checker: {checker.__class__.__name__} kicks out\n")
        except Exception as error:
            print(f"Exception {error!s} applying checker {checker}")
            raise
        finally:
            SequenceTracker.clear_origin()
            SequenceTracker.clear_sequence_trace()


def render_one(seq_to_render, ith, checkers, generation, global_lock, garbage_collector):
    """ Render the specified sequence.

    @param seq_to_render: The sequence to render.
    @type  seq_to_render: Sequence
    @param ith: The position of the target sequence (to be rendered) in the
                    sequence collection.
    @type  ith: Int
    @param checkers: The list of checkers to apply
    @type  checkers: list[Checker]
    @param generation: The fuzzing generation
    @type  generation: Int
    @param global_lock: Lock object used for sync of more than one fuzzing jobs.
    @type  global_lock: thread.Lock object
    @param garbage_collector: Object used to clean up previously created resources.
    @type  garbage_collector: GarbageCollector object

    @return: The list of sequences with valid renderings.
    @rtype : List

    Note: Try ith sequence's template with all posible primitive type value
    combinations and return only renderings (combinations of primitive type
    values) that lead to valid error codes. We keep track of the order of the
    current sequence in the collection using "ith" argument for logging
    purposes.

    """
    # Log memory consumption every hour.
    n_minutes = 60

    # Static variable used for keeping track of the last time memory consumption was printed
    render_one.last_memory_consumption_check = getattr(render_one, 'last_memory_consumption_check', int(time.time()))

    if int(time.time()) - render_one.last_memory_consumption_check > (n_minutes*60):
        logger.print_memory_consumption(GrammarRequestCollection(), Monitor(), Settings().fuzzing_mode, generation)
        render_one.last_memory_consumption_check = int(time.time())

    candidate_values_pool = GrammarRequestCollection().candidate_values_pool
    current_seq = seq_to_render
    current_seq.seq_i = ith
    valid_renderings = []
    prev_renderings = None

    # Try to find one valid rendering.
    n_invalid_renderings = 0
    iteration = 0
    while True:
        # Render on a sequence instance will internally iterate over possible
        # renderings of current sequence until a valid or an invalid combination
        # of values for its primitive types is found -- internal iteration may
        # skip some renderings (that are marked to be skipped according to past
        # failures) -- that's why we put everything in a while.
        renderings = current_seq.render(candidate_values_pool, global_lock)
        # Note that this loop will keep running as long as we hit invalid
        # renderings and we will end up reapplying the leakage rule a billion
        # times for very similar 404s. To control this, when in bfs-cheap, we
        # apply the checkers only on the first invalid rendering.
        if Settings().fuzzing_mode not in ['bfs-cheap', 'bfs-minimal']\
                or renderings.valid or n_invalid_renderings < 1:
            apply_checkers(checkers, renderings, global_lock)

        # If garbage collection must be done after every sequence, apply the garbage collector here.
        # Note: this must be done after applying checkers, since they may re-use the state of the sequence.
        if Settings().run_gc_after_every_sequence:
            garbage_collector.clean_all_objects()

        # If renderings.sequence is None, it means there is nothing left to render or
        # there was an error that prevents further testing, such as an error sending the request.
        if renderings.sequence is None:
            break

        # If in smoke test mode, log the spec coverage for the invalid rendering.
        if Settings().in_smoke_test_mode() and \
                current_seq.last_request._current_combination_id < Settings().max_logged_request_combinations:
            renderings.sequence.last_request.stats.set_all_stats(renderings)
            logger.print_request_coverage(rendered_sequence=renderings, log_rendered_hash=True)

        # Exit after a valid rendering was found
        if renderings.valid:
            break

        # This line will only be reached only if we have an invalid rendering.
        n_invalid_renderings += 1

        # Save the previous rendering in order to log statistics in cases when all renderings
        # were invalid
        prev_renderings = renderings

    # for random-walk and cheap fuzzing, one valid rendering is enough.
    # for directed smoke test mode, only a single valid rendering is needed.
    # For scenario replay mode, only the first rendering should be used
    if Settings().fuzzing_mode in ['random-walk',
                                   'bfs-cheap',
                                   'bfs-minimal',
                                   'directed-smoke-test'] or Settings().in_scenario_replay_mode():
        if renderings.valid:
            valid_renderings.append(renderings.sequence)

        if Settings().fuzzing_mode == 'directed-smoke-test':
            if renderings.sequence is None and renderings.failure_info is not None:
                raise Exception("failure_info is set, but the rendered sequence was not initialized.")

    # bfs needs to be exhaustive to provide full grammar coverage
    elif Settings().fuzzing_mode in ['bfs', 'bfs-fast', 'test-all-combinations']:

        # This loop will iterate over possible remaining renderings of the
        # current sequence.
        while renderings.sequence is not None:
            if renderings.valid:
                valid_renderings.append(renderings.sequence)
            renderings = current_seq.render(candidate_values_pool, global_lock)
            apply_checkers(checkers, renderings, global_lock)

            # If garbage collection must be done after every sequence, apply the garbage collector here.
            # Note: this must be done after applying checkers, since they may re-use the state of the sequence.
            if Settings().run_gc_after_every_sequence:
                garbage_collector.clean_all_objects()

            # If in exhaustive test mode, log the spec coverage.
            if Settings().fuzzing_mode == 'test-all-combinations' and\
                    current_seq.last_request._current_combination_id < Settings().max_logged_request_combinations:
                if renderings and renderings.sequence:
                    renderings.sequence.last_request.stats.set_all_stats(renderings)
                    logger.print_request_coverage(rendered_sequence=renderings, log_rendered_hash=True)
    else:
        print("Unsupported fuzzing_mode:", Settings().fuzzing_mode)
        assert False

    # Release any saved dynamic objects
    dependencies.clear_saved_local_dyn_objects()
    return valid_renderings

def render_parallel(seq_collection, fuzzing_pool, checkers, generation, global_lock, garbage_collector):
    """ Does rendering work in parallel by invoking "render_one" multiple
    times using a pool of python workers. For brevity we skip arguments and
    return types, since they are similar with "render_one".

    Additional arguments:

    @param : A dictionary of sequences already tested, indexed by last request hex definition.  This
             dictionary contains whether or not this sequence was valid when rendered.
    @type  checkers: Dict[str, (int, Sequence)]
    """
    prev_len = len(seq_collection)
    result = fuzzing_pool.starmap(render_one,
                                    [(seq_collection[ith], ith,
                                      checkers, generation, global_lock, garbage_collector
                                     )\
                                    for ith in range(prev_len)])
    seq_collection = list(itertools.chain(*result))

    # Increase internal fuzzing generations' counter. Since the
    # constructor of RequestCollection starts this counter from zero,
    # the counter will be equal to lenght + 1 after the following line.
    Monitor().current_fuzzing_generation += 1

    return seq_collection

def render_sequential(seq_collection, fuzzing_pool, checkers, generation, global_lock, garbage_collector):
    """ Does rendering work sequential by invoking "render_one" multiple
    times. For brevity we skip arguments and return types, since they are
    similar with "render_one".
    """
    prev_len = len(seq_collection)
    for ith in range(prev_len):
        valid_renderings = render_one(seq_collection[ith], ith, checkers, generation, global_lock, garbage_collector)

        # Extend collection by adding all valid renderings
        seq_collection.extend(valid_renderings)

    if len(seq_collection[prev_len:]) == 0:
        raise ExhaustSeqCollectionException("")

    # Increase internal fuzzing generations' counter. Since the
    # constructor of RequestCollection starts this counter from zero,
    # the counter will be equal to length + 1 after the following line.
    Monitor().current_fuzzing_generation += 1

    return seq_collection[prev_len:]

def render_with_cache(seq_collection, fuzzing_pool, checkers, generation, global_lock, seq_rendering_cache, garbage_collector):
    """Render sequences one by one, caching valid prefixes and re-using previously valid renderings if found.
       For brevity we skip arguments and return types, since they are
       similar with "render_one".

    Additional arguments:

    @param : The cache of previously rendered sequences.
    @type  seq_rendering_cache: RenderedSequenceCache

    """
    # The number of valid renderings
    rendered_sequences = []

    # The count of sequence rendering attempt
    sequences_count = 0
    def print_rendering_to_main_txt(current_seq):
        logger.write_to_main(
            f"{formatting.timestamp()}: Request {current_seq.last_request.stats.request_order}\n"
            f"{formatting.timestamp()}: Endpoint - {current_seq.last_request.endpoint_no_dynamic_objects}\n"
            f"{formatting.timestamp()}: Hex Def - {current_seq.last_request.method_endpoint_hex_definition}\n"
            f"{formatting.timestamp()}: Sequence length that satisfies dependencies: {current_seq.length}"
        )

    # Algorithm:
    # 1. Find the longest already rendered prefix of this sequence
    # 2. If this prefix is shorter than all but the last request, remove it
    #    and repeat the search for prefixes until the prefix can no longer be found.
    #    This handles the case of a request depending on several independent requests.
    # 3. Concatenate all of the found prefixes to get a valid prefix.  When multiple
    # renderings are returned, the product needs to be tested (matching what would happen
    # if the sequence were rendered from scratch).

    for current_seq in seq_collection:
        all_rendered_prefixes_found = []
        prefix_start = 0
        valid = None
        while prefix_start < current_seq.length - 1:
            renderings_found = seq_rendering_cache.get_renderings(current_seq.requests[prefix_start:], Settings().fuzzing_mode == 'test-all-combinations')

            if renderings_found:
                if True in renderings_found:
                    valid = True
                else:
                    valid = False

                first_found = renderings_found[valid][0]
                prefix_len = first_found.length

                if valid:
                    # Append the list of renderings for this prefix
                    all_rendered_prefixes_found.append(renderings_found[valid])
                    prefix_start = prefix_start + prefix_len

                logger.write_to_main(f"Found a matching prefix of length {prefix_len} "
                                        f"for request {current_seq.last_request.stats.request_order} "
                                        f"with previous request {first_found.last_request.stats.request_order}")
                if valid:
                    logger.write_to_main(f"\tand re-using that VALID prefix ({len(renderings_found[True])} rendering combinations)\n")
                elif (valid == False):
                    logger.write_to_main(f"\tbut that prefix was INVALID (root = {first_found.last_request.stats.request_order})\n")
                    # Don't log the rendered hash because this request is not going to be rendered.
                    # Set the matching prefix to the last rendered prefix
                    current_seq.last_request.stats.valid = 0
                    current_seq.last_request.stats.invalid_due_to_sequence_failure = 1
                    current_seq.last_request.stats.set_matching_prefix(failed_prefix=first_found)
                    if Settings().in_smoke_test_mode():
                        logger.print_request_coverage(request=current_seq.last_request,
                                                    log_rendered_hash=False)

                    # Print information about the attempt to render this request to main.txt
                    print_rendering_to_main_txt(current_seq)
                    logger.write_to_main(f"{formatting.timestamp()}: Rendering INVALID")

                    logger.format_rendering_stats_definition(
                        current_seq.last_request, GrammarRequestCollection().candidate_values_pool,
                        log_all_fuzzable_values=True
                    )

                    # Request should not be rendered, stop searching for prefixes
                    break
            else:
                break

        if valid == True:
            # Construct sequences to render from previously rendered prefixes
            renderings_pool = itertools.product(*all_rendered_prefixes_found)
            sequences_to_render = []
            for ind, values in enumerate(renderings_pool):
                values = list(values)

                prefix_seq = functools.reduce(lambda x, y: x+y, values)
                suffix_seq = sequences.Sequence(current_seq.requests[prefix_seq.length:])
                # This must be deep copied to preserve multiple renderings for the entire sequence.
                suffix_seq = copy.deepcopy(suffix_seq)

                sequence_to_render = prefix_seq + suffix_seq
                sequences_to_render.append((sequence_to_render, prefix_seq.length))
        elif valid == False:
            # Do not render.
            sequences_to_render = []
        else:
            logger.write_to_main(f"Rendering request {current_seq.last_request.stats.request_order} from scratch\n")
            sequences_to_render = [(current_seq, 0)]

        # Render the sequences

        for ith in range(len(sequences_to_render)):
            sequence_to_render, rendered_prefix_length = sequences_to_render[ith]
            # Render all of the prefixes not yet rendered.  This is required to have a fully rendered sequence.
            for prefix_len in range(rendered_prefix_length + 1, sequence_to_render.length + 1):
                prefix_seq_to_render = sequences.Sequence(sequence_to_render.requests[:prefix_len])

                valid_renderings = render_one(prefix_seq_to_render, sequences_count, checkers, generation, global_lock, garbage_collector)
                sequences_count = sequences_count + 1
                if valid_renderings:
                    # Remember that this sequence and all of its prefixes are valid.
                    for valid_rendering in valid_renderings:
                        seq_rendering_cache.add_valid_prefixes(valid_rendering)

                        # When in smoke test mode, print information about the rendering (full sequence only) to main.txt
                        # This is helpful for investigating, and contains different information from the spec coverage file,
                        # which only contains the raw request.
                        if Settings().in_smoke_test_mode() and prefix_len == sequence_to_render.length:
                            print_rendering_to_main_txt(valid_rendering)
                            logger.write_to_main(f"{formatting.timestamp()}: Rendering VALID")
                            logger.format_rendering_stats_definition(
                                valid_rendering.last_request, GrammarRequestCollection().candidate_values_pool,
                                log_all_fuzzable_values=True
                            )
                    rendered_sequences.extend(valid_renderings)
                else:
                    seq_rendering_cache.add_invalid_sequence(prefix_seq_to_render)

                    # When in smoke test mode, print information about the attempt to render the request.
                    print_rendering_to_main_txt(prefix_seq_to_render)

                    logger.write_to_main(f"{formatting.timestamp()}: Rendering INVALID")
                    logger.format_rendering_stats_definition(
                        current_seq.last_request, GrammarRequestCollection().candidate_values_pool,
                        log_all_fuzzable_values=True
                    )

                    break

    # Increase internal fuzzing generations' counter. Since the
    # constructor of RequestCollection starts this counter from zero,
    # the counter will be equal to length + 1 after the following line.
    Monitor().current_fuzzing_generation += 1

    return rendered_sequences

def report_dependency_cycle(request, req_list):
    logger.write_to_main(
        "\nError in input grammar: a request is in a circular dependency!"
        f"\nRequest: {request.method} {request.endpoint}"
        "\n\tThe circular dependency is in the following request sequence:",
        True
        )

    for req in req_list:
        logger.write_to_main(f"\n\tRequest: {req.method} {req.endpoint}", True)
        for consumer_var_name in req.consumes:
            logger.write_to_main(f"\t\tConsumes {consumer_var_name}", True)
        for producer_var_name in req.produces:
            logger.write_to_main(f"\t\tProduces {producer_var_name}", True)

# Return properly-sorted req_list if OK, [] if error
# req_list is a request sequence ending with req and satisfying all consumer-producer dependencies
# Note: this function is recursive, but clean and recursion-depth is small
# cost is linear in the size of the returned req_list (worst-case O((n^2)/2) because of edges)
def add_producers(req, req_collection, req_list, dfs_stack):
    # cycle detection
    # Note: the next line is linear in dfs_stack but dfs_stack is usually very small (<10)
    # Note: dfs_stack is used as, and could be replaced by, a set here
    if req in dfs_stack :
        report_dependency_cycle(req, dfs_stack)
        return []
    # else append req to dfs_stack
    dfs_stack.append(req)

    # Find all other requests producing objects consumed by req
    for consumer_var_name in sorted(req.consumes):
        # Find the producer of this object
        producer_found = False
        for producer_req in req_collection:
            if consumer_var_name in producer_req.produces:
                # Producer is found
                if producer_found == True :
                    logger.write_to_main(
                        f"\nError in input grammar: {consumer_var_name} has more than one producer!\n",
                        True)
                    return []
                producer_found = True
                # If this producer is not already in req_list, add its own producers recursively...
                # Note: the next line is linear in req_list but req_list is usually very small (<10)
                if producer_req not in req_list :
                    req_list = add_producers(producer_req, req_collection, req_list, dfs_stack)
                    # if an error occurred in the sub-computation below, abort and pop-up
                    if req_list == [] :
                        return []

        if producer_found == False :
            logger.write_to_main(
                f"\nError in input grammar: {consumer_var_name} has no producer!\n",
                True)
            return []

    # Since all producers of req (if any) have been processed, add req at the end of req_list
    req_list.append(req)
    # continue the recursion by popping up
    dfs_stack.pop()
    return req_list

# Return a request sequence ending with request and satisfying all consumer-producer dependencies
# or [] if an error was encountered
def compute_request_goal_seq(request, req_collection):
    req_list = add_producers(request, req_collection, [], [])
    if req_list == [] :
        logger.write_to_main(f"\nSkipping request {request.method} {request.endpoint}"\
                             f"\nbecause a sequence satisfying all dependencies was not found.\n", True)
    return req_list

def find_request_id(definition_block_data, fuzzing_requests, candidate_values_pool):
    """ Find the requestId of the request in the definition blocks.
    Currently, 'requestId' is the path of the request as defined in the Swagger/OpenAPI spec.

    @param definition_blocks: The definition blocks of the request.
    @type  definition_blocks: List
    @param fuzzing_requests: The collection of requests to fuzz.
    @type  fuzzing_requests: FuzzingRequestCollection.
    @param candidate_values_pool: The candidate values pool.
    @type  candidate_values_pool: CandidateValuesPool

    @return: The request id of the request in the definition blocks.
    @rtype : Str

    """
    def extract_http_path_and_method(http_request):
        lines = http_request.split('\\r\\n')
        # The first line of the HTTP request contains the method, path, and HTTP version
        first_line = lines[0]
        parts = first_line.split(' ')
        method = parts[0]
        path = parts[1]
        if '?' in path:
            path_without_query = path.split('?')[0]
        else:
            # The path does not contain any query parameters
            path_without_query = path
        return path_without_query, method

    if 'request_text' in definition_block_data and definition_block_data['request_text'] is not None:
        request_text = definition_block_data['request_text']
    else:
        # render the request from the definition blocks
        blocks = definition_block_data['request_blocks']
        # Get the path and method from the blocks
        tmp_request = requests.Request(definition=blocks, requestId="temp_request")
        request_text, _, _, _, _ = next(tmp_request.render_iter(candidate_values_pool))

    path_only, method = extract_http_path_and_method(request_text)
    # remove the basepath from the path
    # TODO: support different base paths during the recording vs. replay
    # The code below assumes the basepath at time of the recording is the same as the current basepath
    #
    definition_parts = path_only.split("/")
    # For each request ID in 'fuzzing_requests', split it into parts.
    # Walk the parts to find the matching request ID
    for fuzzing_request in fuzzing_requests:
        if method != fuzzing_request.method:
            continue
        if fuzzing_request.endpoint_no_dynamic_objects is None:
            continue

        request_id_parts = fuzzing_request.endpoint_no_dynamic_objects.split("/")
        request_basepath = fuzzing_request.basepath
        # Note: for legacy grammars or hand-crafted grammars without a basepath element, the code below
        # will not be able to correctly retrieve the fuzzing request from the grammar.
        if path_only.startswith(request_basepath):
            path_only = path_only[len(request_basepath):]
            definition_parts = path_only.split("/")

        if len(request_id_parts) != len(definition_parts):
            continue

        for i in range(len(request_id_parts)):
            if request_id_parts[i].startswith("{"):
                continue
            if definition_parts[i] != request_id_parts[i]:
                break
        else:
            return fuzzing_request

    # If no request ID could be determined, use the rendered request text.
    return requests.Request(definition=[request_text], requestId=path_only)

def generate_sequences(fuzzing_requests, checkers, fuzzing_jobs=1, garbage_collector=None):
    """ Implements core restler algorithm.

    @param fuzzing_requests: The collection of requests that will be fuzzed
    @type  fuzzing_requests: FuzzingRequestCollection
    @param checkers: The list of checkers to apply
    @type  checkers: list[Checker]
    @param fuzzing_jobs: Optional number of fuzzing jobs for parallel fuzzing.
                            Default value passed is one (sequential fuzzing).
    @type  fuzzing_jobs: Int

    @return: None
    @rtype : None

    """
    if not fuzzing_requests.size:
        return

    logger.create_network_log(logger.LOG_TYPE_TESTING)
    SequenceTracker.set_origin('main_driver')
    initialize_runtime_dependencies(fuzzing_requests)
    driver_start_time = time.time()

    fuzzing_mode = Settings().fuzzing_mode
    random_gen = Random(Settings().random_seed)

    if fuzzing_jobs > 1:
        render = render_parallel
        global_lock = multiprocessing.Lock()
        fuzzing_pool = ThreadPool(fuzzing_jobs)
    else:
        global_lock = None
        fuzzing_pool = None
        render = render_sequential

    should_stop = False
    timeout_reached = False
    seq_collection_exhausted = False
    num_total_sequences = 0
    seq_collection = []
    
     # Phase One: Render Each Request Individually
    logger.write_to_main(f"{formatting.timestamp()}: Starting Phase 1 (individual request rendering)")
    phase1_endpoint_log_path = os.path.join(os.getcwd(), 'phase1_endpoints.log')
    generation = 0
    
    # Create a separate sequence for each request and render it
    for req in fuzzing_requests.requests:
        if req.method == 'DELETE' or req.method == 'PUT':
            continue
        req_copy = copy.copy(req)
        req_copy._current_combination_id = 0
        single_seq = sequences.Sequence(req_copy)
        seq_collection.append(single_seq)
    
    # Render all individual request sequences
    try:
        seq_collection_exhausted = False
        seq_collection = render(seq_collection, fuzzing_pool, checkers, generation, global_lock, garbage_collector)
    except TimeOutException:
        logger.write_to_main("Timed out during individual request rendering...")
        timeout_reached = True
        seq_collection_exhausted = True
        
    except ExhaustSeqCollectionException:
        logger.write_to_main("Exhausted collection during individual request rendering...")
        seq_collection = []
        seq_collection_exhausted = True
    
    Monitor().current_fuzzing_generation += 1
    logger.write_to_main(
        f"{formatting.timestamp()}: Generation: {generation} / "
        f"Individual Requests Rendered: {len(seq_collection)} "
        f"(After Individual Request Render)"
    )

    # Collect endpoints with successful responses (2xx) from the first phase
    successful_endpoints = []
    successful_endpoints_with_method = []
    successful_request_keys = set()

    for seq in seq_collection:
        if seq.last_request and seq.last_request.endpoint_no_dynamic_objects:
            endpoint = seq.last_request.endpoint_no_dynamic_objects
            method = seq.last_request.method
            
            request_key = f"{method} {endpoint}"
            if request_key not in successful_request_keys:
                successful_request_keys.add(request_key)
                successful_endpoints.append(endpoint)
                successful_endpoints_with_method.append({"method": method, "endpoint": endpoint})
    logger.write_to_main(
        f"{formatting.timestamp()}: Phase 1 successful endpoints with method ({len(successful_endpoints_with_method)}): {successful_endpoints_with_method}"
    )

    # Write Phase 1 endpoint log
    with open(phase1_endpoint_log_path, 'w', encoding='utf-8') as f:
        f.write(f"# Phase 1 endpoint log (individual request rendering)\n")
        f.write(f"# started_at={formatting.timestamp()}\n\n")
        for seq in seq_collection:
            if seq.last_request and seq.last_request.endpoint_no_dynamic_objects:
                m = seq.last_request.method
                ep = seq.last_request.endpoint_no_dynamic_objects
                f.write(f"{m} {ep}\n")

    saver.save(GrammarRequestCollection(), seq_collection, fuzzing_requests, Monitor(), generation)
    logger.print_generation_stats(GrammarRequestCollection(), Monitor(), global_lock)
    logger.write_to_main(f"{formatting.timestamp()}: Phase 1 (individual request rendering) completed")

    # Phase Two: Using Tree Algorithms to Generate Sequences
    logger.write_to_main(f"{formatting.timestamp()}: Starting Phase 2 (planned-branch sequences)")
    phase2_deadline = driver_start_time + min(6 * 60 * 60, Settings().time_budget * 3600)
    phase2_endpoint_log_path = os.path.join(os.getcwd(), 'phase2_endpoints.log')
    with open(phase2_endpoint_log_path, 'w', encoding='utf-8') as f:
        f.write(f"# Phase 2 endpoint log (planned-branch sequences)\n")
        f.write(f"# started_at={formatting.timestamp()}\n\n")
    _, template_api = _init_APItree_(successful_endpoints)
    phase2_branch_plans = prepare_phase2_branch_plans(successful_endpoints_with_method, template_api)
    for branch_plan in phase2_branch_plans:
        branch_plan['active_sequence'] = list(branch_plan['sequence'])
        branch_plan['next_length'] = min(2, len(branch_plan['active_sequence']))
        branch_plan['completed'] = False
    sequence_log_path = os.path.join(os.getcwd(), 'phase2_phase3_sequences_log.txt')

    with open(sequence_log_path, 'w', encoding='utf-8') as sequence_log_file:
        sequence_log_file.write(
            f"# Phase 2 / Phase 3 sequence log\n"
            f"# started_at={formatting.timestamp()}\n"
            f"# path={sequence_log_path}\n\n"
        )

    current_gen_display = Monitor().current_fuzzing_generation

    def _format_api_sequence(combination):
        if not combination:
            return "<empty>"
        return " -> ".join(
            f"{api.get('method', '').upper()} {api.get('path', '')}"
            for api in combination
        )

    def _append_sequence_log(phase_name, generation, candidate_entries, status):
        if not candidate_entries:
            return

        with open(sequence_log_path, 'a', encoding='utf-8') as sequence_log_file:
            for candidate in candidate_entries:
                sequence_log_file.write(
                    f"[{formatting.timestamp()}] "
                    f"phase={phase_name} generation={generation} status={status} "
                    f"sequence={_format_api_sequence(candidate.get('sequence', []))}\n"
                )

    def _record_successful_requests_from_sequence(rendered_seq):
        new_coverage_values = set()
        if not rendered_seq or not rendered_seq.requests:
            return new_coverage_values

        for request in rendered_seq.requests:
            endpoint = request.endpoint_no_dynamic_objects
            method = request.method
            if not endpoint:
                continue

            request_key = f"{method} {endpoint}"
            if request_key in successful_request_keys:
                continue

            successful_request_keys.add(request_key)
            new_coverage_values.add(request_key)
            if endpoint not in successful_endpoints:
                successful_endpoints.append(endpoint)
            successful_endpoints_with_method.append({"method": method, "endpoint": endpoint})

        return new_coverage_values

    def _queue_candidate_sequences(candidate_entries, candidate_map):
        candidate_sequence_count = 0
        prev_length = len(seq_collection)

        for candidate in candidate_entries:
            combination = candidate['sequence']
            request_list = []
            for api in combination:
                found = False
                for req in fuzzing_requests.requests:
                    target_endpoint = api['path']
                    if not target_endpoint.startswith('/'):
                        target_endpoint = '/' + target_endpoint

                    possible_endpoints = [
                        target_endpoint,
                        '/v4' + target_endpoint,
                        api.get('path', '')
                    ]

                    if req.method == api['method'] and any(req.endpoint_no_dynamic_objects == p for p in possible_endpoints):
                        request_list.append(req)
                        found = True
                        break
                if not found:
                    logger.write_to_main(f"WARNING: Could not find request for API: {api['method']} {api['path']}")

            if request_list and len(request_list) == len(combination):
                candidate_id = candidate_sequence_count
                candidate_sequence_count += 1
                candidate['candidate_id'] = candidate_id
                candidate_map[candidate_id] = candidate

                new_seq = sequences.Sequence()
                new_seq.seq_i = candidate_id
                for req in request_list:
                    req_copy = copy.copy(req)
                    req_copy._current_combination_id = 0
                    if new_seq.is_empty_sequence():
                        new_seq = sequences.Sequence(req_copy)
                        new_seq.seq_i = candidate_id
                    else:
                        new_seq = new_seq + sequences.Sequence(req_copy)
                        new_seq.seq_i = candidate_id
                seq_collection.append(new_seq)
            else:
                if candidate.get('tree') is not None:
                    update_mab_scores(candidate['tree'], template_api, is_success=False, new_node=candidate.get('new_node'))
                logger.write_to_main(f"Skipping sequence combination due to missing requests: {combination}")

        return prev_length

    def _render_candidate_batch(candidate_map, prev_length, generation, phase_name):
        nonlocal seq_collection, timeout_reached, seq_collection_exhausted

        try:
            if len(seq_collection) <= prev_length:
                return []

            newly_rendered_seqs = render(seq_collection[prev_length:], fuzzing_pool, checkers, generation, global_lock, garbage_collector)
            seq_collection = seq_collection[:prev_length] + newly_rendered_seqs

            logger.write_to_main(f"{formatting.timestamp()}: {phase_name} rendered {len(newly_rendered_seqs)} seqs")

            successful_candidate_ids = set()
            successful_candidates = []
            for rendered_seq in newly_rendered_seqs:
                if not rendered_seq.requests:
                    continue

                candidate_id = getattr(rendered_seq, 'seq_i', None)
                if candidate_id is None or candidate_id not in candidate_map:
                    continue

                candidate = candidate_map[candidate_id]
                successful_candidate_ids.add(candidate_id)
                new_coverage_values = _record_successful_requests_from_sequence(rendered_seq)
                candidate['new_coverage_values'] = new_coverage_values
                candidate['new_coverage_count'] = len(new_coverage_values)
                if candidate.get('tree') is not None:
                    update_mab_scores(
                        candidate['tree'],
                        template_api,
                        is_success=True,
                        new_node=candidate.get('new_node'),
                        new_coverage_values=new_coverage_values
                    )
                successful_candidates.append(candidate)

                # Log Phase 2 endpoints to dedicated file
                with open(phase2_endpoint_log_path, 'a', encoding='utf-8') as f:
                    for req in rendered_seq.requests:
                        ep = req.endpoint_no_dynamic_objects
                        m = req.method
                        f.write(f"[gen={generation}] {m} {ep}\n")

            for candidate_id, candidate in candidate_map.items():
                if candidate_id not in successful_candidate_ids and candidate.get('tree') is not None:
                    update_mab_scores(candidate['tree'], template_api, is_success=False, new_node=candidate.get('new_node'))

            _append_sequence_log(phase_name, generation, successful_candidates, 'render_success')
            _append_sequence_log(
                phase_name,
                generation,
                [
                    candidate for candidate_id, candidate in candidate_map.items()
                    if candidate_id not in successful_candidate_ids
                ],
                'render_failed'
            )
            return successful_candidates

        except TimeOutException:
            logger.write_to_main("Timed out...")
            timeout_reached = True
            seq_collection_exhausted = True
            Monitor().current_fuzzing_generation += 1
            return None

        except ExhaustSeqCollectionException as error:
            logger.write_to_main(f"Exhausted collection... Exception: {str(error)}")
            for candidate in candidate_map.values():
                if candidate.get('tree') is not None:
                    update_mab_scores(candidate['tree'], template_api, is_success=False, new_node=candidate.get('new_node'))
            _append_sequence_log(phase_name, generation, list(candidate_map.values()), 'render_failed')
            Monitor().current_fuzzing_generation += 1
            return []

    logger.write_to_main(
        f"{formatting.timestamp()}: Phase 2 prepared {len(phase2_branch_plans)} branch plans"
    )
    _append_sequence_log('Phase 2 Planned', 0, phase2_branch_plans, 'branch_plan')

    phase2_active_plans = [
        branch_plan for branch_plan in phase2_branch_plans
        if len(branch_plan.get('active_sequence', [])) >= 2
    ]

    while time.time() < phase2_deadline and not timeout_reached and phase2_active_plans:
        current_gen_display += 1
        generation = current_gen_display
        # Pooling, storing repeated prefixes, and storing them as signatures
        signature_to_plan_ids = {}

        phase2_candidates = []
        for branch_plan in phase2_active_plans:
            active_sequence = branch_plan.get('active_sequence', [])
            if len(active_sequence) < 2:
                branch_plan['completed'] = True
                continue

            next_length = max(2, min(branch_plan.get('next_length', 2), len(active_sequence)))
            branch_plan['next_length'] = next_length
            seq_slice = active_sequence[:next_length]
            sig = tuple((api.get('method', '').upper(), api.get('path', '')) for api in seq_slice)

            # If this signature appears for the first time, add it to the candidate queue; otherwise, only record the associated plan_id
            if sig not in signature_to_plan_ids:
                signature_to_plan_ids[sig] = []
                phase2_candidates.append(
                    {
                        'sequence': seq_slice,
                        'signature': sig,
                        'phase2_plan_id': branch_plan['plan_id'],
                        'phase2_test_length': next_length,
                        'phase2_full_length': len(active_sequence),
                        'phase2_root_path': branch_plan['root_path'],
                        'phase2_leaf_path': branch_plan['leaf_path'],
                    }
                )
            
            signature_to_plan_ids[sig].append(branch_plan['plan_id'])

        if not phase2_candidates:
            break

        logger.write_to_main(
            f"{formatting.timestamp()}: Phase 2 generation {generation} / active_plans={len(phase2_active_plans)} / unique_candidates={len(phase2_candidates)}"
        )

        _append_sequence_log('Phase 2 Planned', generation, phase2_candidates, 'generated_prefix')

        phase2_candidate_map = {}
        prev_length = _queue_candidate_sequences(phase2_candidates, phase2_candidate_map)
        if phase2_candidate_map:
            successful_phase2_candidates = _render_candidate_batch(phase2_candidate_map, prev_length, generation, 'Phase 2 Planned')
            if successful_phase2_candidates is None:
                break
        else:
            successful_phase2_candidates = []

        successful_phase2_plan_ids = set()
        for candidate in successful_phase2_candidates:
            if 'signature' in candidate:
                successful_phase2_plan_ids.update(signature_to_plan_ids[candidate['signature']])

        next_phase2_active_plans = []
        for branch_plan in phase2_active_plans:
            if branch_plan.get('completed'):
                continue
                
            tested_length = branch_plan['next_length']
            active_sequence = branch_plan.get('active_sequence', [])

            # Determine whether the current plan_id is in the set of successful ones
            if branch_plan['plan_id'] in successful_phase2_plan_ids:
                if tested_length >= len(active_sequence):
                    branch_plan['completed'] = True
                    logger.write_to_main(
                        f"{formatting.timestamp()}: Phase 2 branch plan {branch_plan['plan_id']} completed successfully"
                    )
                else:
                    branch_plan['next_length'] = tested_length + 1
                    next_phase2_active_plans.append(branch_plan)
                continue

            remove_index = tested_length - 1
            if remove_index < 0 or remove_index >= len(active_sequence):
                branch_plan['completed'] = True
                continue

            removed_api = active_sequence.pop(remove_index)
            logger.write_to_main(
                f"{formatting.timestamp()}: Phase 2 pruned invalid endpoint from plan {branch_plan['plan_id']}: "
                f"{removed_api.get('method', '').upper()} {removed_api.get('path', '')}"
            )

            if len(active_sequence) >= 2:
                branch_plan['next_length'] = min(tested_length, len(active_sequence))
                next_phase2_active_plans.append(branch_plan)
                _append_sequence_log(
                    'Phase 2 Planned',
                    generation,
                    [{'sequence': active_sequence[:branch_plan['next_length']]}],
                    'pruned_continue'
                )
            else:
                branch_plan['completed'] = True
                _append_sequence_log(
                    'Phase 2 Planned',
                    generation,
                    [{'sequence': active_sequence}],
                    'pruned_terminal'
                )

        phase2_active_plans = next_phase2_active_plans

        logger.write_to_main(
            f"{formatting.timestamp()}: Generation: {generation} / "
            f"Sequences Collection Size: {len(seq_collection)} "
            f"(After Phase 2 Planned Render)"
        )
        saver.save(GrammarRequestCollection(), seq_collection, fuzzing_requests, Monitor(), generation)
        logger.print_generation_stats(GrammarRequestCollection(), Monitor(), global_lock)
        logger.print_request_rendering_stats(
            GrammarRequestCollection().candidate_values_pool,
            fuzzing_requests,
            Monitor(),
            Monitor().num_fully_rendered_requests(fuzzing_requests.all_requests),
            generation,
            global_lock
        )
        Monitor().current_fuzzing_generation += 1

        if seq_collection_exhausted:
            break

    logger.write_to_main(f"{formatting.timestamp()}: Phase 2 (planned-branch sequences) completed")

    # ===== Phase 3: PPO-based sequence routing =====
    logger.write_to_main(f"{formatting.timestamp()}: Starting Phase 3 (PPO sequence routing)")
    phase3_endpoint_log_path = os.path.join(os.getcwd(), 'phase3_endpoints.log')
    with open(phase3_endpoint_log_path, 'w', encoding='utf-8') as f:
        f.write(f"# Phase 3 endpoint log (PPO sequence routing)\n")
        f.write(f"# started_at={formatting.timestamp()}\n\n")

    # Lazy import PPO modules: only loaded when Phase 3 actually starts
    # This avoids crashing on torch/NumPy incompatibility during Phase 1 & 2
    from engine.core.ppo_engine import PPOAgent, PPOEnvironment
    from engine.core.ppo_incremental_renderer import IncrementalEpisodeRenderer
    from engine.core.ppo_trajectory import EpisodeResult
    from engine.core.ppo_config import MAX_EPISODE_LENGTH, CONSECUTIVE_FAILURE_TERMINATION, MAX_CONSECUTIVE_EMPTY_EPISODES, MODEL_SAVE_INTERVAL, SUCCESS_REWARD_CAP

    ppo_env = PPOEnvironment(
        fuzzing_requests=fuzzing_requests,
        successful_request_keys=successful_request_keys,
        successful_endpoints=successful_endpoints,
        successful_endpoints_with_method=successful_endpoints_with_method,
    )
    ppo_agent = PPOAgent(state_dim=ppo_env.state_dim, action_dim=ppo_env.action_dim)

    # Optionally load previously saved model weights
    ppo_agent.load_model()

    ppo_renderer = IncrementalEpisodeRenderer(
        fuzzing_requests=fuzzing_requests,
        candidate_values_pool=GrammarRequestCollection().candidate_values_pool,
    )

    # Share the coverage set between driver, environment, and renderer
    ppo_coverage_set = set(successful_request_keys)
    ppo_renderer._coverage_set = ppo_coverage_set

    consecutive_empty_episodes = 0
    episode_count = 0

    def _run_ppo_episode(ppo_agent, ppo_env, ppo_renderer, generation, checkers, lock, max_steps):
        """Execute one PPO episode: build a test sequence incrementally step-by-step.

        At each step, the agent observes the current state, selects an endpoint,
        the renderer sends that request, and the environment transitions to the
        next state. Trajectories are collected for periodic policy updates.
        """
        ppo_renderer.start_episode()
        state = ppo_env.reset()

        episode_result = EpisodeResult()
        consecutive_failures = 0

        for step in range(max_steps):
            action_mask = ppo_env.get_action_mask()

            # Terminate if no valid actions remain
            if not any(action_mask):
                logger.write_to_main(
                    f"{formatting.timestamp()}: PPO episode: No valid actions at step {step}, terminating"
                )
                break

            # Select action (with fallback random exploration)
            try:
                action, log_prob = ppo_agent.select_action(state, action_mask)
            except Exception as e:
                logger.write_to_main(f"{formatting.timestamp()}: PPO action selection failed: {e}. Falling back to random.")
                valid_indices = [i for i in range(len(action_mask)) if action_mask[i]]
                if not valid_indices:
                    break
                action = random.choice(valid_indices)
                log_prob = 0.0

            # Render the selected endpoint (send one request)
            step_result = ppo_renderer.render_step(action, lock=lock)

            # Compute reward
            reward = ppo_env.compute_reward(step_result)

            # Transition to next state
            next_state = ppo_env.step(action, step_result)

            # Get value estimate for current state
            value = ppo_agent.critic_value(state)

            # Determine if episode is done
            done = (step == max_steps - 1) or \
                   (consecutive_failures >= CONSECUTIVE_FAILURE_TERMINATION) or \
                   (not any(ppo_env.get_action_mask()))

            # Store transition in trajectory buffer
            ppo_agent.buffer.add(
                state=state,
                action=action,
                reward=reward,
                next_state=next_state,
                mask=action_mask,
                log_prob=log_prob,
                value=value,
                done=done,
            )

            # Update episode result
            episode_result.add_step(step_result)

            # Update global coverage tracking
            if step_result.is_new_coverage and step_result.request_key:
                successful_request_keys.add(step_result.request_key)
                ppo_coverage_set.add(step_result.request_key)
                if step_result.endpoint not in successful_endpoints:
                    successful_endpoints.append(step_result.endpoint)
                successful_endpoints_with_method.append({
                    "method": step_result.method,
                    "endpoint": step_result.endpoint,
                })

            # Track consecutive failures
            if step_result.is_valid:
                consecutive_failures = 0
            else:
                consecutive_failures += 1

            # Log step
            with open(sequence_log_path, 'a', encoding='utf-8') as f:
                f.write(
                    f"[{formatting.timestamp()}] phase=Phase 3 PPO "
                    f"episode={episode_count} step={step} "
                    f"action={step_result.method} {step_result.endpoint} "
                    f"reward={reward:.3f} "
                    f"status={step_result.status_code} "
                    f"coverage_new={step_result.is_new_coverage} "
                    f"success_count={ppo_env._endpoint_success_counts.get(step_result.request_key, 0)}/{SUCCESS_REWARD_CAP} "
                    f"mask_valid={sum(action_mask)}/{len(action_mask)}\n"
                )

            # Log Phase 3 endpoint to dedicated file
            with open(phase3_endpoint_log_path, 'a', encoding='utf-8') as f:
                f.write(f"[episode={episode_count} step={step}] {step_result.method} {step_result.endpoint}\n")

            state = next_state

            if done:
                break

        ppo_renderer.end_episode()

        # Append completed sequence to seq_collection for persistence
        episode_reqs = ppo_renderer.get_episode_sequence()
        if episode_reqs:
            completed_seq = sequences.Sequence(episode_reqs)
            seq_collection.append(completed_seq)

        return episode_result

    while not should_stop:
        if Monitor().remaining_time_budget <= 0:
            timeout_reached = True
            should_stop = True
            logger.write_to_main(
                f"{formatting.timestamp()}: Time budget reached during Phase 3 (PPO sequence routing)"
            )
            break

        current_gen_display += 1
        generation = current_gen_display

        # Run one PPO episode
        episode_result = _run_ppo_episode(
            ppo_agent, ppo_env, ppo_renderer,
            generation, checkers, global_lock,
            max_steps=MAX_EPISODE_LENGTH,
        )
        episode_count += 1

        # Handle empty episodes
        if episode_result.successful_steps == 0:
            consecutive_empty_episodes += 1
            logger.write_to_main(
                f"{formatting.timestamp()}: PPO empty episode "
                f"(consecutive: {consecutive_empty_episodes}/{MAX_CONSECUTIVE_EMPTY_EPISODES})"
            )
            if consecutive_empty_episodes >= MAX_CONSECUTIVE_EMPTY_EPISODES:
                ppo_env.force_reset()
                consecutive_empty_episodes = 0
                logger.write_to_main(f"{formatting.timestamp()}: Forced PPO environment reset")
        else:
            consecutive_empty_episodes = 0

        # Periodic PPO policy update
        if episode_count % 8 == 0:
            ppo_agent.update_policy()

        # Periodic model save
        if episode_count % MODEL_SAVE_INTERVAL == 0:
            ppo_agent.save_model()

        # Log episode summary
        logger.write_to_main(
            f"{formatting.timestamp()}: PPO episode {episode_count} / "
            f"steps={episode_result.total_steps} "
            f"successful={episode_result.successful_steps} "
            f"new_coverage={episode_result.new_coverage_count} "
            f"total_reward={episode_result.total_reward:.2f} "
            f"bug={episode_result.bug_detected}"
        )

        # Save state, log stats
        logger.write_to_main(
            f"{formatting.timestamp()}: Generation: {generation} / "
            f"Sequences Collection Size: {len(seq_collection)} "
            f"(After PPO Render)"
        )

        saver.save(GrammarRequestCollection(), seq_collection, fuzzing_requests, Monitor(), generation)
        logger.print_generation_stats(GrammarRequestCollection(), Monitor(), global_lock)
        num_total_sequences += episode_result.total_steps

        logger.print_request_rendering_stats(
            GrammarRequestCollection().candidate_values_pool,
            fuzzing_requests,
            Monitor(),
            Monitor().num_fully_rendered_requests(fuzzing_requests.all_requests),
            generation,
            global_lock
        )
        Monitor().current_fuzzing_generation += 1

        if timeout_reached:
            should_stop = True
            print("timeout reached")
            break

    logger.write_to_main(f"{formatting.timestamp()}: Phase 3 (PPO sequence routing) completed")
    logger.write_to_main("\nTesting completed -- below are the final stats:\n")

    if fuzzing_pool is not None:
        fuzzing_pool.close()
        fuzzing_pool.join()

    SequenceTracker.clear_origin()
    return num_total_sequences

def get_host_and_port(hostname):
    if ':' in hostname:
        # If hostname includes port, split it out
        host_split = hostname.split(':')
        return host_split[0], host_split[1]
    else:
        return hostname, None

def replay_sequence_from_log(replay_log_filename, token_refresh_cmd):
    """ Replays a sequence of requests from a properly formed log file

    @param replay_log_filename: The log's filename
    @type  replay_log_filename: Str
    @param token_refresh_cmd: The command to create an authorization token
    @type  token_refresh_cmd: Str

    @return: None
    @rtype : None

    """

    log_file = open(replay_log_filename, "r")
    file_lines = log_file.readlines()

    send_data = []
    for line in file_lines:
        line = line.strip()
        # Check for comment or empty line
        if line:
            if line.startswith(logger.REPLAY_REQUEST_INDICATOR):
                # Clean up the request string before continuing
                line = line.lstrip(logger.REPLAY_REQUEST_INDICATOR)
                line = line.rstrip('\n')
                line = line.replace('\\r', '\r')
                line = line.replace('\\n', '\n')
                if not Settings().host:
                    # Extract hostname from request
                    hostname = get_hostname_from_line(line)
                    if hostname is None:
                        raise Exception("Host not found in request. The replay log may be corrupted.")
                    hostname, port = get_host_and_port(hostname)
                    if Settings().connection_settings.target_port is None and port is not None:
                        Settings().set_port(port)
                    Settings().set_hostname(hostname)

                # Append the request data to the list
                # None is for the parser, which does not currently run during replays.
                send_data.append(sequences.SentRequestData("-", line, None))
            elif line.startswith(logger.BUG_LOG_NOTIFICATION_ICON):
                line = line.lstrip(logger.BUG_LOG_NOTIFICATION_ICON)
                if line.startswith('producer_timing_delay'):
                    if send_data:
                        # Add the producer timing delay to the most recent request data
                        send_data[-1].producer_timing_delay = int(line.lstrip('producer_timing_delay '))
                if line.startswith('max_async_wait_time'):
                    if send_data:
                        # Add the max async wait time to the most recent request data
                        send_data[-1].max_async_wait_time = int(line.lstrip('max_async_wait_time '))

    sequence = sequences.Sequence()
    sequence.set_sent_requests_for_replay(send_data)

    if token_refresh_cmd:
        # Set the authorization tokens in the data
        execute_token_refresh({"token_auth_method": TokenAuthMethod.CMD, "token_refresh_cmd": token_refresh_cmd})

    # Send the requests
    sequence.replay_sequence()



