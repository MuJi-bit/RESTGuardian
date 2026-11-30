# RESTGuardian

Official source code repository for:

> **RESTGuardian: Automated Black-Box Fuzzing for RESTful API via Efficient Dependency Inference and Deep Vulnerability Detection**
>
> **Authors:** Yifan Guo, Na Wang, Yunjia Wang, Zhenyu Chen, Yang You, and Junsong Fu
>
> **Venue:** ACM SIGSAC Conference on Computer and Communications Security (CCS '26), pp. 5314-5328

[Paper](https://doi.org/10.1145/3830454.3846625) | [Extended paper](paper/RESTGuardian_CCSpaper_extended.pdf) | [Artifact appendix](<code/Artifact Appendix.pdf>) | [Source code](code/)

## Overview

RESTGuardian is a black-box fuzzing framework for RESTful APIs. It targets three practical limitations of existing API fuzzers: unreliable dependency construction, insufficient state exploration across different authorization roles, and the lack of object-property-level analysis for authorization vulnerabilities.

RESTGuardian combines hierarchical URL structure with semantic matching to construct API dependencies, and validates the inferred dependencies at runtime to remove spurious relationships and discover implicit constraints. It treats authorization context as part of the exploration state and uses reinforcement learning to generate request sequences that reach deeper service states. To detect broken object-property-level authorization, RESTGuardian performs self-differential response consistency checking on requests that differ only in whether a protected sub-resource exists.

The implementation builds on [Microsoft RESTler](https://github.com/microsoft/restler-fuzzer) and extends its OpenAPI compilation and fuzzing workflow with LLM-assisted specification analysis, authentication-token generation, custom security checkers, and PPO-based sequence routing.

## Repository Layout

| Path | Description |
| --- | --- |
| [`code/`](code/) | RESTGuardian implementation, scripts, benchmark specifications, and usage instructions |
| [`paper/`](paper/) | Extended version of the RESTGuardian paper |
| [`code/Artifact Appendix.pdf`](<code/Artifact Appendix.pdf>) | Artifact evaluation and reproduction guide |

## Citation

```bibtex
@inproceedings{guo2026restguardian,
  author    = {Yifan Guo and Na Wang and Yunjia Wang and Zhenyu Chen and Yang You and Junsong Fu},
  title     = {RESTGuardian: Automated Black-Box Fuzzing for RESTful API via Efficient Dependency Inference and Deep Vulnerability Detection},
  booktitle = {Proceedings of the 2026 ACM SIGSAC Conference on Computer and Communications Security},
  pages     = {5314--5328},
  year      = {2026},
  doi       = {10.1145/3830454.3846625}
}
```
