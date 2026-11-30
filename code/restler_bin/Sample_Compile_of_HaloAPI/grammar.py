""" THIS IS AN AUTOMATICALLY GENERATED FILE!"""
from __future__ import print_function
import json
from engine import primitives
from engine.core import requests
from engine.errors import ResponseParsingException
from engine import dependencies

_api_v1alpha1_annotationsettings_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_annotationsettings_post_metadata_name")

_api_v1alpha1_annotationsettings_post_spec_targetRef_group = dependencies.DynamicVariable("_api_v1alpha1_annotationsettings_post_spec_targetRef_group")

_api_v1alpha1_configmaps_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_configmaps_post_metadata_name")

_api_v1alpha1_menuitems_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_menuitems_post_metadata_name")

_api_v1alpha1_menus_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_menus_post_metadata_name")

_api_v1alpha1_rolebindings_post_roleRef_name = dependencies.DynamicVariable("_api_v1alpha1_rolebindings_post_roleRef_name")

_api_v1alpha1_roles_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_roles_post_metadata_name")

_api_v1alpha1_secrets_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_secrets_post_metadata_name")

_api_v1alpha1_settings_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_settings_post_metadata_name")

_api_v1alpha1_users_post_metadata_name = dependencies.DynamicVariable("_api_v1alpha1_users_post_metadata_name")

_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name = dependencies.DynamicVariable("_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name")

_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name = dependencies.DynamicVariable("_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name")

_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username = dependencies.DynamicVariable("_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username")

_apis_content_halo_run_v1alpha1_categories_post_metadata_name = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_categories_post_metadata_name")

_apis_content_halo_run_v1alpha1_comments_post_metadata_name = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_comments_post_metadata_name")

_apis_content_halo_run_v1alpha1_posts_post_metadata_name = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_posts_post_metadata_name")

_apis_content_halo_run_v1alpha1_posts_post_spec_headSnapshot = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_posts_post_spec_headSnapshot")

_apis_content_halo_run_v1alpha1_replies_post_metadata_name = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_replies_post_metadata_name")

_apis_content_halo_run_v1alpha1_replies_post_spec_commentName = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_replies_post_spec_commentName")

_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name")

_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name")

_apis_content_halo_run_v1alpha1_tags_post_metadata_name = dependencies.DynamicVariable("_apis_content_halo_run_v1alpha1_tags_post_metadata_name")

_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name = dependencies.DynamicVariable("_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name")

_apis_migration_halo_run_v1alpha1_backups_post_metadata_name = dependencies.DynamicVariable("_apis_migration_halo_run_v1alpha1_backups_post_metadata_name")

_apis_migration_halo_run_v1alpha1_backups_post_status_filename = dependencies.DynamicVariable("_apis_migration_halo_run_v1alpha1_backups_post_status_filename")

_apis_migration_halo_run_v1alpha1_backups_post_status_size = dependencies.DynamicVariable("_apis_migration_halo_run_v1alpha1_backups_post_status_size")

_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name = dependencies.DynamicVariable("_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name")

_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name = dependencies.DynamicVariable("_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name")

_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name = dependencies.DynamicVariable("_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name")

_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name = dependencies.DynamicVariable("_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name")

_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name = dependencies.DynamicVariable("_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name")

_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name = dependencies.DynamicVariable("_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name")

_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name = dependencies.DynamicVariable("_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name")

_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name = dependencies.DynamicVariable("_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name")

_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name = dependencies.DynamicVariable("_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name")

_apis_plugin_halo_run_v1alpha1_plugins_post_spec_enabled = dependencies.DynamicVariable("_apis_plugin_halo_run_v1alpha1_plugins_post_spec_enabled")

_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name = dependencies.DynamicVariable("_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name")

_apis_security_halo_run_v1alpha1_devices_post_metadata_name = dependencies.DynamicVariable("_apis_security_halo_run_v1alpha1_devices_post_metadata_name")

_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name = dependencies.DynamicVariable("_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name")

_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name = dependencies.DynamicVariable("_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name")

_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name = dependencies.DynamicVariable("_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name")

_apis_storage_halo_run_v1alpha1_attachments_post_spec_ownerName = dependencies.DynamicVariable("_apis_storage_halo_run_v1alpha1_attachments_post_spec_ownerName")

_apis_storage_halo_run_v1alpha1_groups_post_metadata_name = dependencies.DynamicVariable("_apis_storage_halo_run_v1alpha1_groups_post_metadata_name")

_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name = dependencies.DynamicVariable("_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name")

_apis_storage_halo_run_v1alpha1_policies_post_metadata_name = dependencies.DynamicVariable("_apis_storage_halo_run_v1alpha1_policies_post_metadata_name")

_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name = dependencies.DynamicVariable("_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name")

_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name = dependencies.DynamicVariable("_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name")

_apis_theme_halo_run_v1alpha1_themes_post_metadata_name = dependencies.DynamicVariable("_apis_theme_halo_run_v1alpha1_themes_post_metadata_name")

def parse_apiv1alpha1annotationsettingspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_7262 = None
    temp_8173 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_7262 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_8173 = str(data["spec"]["targetRef"]["group"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_7262 or temp_8173):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_7262:
        dependencies.set_variable("_api_v1alpha1_annotationsettings_post_metadata_name", temp_7262)
    if temp_8173:
        dependencies.set_variable("_api_v1alpha1_annotationsettings_post_spec_targetRef_group", temp_8173)


def parse_apiv1alpha1configmapspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_7680 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_7680 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_7680):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_7680:
        dependencies.set_variable("_api_v1alpha1_configmaps_post_metadata_name", temp_7680)


def parse_apiv1alpha1menuitemspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_5581 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_5581 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_5581):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_5581:
        dependencies.set_variable("_api_v1alpha1_menuitems_post_metadata_name", temp_5581)


def parse_apiv1alpha1menuspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_2060 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_2060 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_2060):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_2060:
        dependencies.set_variable("_api_v1alpha1_menus_post_metadata_name", temp_2060)


def parse_apiv1alpha1rolebindingspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_5588 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_5588 = str(data["roleRef"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_5588):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_5588:
        dependencies.set_variable("_api_v1alpha1_rolebindings_post_roleRef_name", temp_5588)


def parse_apiv1alpha1rolespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9060 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9060 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9060):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9060:
        dependencies.set_variable("_api_v1alpha1_roles_post_metadata_name", temp_9060)


def parse_apiv1alpha1secretspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_4421 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_4421 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_4421):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_4421:
        dependencies.set_variable("_api_v1alpha1_secrets_post_metadata_name", temp_4421)


def parse_apiv1alpha1settingspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9775 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9775 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9775):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9775:
        dependencies.set_variable("_api_v1alpha1_settings_post_metadata_name", temp_9775)


def parse_apiv1alpha1userspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_2737 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_2737 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_2737):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_2737:
        dependencies.set_variable("_api_v1alpha1_users_post_metadata_name", temp_2737)


def parse_apisauthhalorunv1alpha1authproviderspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_2919 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_2919 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_2919):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_2919:
        dependencies.set_variable("_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name", temp_2919)


def parse_apisauthhalorunv1alpha1userconnectionspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_4673 = None
    temp_6326 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_4673 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_6326 = str(data["spec"]["username"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_4673 or temp_6326):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_4673:
        dependencies.set_variable("_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name", temp_4673)
    if temp_6326:
        dependencies.set_variable("_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username", temp_6326)


def parse_apiscontenthalorunv1alpha1categoriespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_4695 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_4695 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_4695):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_4695:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_categories_post_metadata_name", temp_4695)


def parse_apiscontenthalorunv1alpha1commentspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9821 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9821 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9821):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9821:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_comments_post_metadata_name", temp_9821)


def parse_apiscontenthalorunv1alpha1postspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_303 = None
    temp_8623 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_303 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_8623 = str(data["spec"]["headSnapshot"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_303 or temp_8623):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_303:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_posts_post_metadata_name", temp_303)
    if temp_8623:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_posts_post_spec_headSnapshot", temp_8623)


def parse_apiscontenthalorunv1alpha1repliespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9953 = None
    temp_6771 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9953 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_6771 = str(data["spec"]["commentName"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9953 or temp_6771):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9953:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_replies_post_metadata_name", temp_9953)
    if temp_6771:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_replies_post_spec_commentName", temp_6771)


def parse_apiscontenthalorunv1alpha1singlepagespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_3145 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_3145 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_3145):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_3145:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name", temp_3145)


def parse_apiscontenthalorunv1alpha1snapshotspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_8169 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_8169 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_8169):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_8169:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name", temp_8169)


def parse_apiscontenthalorunv1alpha1tagspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_8480 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_8480 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_8480):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_8480:
        dependencies.set_variable("_apis_content_halo_run_v1alpha1_tags_post_metadata_name", temp_8480)


def parse_apismetricshalorunv1alpha1counterspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9919 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9919 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9919):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9919:
        dependencies.set_variable("_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name", temp_9919)


def parse_apismigrationhalorunv1alpha1backupspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_326 = None
    temp_6999 = None
    temp_5262 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_326 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_6999 = str(data["status"]["filename"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_5262 = str(data["status"]["size"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_326 or temp_6999 or temp_5262):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_326:
        dependencies.set_variable("_apis_migration_halo_run_v1alpha1_backups_post_metadata_name", temp_326)
    if temp_6999:
        dependencies.set_variable("_apis_migration_halo_run_v1alpha1_backups_post_status_filename", temp_6999)
    if temp_5262:
        dependencies.set_variable("_apis_migration_halo_run_v1alpha1_backups_post_status_size", temp_5262)


def parse_apisnotificationhalorunv1alpha1notificationspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9340 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9340 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9340):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9340:
        dependencies.set_variable("_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name", temp_9340)


def parse_apisnotificationhalorunv1alpha1notificationtemplatespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_6876 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_6876 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_6876):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_6876:
        dependencies.set_variable("_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name", temp_6876)


def parse_apisnotificationhalorunv1alpha1notifierDescriptorspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_5468 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_5468 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_5468):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_5468:
        dependencies.set_variable("_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name", temp_5468)


def parse_apisnotificationhalorunv1alpha1reasonspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_811 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_811 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_811):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_811:
        dependencies.set_variable("_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name", temp_811)


def parse_apisnotificationhalorunv1alpha1reasontypespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_1871 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_1871 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_1871):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_1871:
        dependencies.set_variable("_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name", temp_1871)


def parse_apisnotificationhalorunv1alpha1subscriptionspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_4533 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_4533 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_4533):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_4533:
        dependencies.set_variable("_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name", temp_4533)


def parse_apispluginhalorunv1alpha1extensiondefinitionspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_2971 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_2971 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_2971):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_2971:
        dependencies.set_variable("_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name", temp_2971)


def parse_apispluginhalorunv1alpha1extensionpointdefinitionspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9885 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9885 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9885):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9885:
        dependencies.set_variable("_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name", temp_9885)


def parse_apispluginhalorunv1alpha1pluginspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_6426 = None
    temp_7629 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_6426 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_7629 = str(data["spec"]["enabled"])
            temp_7629 = temp_7629.lower()
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_6426 or temp_7629):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_6426:
        dependencies.set_variable("_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name", temp_6426)
    if temp_7629:
        dependencies.set_variable("_apis_plugin_halo_run_v1alpha1_plugins_post_spec_enabled", temp_7629)


def parse_apispluginhalorunv1alpha1reverseproxiespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_303 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_303 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_303):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_303:
        dependencies.set_variable("_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name", temp_303)


def parse_apissecurityhalorunv1alpha1devicespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_3810 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_3810 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_3810):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_3810:
        dependencies.set_variable("_apis_security_halo_run_v1alpha1_devices_post_metadata_name", temp_3810)


def parse_apissecurityhalorunv1alpha1personalaccesstokenspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_3431 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_3431 = str(data["spec"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_3431):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_3431:
        dependencies.set_variable("_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name", temp_3431)


def parse_apissecurityhalorunv1alpha1remembermetokenspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9574 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9574 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9574):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9574:
        dependencies.set_variable("_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name", temp_9574)


def parse_apisstoragehalorunv1alpha1attachmentspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_5051 = None
    temp_7159 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_5051 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass


        try:
            temp_7159 = str(data["spec"]["ownerName"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_5051 or temp_7159):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_5051:
        dependencies.set_variable("_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name", temp_5051)
    if temp_7159:
        dependencies.set_variable("_apis_storage_halo_run_v1alpha1_attachments_post_spec_ownerName", temp_7159)


def parse_apisstoragehalorunv1alpha1groupspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_1189 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_1189 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_1189):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_1189:
        dependencies.set_variable("_apis_storage_halo_run_v1alpha1_groups_post_metadata_name", temp_1189)


def parse_apisstoragehalorunv1alpha1localthumbnailspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_2734 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_2734 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_2734):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_2734:
        dependencies.set_variable("_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name", temp_2734)


def parse_apisstoragehalorunv1alpha1policiespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_9070 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_9070 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_9070):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_9070:
        dependencies.set_variable("_apis_storage_halo_run_v1alpha1_policies_post_metadata_name", temp_9070)


def parse_apisstoragehalorunv1alpha1policytemplatespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_7947 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_7947 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_7947):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_7947:
        dependencies.set_variable("_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name", temp_7947)


def parse_apisstoragehalorunv1alpha1thumbnailspost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_3371 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_3371 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_3371):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_3371:
        dependencies.set_variable("_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name", temp_3371)


def parse_apisthemehalorunv1alpha1themespost(data, **kwargs):
    """ Automatically generated response parser """
    # Declare response variables
    temp_4572 = None

    if 'headers' in kwargs:
        headers = kwargs['headers']


    # Parse body if needed
    if data:

        try:
            data = json.loads(data)
        except Exception as error:
            raise ResponseParsingException("Exception parsing response, data was not valid json: {}".format(error))
        pass

    # Try to extract each dynamic object

        try:
            temp_4572 = str(data["metadata"]["name"])
            
        except Exception as error:
            # This is not an error, since some properties are not always returned
            pass



    # If no dynamic objects were extracted, throw.
    if not (temp_4572):
        raise ResponseParsingException("Error: all of the expected dynamic objects were not present in the response.")

    # Set dynamic variables
    if temp_4572:
        dependencies.set_variable("_apis_theme_halo_run_v1alpha1_themes_post_metadata_name", temp_4572)

req_collection = requests.RequestCollection([])
# Endpoint: /apis/uc.api.storage.halo.run/v1alpha1/attachments, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_status_size.reader(), quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("ungrouped="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("accepts="),
    primitives.restler_custom_payload("accepts", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"postName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"singlePageName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/uc.api.storage.halo.run/v1alpha1/attachments"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.storage.halo.run/v1alpha1/attachments, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("waitForPermalink="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"postName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"singlePageName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/uc.api.storage.halo.run/v1alpha1/attachments"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.storage.halo.run/v1alpha1/attachments/-/upload, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upload"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"filename\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"url\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/uc.api.storage.halo.run/v1alpha1/attachments/-/upload"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.storage.halo.run/v1alpha1/attachments/-/upload-from-url, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upload-from-url"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("waitForPermalink="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "filename":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.storage.halo.run/v1alpha1/attachments/-/upload-from-url"
)
req_collection.add_request(request)

# Endpoint: /system/setup, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("system"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("setup"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/system/setup"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/annotationsettings, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("annotationsettings"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/annotationsettings"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/annotationsettings, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("annotationsettings"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "formSchema":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "targetRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1annotationsettingspost,
            'dependencies':
            [
                _api_v1alpha1_annotationsettings_post_metadata_name.writer(),
                _api_v1alpha1_annotationsettings_post_spec_targetRef_group.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/annotationsettings"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/annotationsettings/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("annotationsettings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/annotationsettings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/annotationsettings/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("annotationsettings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/annotationsettings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/annotationsettings/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("annotationsettings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/annotationsettings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/annotationsettings/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("annotationsettings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "formSchema":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "targetRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/annotationsettings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/configmaps, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configmaps"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/configmaps"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/configmaps, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configmaps"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "data":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1configmapspost,
            'dependencies':
            [
                _api_v1alpha1_configmaps_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/configmaps"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/configmaps/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configmaps"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_configmaps_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/configmaps/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/configmaps/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configmaps"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_configmaps_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/configmaps/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/configmaps/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configmaps"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_configmaps_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/configmaps/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/configmaps/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configmaps"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_configmaps_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "data":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_configmaps_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/configmaps/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menuitems, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menuitems"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menuitems"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menuitems, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menuitems"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "children":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "href":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "target":"""),
    primitives.restler_fuzzable_group("target", ['_blank','_self','_parent','_top']  ,quoted=True),
    primitives.restler_static_string(""",
            "targetRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    ,
    "status":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "href":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1menuitemspost,
            'dependencies':
            [
                _api_v1alpha1_menuitems_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/menuitems"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menuitems/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menuitems"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menuitems_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menuitems/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menuitems/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menuitems"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menuitems_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menuitems/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menuitems/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menuitems"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menuitems_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menuitems/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menuitems/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menuitems"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menuitems_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_menuitems_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "children":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "href":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "target":"""),
    primitives.restler_fuzzable_group("target", ['_blank','_self','_parent','_top']  ,quoted=True),
    primitives.restler_static_string(""",
            "targetRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_api_v1alpha1_menuitems_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    ,
    "status":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "href":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menuitems/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menus, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menus"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menus, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "menuItems":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ]
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1menuspost,
            'dependencies':
            [
                _api_v1alpha1_menus_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/menus"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menus/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menus_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menus/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menus/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menus_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menus/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menus/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menus_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menus/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/menus/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_menus_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_menus_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "menuItems":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ]
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/menus/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/rolebindings, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("rolebindings"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/rolebindings"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/rolebindings, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("rolebindings"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "roleRef":
        {
            "apiGroup":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "subjects":
    [
        {
            "apiGroup":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
        }
    ]}"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1rolebindingspost,
            'dependencies':
            [
                _api_v1alpha1_rolebindings_post_roleRef_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/rolebindings"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/rolebindings/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("rolebindings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_rolebindings_post_roleRef_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/rolebindings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/rolebindings/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("rolebindings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_rolebindings_post_roleRef_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/rolebindings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/rolebindings/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("rolebindings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_rolebindings_post_roleRef_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/rolebindings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/rolebindings/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("rolebindings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_rolebindings_post_roleRef_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_rolebindings_post_roleRef_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "roleRef":
        {
            "apiGroup":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_rolebindings_post_roleRef_name.reader(), quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "subjects":
    [
        {
            "apiGroup":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_rolebindings_post_roleRef_name.reader(), quoted=True),
    primitives.restler_static_string("""
        }
    ]}"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/rolebindings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/roles, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("roles"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/roles"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/roles, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("roles"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "rules":
    [
        {
            "apiGroups":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "nonResourceURLs":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "resourceNames":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "resources":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "verbs":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ]
        }
    ]}"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1rolespost,
            'dependencies':
            [
                _api_v1alpha1_roles_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/roles"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/roles/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("roles"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_roles_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/roles/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/roles/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("roles"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_roles_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/roles/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/roles/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("roles"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_roles_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/roles/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/roles/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("roles"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_roles_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_roles_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "rules":
    [
        {
            "apiGroups":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "nonResourceURLs":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "resourceNames":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "resources":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "verbs":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ]
        }
    ]}"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/roles/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/secrets, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("secrets"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/secrets"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/secrets, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("secrets"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "data":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "stringData":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1secretspost,
            'dependencies':
            [
                _api_v1alpha1_secrets_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/secrets"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/secrets/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("secrets"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_secrets_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/secrets/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/secrets/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("secrets"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_secrets_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/secrets/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/secrets/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("secrets"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_secrets_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/secrets/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/secrets/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("secrets"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_secrets_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "data":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_secrets_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "stringData":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/secrets/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/settings, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/settings"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/settings, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "forms":
            [
                {
                    "formSchema":
                    [
                        """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
                    ],
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "label":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ]
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1settingspost,
            'dependencies':
            [
                _api_v1alpha1_settings_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/settings"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/settings/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_settings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/settings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/settings/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_settings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/settings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/settings/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_settings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/settings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/settings/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_settings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_settings_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "forms":
            [
                {
                    "formSchema":
                    [
                        """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
                    ],
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "label":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ]
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/settings/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/users, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/users"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/users, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "bio":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "disabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "emailVerified":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "loginHistoryLimit":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phone":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "registeredAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "totpEncryptedSecret":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "twoFactorAuthEnabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiv1alpha1userspost,
            'dependencies':
            [
                _api_v1alpha1_users_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/api/v1alpha1/users"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/users/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_users_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/users/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/users/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_users_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/users/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/users/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_users_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/users/{name}"
)
req_collection.add_request(request)

# Endpoint: /api/v1alpha1/users/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_users_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_users_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "bio":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "disabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "emailVerified":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "loginHistoryLimit":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phone":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "registeredAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "totpEncryptedSecret":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "twoFactorAuthEnabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/api/v1alpha1/users/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/attachments, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("ungrouped="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("accepts="),
    primitives.restler_custom_payload("accepts", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/attachments"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/attachments/-/upload-from-url, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upload-from-url"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "filename":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "groupName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "policyName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/attachments/-/upload-from-url"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/attachments/upload, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upload"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"groupName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_static_string("fuzz_groupName_"),
    primitives.restler_fuzzable_uuid4("566048da-ed19-4cd3-8e0a-b7e0e1ec4d72", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"policyName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_static_string("fuzz_policyName_"),
    primitives.restler_fuzzable_uuid4("566048da-ed19-4cd3-8e0a-b7e0e1ec4d72", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/api.console.halo.run/v1alpha1/attachments/upload"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/auth-providers, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth-providers"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/auth-providers"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/auth-providers/{name}/disable, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth-providers"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("disable"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/auth-providers/{name}/disable"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/auth-providers/{name}/enable, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth-providers"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("enable"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/auth-providers/{name}/enable"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/comments, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("ownerKind="),
    primitives.restler_custom_payload("ownerKind", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("ownerName="),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_attachments_post_spec_ownerName.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/comments"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/comments, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "owner":
        {
            "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "subjectRef":
        {
            "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/comments"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/comments/{name}/reply, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reply"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "owner":
        {
            "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "quoteReply":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/comments/{name}/reply"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/indices/-/rebuild, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("indices"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("rebuild"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/indices/-/rebuild"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/notifiers/{name}/sender-config, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifiers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("sender-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/notifiers/{name}/sender-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/notifiers/{name}/sender-config, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifiers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("sender-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/notifiers/{name}/sender-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("enabled="),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_spec_enabled.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/-/bundle.css, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("bundle.css"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/-/bundle.css"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/-/bundle.js, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("bundle.js"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/-/bundle.js"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/-/install-from-uri, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("install-from-uri"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "uri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/-/install-from-uri"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/install, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("install"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"presetName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_static_string("fuzz_presetName_"),
    primitives.restler_fuzzable_uuid4("566048da-ed19-4cd3-8e0a-b7e0e1ec4d72", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"source\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/install"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/json-config, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("json-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/json-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/json-config, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("json-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/json-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/plugin-state, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin-state"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "async":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "enable":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/plugin-state"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/reload, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reload"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/reload"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/reset-config, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reset-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/reset-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/setting, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("setting"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/setting"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/upgrade, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upgrade"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"presetName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_static_string("fuzz_presetName_"),
    primitives.restler_fuzzable_uuid4("566048da-ed19-4cd3-8e0a-b7e0e1ec4d72", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"source\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/upgrade"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/plugins/{name}/upgrade-from-uri, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upgrade-from-uri"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "uri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/plugins/{name}/upgrade-from-uri"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("publishPhase="),
    primitives.restler_fuzzable_group("publishPhase", ['DRAFT','PENDING_APPROVAL','PUBLISHED','FAILED']  ,quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("categoryWithChildren="),
    primitives.restler_custom_payload("categoryWithChildren", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "content":
        {
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "post":
        {
            "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "metadata":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "finalizers":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
                }
            ,
            "spec":
                {
                    "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "categories":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "excerpt":
                        {
                            "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ,
                    "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "htmlMetas":
                    [
                        """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
                    ],
                    "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "tags":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "status":
                {
                    "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "conditions":
                    [
                        "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                        {
                            "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                            "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                            "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "contributors":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "content":
        {
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "post":
        {
            "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "metadata":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "finalizers":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
                }
            ,
            "spec":
                {
                    "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "categories":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "excerpt":
                        {
                            "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ,
                    "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "htmlMetas":
                    [
                        """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
                    ],
                    "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "tags":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "status":
                {
                    "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "conditions":
                    [
                        "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                        {
                            "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                            "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                            "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "contributors":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/content, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("snapshotName="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/content, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("snapshotName="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/content, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/head-content, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("head-content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/head-content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/publish, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("publish"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("headSnapshot="),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_posts_post_spec_headSnapshot.reader(), quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("async="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/publish"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/recycle, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("recycle"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/recycle"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/release-content, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("release-content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/release-content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/revert-content, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("revert-content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "snapshotName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/revert-content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/snapshot, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshot"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/snapshot"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/posts/{name}/unpublish, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("unpublish"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/posts/{name}/unpublish"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/replies, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("replies"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("commentName="),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_replies_post_spec_commentName.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/replies"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("contributor="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("publishPhase="),
    primitives.restler_fuzzable_group("publishPhase", ['DRAFT','PENDING_APPROVAL','PUBLISHED','FAILED']  ,quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("visible="),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "content":
        {
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "page":
        {
            "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "metadata":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "finalizers":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
                }
            ,
            "spec":
                {
                    "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "excerpt":
                        {
                            "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ,
                    "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "htmlMetas":
                    [
                        """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
                    ],
                    "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "status":
                {
                    "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "conditions":
                    [
                        "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                        {
                            "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                            "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                            "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "contributors":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "content":
        {
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "page":
        {
            "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "metadata":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "finalizers":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
                }
            ,
            "spec":
                {
                    "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "excerpt":
                        {
                            "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ,
                    "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "htmlMetas":
                    [
                        """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
                    ],
                    "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "status":
                {
                    "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "conditions":
                    [
                        "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                        {
                            "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                            "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                            "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "contributors":
                    [
                        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                    ],
                    "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
                    "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/content, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("snapshotName="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/content, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("snapshotName="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/content, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/head-content, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("head-content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/head-content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/publish, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("publish"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/publish"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/release-content, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("release-content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/release-content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/revert-content, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("revert-content"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "snapshotName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/revert-content"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/singlepages/{name}/snapshot, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshot"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/singlepages/{name}/snapshot"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/stats, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("stats"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/stats"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/tags, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/tags"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("uninstalled="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/-/activation, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("activation"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/-/activation"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/-/install-from-uri, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("install-from-uri"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "uri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/-/install-from-uri"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/install, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("install"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/install"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/activation, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("activation"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/activation"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/invalidate-cache, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("invalidate-cache"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/invalidate-cache"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/json-config, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("json-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/json-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/json-config, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("json-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/json-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/reload, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reload"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/reload"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/reset-config, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reset-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/reset-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/setting, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("setting"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/setting"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/upgrade, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upgrade"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/upgrade"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/themes/{name}/upgrade-from-uri, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upgrade-from-uri"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "uri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/themes/{name}/upgrade-from-uri"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("role="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "bio":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "phone":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "roles":
    [
        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
    ]}"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/-, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/-"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/-, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "bio":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "disabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "emailVerified":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "loginHistoryLimit":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phone":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "registeredAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "totpEncryptedSecret":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "twoFactorAuthEnabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/-"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/-/password, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("password"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "oldPassword":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/-/password"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/-/send-email-verification-code, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("send-email-verification-code"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/-/send-email-verification-code"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/-/verify-email, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("verify-email"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "code":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/-/verify-email"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/{name}/avatar, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("avatar"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/api.console.halo.run/v1alpha1/users/{name}/avatar"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/{name}/avatar, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("avatar"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/api.console.halo.run/v1alpha1/users/{name}/avatar"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/{name}/password, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("password"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/{name}/password"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/{name}/permissions, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("permissions"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/{name}/permissions"
)
req_collection.add_request(request)

# Endpoint: /apis/api.console.halo.run/v1alpha1/users/{name}/permissions, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.console.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("permissions"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "roles":
    [
        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
    ]}"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.console.halo.run/v1alpha1/users/{name}/permissions"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/categories, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_status_size.reader(), quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/categories"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/categories/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/categories/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/categories/{name}/posts, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_status_size.reader(), quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/categories/{name}/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/posts, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_status_size.reader(), quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/posts/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/posts/{name}/navigation, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("navigation"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/posts/{name}/navigation"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/singlepages, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/singlepages"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/singlepages/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/singlepages/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/tags, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/tags"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/tags/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/tags/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.content.halo.run/v1alpha1/tags/{name}/posts, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.content.halo.run/v1alpha1/tags/{name}/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/comments, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("group="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("version="),
    primitives.restler_custom_payload("version", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("kind="),
    primitives.restler_custom_payload("kind", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("name="),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("withReplies="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("replySize="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/comments"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/comments, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "owner":
        {
            "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "subjectRef":
        {
            "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/comments"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/comments/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/comments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/comments/{name}/reply, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reply"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/comments/{name}/reply"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/comments/{name}/reply, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reply"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "owner":
        {
            "avatar":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "quoteReply":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/comments/{name}/reply"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/indices/-/search, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("indices"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("search"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
    "filterExposed":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "filterPublished":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "filterRecycled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "highlightPostTag":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "highlightPreTag":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "includeCategoryNames":
    [
        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
    ],
    "includeOwnerNames":
    [
        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
    ],
    "includeTagNames":
    [
        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
    ],
    "includeTypes":
    [
        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
    ],
    "keyword":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "limit":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/indices/-/search"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/menus/-, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/menus/-"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/menus/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("menus"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/menus/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/stats/-, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("stats"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/stats/-"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/trackers/counter, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("trackers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("counter"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "hostname":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "language":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
    "plural":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "referrer":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "screen":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/trackers/counter"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/trackers/downvote, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("trackers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("downvote"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
    "plural":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/trackers/downvote"
)
req_collection.add_request(request)

# Endpoint: /apis/api.halo.run/v1alpha1/trackers/upvote, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("trackers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upvote"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
    "plural":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.halo.run/v1alpha1/trackers/upvote"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/notifiers/{name}/receiver-config, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifiers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("receiver-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/notifiers/{name}/receiver-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/notifiers/{name}/receiver-config, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifiers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("receiver-config"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/notifiers/{name}/receiver-config"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/subscriptions/{name}/unsubscribe, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("subscriptions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("unsubscribe"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("token="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/subscriptions/{name}/unsubscribe"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notification-preferences, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userspaces"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification-preferences"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notification-preferences"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notification-preferences, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userspaces"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification-preferences"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "reasonTypeNotifiers":
    [
        {
            "notifiers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "reasonType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ]}"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notification-preferences"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userspaces"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications/-/mark-specified-as-read, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userspaces"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("mark-specified-as-read"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "names":
    [
        """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
    ]}"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications/-/mark-specified-as-read"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userspaces"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications/{name}/mark-as-read, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userspaces"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("mark-as-read"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.notification.halo.run/v1alpha1/userspaces/{username}/notifications/{name}/mark-as-read"
)
req_collection.add_request(request)

# Endpoint: /apis/api.plugin.halo.run/v1alpha1/plugins/{name}/available, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("available"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.plugin.halo.run/v1alpha1/plugins/{name}/available"
)
req_collection.add_request(request)

# Endpoint: /apis/api.storage.halo.run/v1alpha1/thumbnails/-/via-uri, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("thumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("via-uri"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("uri="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_group("size", ['S','M','L','XL']  ,quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("width="),
    primitives.restler_fuzzable_group("width", ['400','800','1200','1600']  ,quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/api.storage.halo.run/v1alpha1/thumbnails/-/via-uri"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/authproviders, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authproviders"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/authproviders"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/authproviders, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authproviders"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "authType":"""),
    primitives.restler_fuzzable_group("authType", ['FORM','OAUTH2']  ,quoted=True),
    primitives.restler_static_string(""",
            "authenticationUrl":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "bindingUrl":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "configMapRef":
                {
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "helpPage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "method":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rememberMeSupport":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "settingRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "unbindUrl":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisauthhalorunv1alpha1authproviderspost,
            'dependencies':
            [
                _apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/auth.halo.run/v1alpha1/authproviders"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/authproviders/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authproviders"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/authproviders/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/authproviders/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authproviders"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/authproviders/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/authproviders/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authproviders"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/authproviders/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/authproviders/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authproviders"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "authType":"""),
    primitives.restler_fuzzable_group("authType", ['FORM','OAUTH2']  ,quoted=True),
    primitives.restler_static_string(""",
            "authenticationUrl":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "bindingUrl":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "configMapRef":
                {
                    "name":"""),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "helpPage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "method":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rememberMeSupport":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "settingRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_authproviders_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "unbindUrl":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/authproviders/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/userconnections, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userconnections"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/userconnections"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/userconnections, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userconnections"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "providerUserId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "registrationId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "updatedAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisauthhalorunv1alpha1userconnectionspost,
            'dependencies':
            [
                _apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name.writer(),
                _apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.writer()
            ]
        }

    },

],
requestId="/apis/auth.halo.run/v1alpha1/userconnections"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/userconnections/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userconnections"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/userconnections/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/userconnections/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userconnections"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/userconnections/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/userconnections/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userconnections"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/userconnections/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/auth.halo.run/v1alpha1/userconnections/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("userconnections"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "providerUserId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "registrationId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "updatedAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/auth.halo.run/v1alpha1/userconnections/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.halo.run/v1alpha1/systemconfigs/{group}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("systemconfigs"),
    primitives.restler_static_string("/"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.halo.run/v1alpha1/systemconfigs/{group}"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.halo.run/v1alpha1/systemconfigs/{group}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("systemconfigs"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("group", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.halo.run/v1alpha1/systemconfigs/{group}"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.migration.halo.run/v1alpha1/backup-files, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backup-files"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.migration.halo.run/v1alpha1/backup-files"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.migration.halo.run/v1alpha1/backups/{name}/files/{filename}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backups"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("files"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_status_filename.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.migration.halo.run/v1alpha1/backups/{name}/files/{filename}"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.migration.halo.run/v1alpha1/restorations, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("restorations"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"backupName\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"downloadUrl\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"filename\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/console.api.migration.halo.run/v1alpha1/restorations"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.notification.halo.run/v1alpha1/notifiers/default-email-notifier/verify-connection, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifiers"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("default-email-notifier"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("verify-connection"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "enable":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
    "encryption":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "host":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "port":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "sender":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.notification.halo.run/v1alpha1/notifiers/default-email-notifier/verify-connection"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.security.halo.run/v1alpha1/users/{username}/disable, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("disable"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.security.halo.run/v1alpha1/users/{username}/disable"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.security.halo.run/v1alpha1/users/{username}/enable, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("users"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_auth_halo_run_v1alpha1_userconnections_post_spec_username.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("enable"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.security.halo.run/v1alpha1/users/{username}/enable"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.storage.halo.run/v1alpha1/attachments/-/upload, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("upload"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"file\""),
    primitives.restler_static_string("; filename=\"fuzz_file.txt\"\r\nContent-Type: text/plain\r\n\r\n"),
    primitives.restler_fuzzable_string("FUZZ_FILE_CONTENT", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"filename\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz\r\nContent-Disposition: form-data; name=\"url\""),
    primitives.restler_static_string("\r\n\r\n"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("------WebKitFormBoundaryRESTlerFuzz--\r\n"),
],
requestId="/apis/console.api.storage.halo.run/v1alpha1/attachments/-/upload"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.storage.halo.run/v1alpha1/policies/{name}/configs/{group}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configs"),
    primitives.restler_static_string("/"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.storage.halo.run/v1alpha1/policies/{name}/configs/{group}"
)
req_collection.add_request(request)

# Endpoint: /apis/console.api.storage.halo.run/v1alpha1/policies/{name}/configs/{group}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("console.api.storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("configs"),
    primitives.restler_static_string("/"),
    primitives.restler_custom_payload_uuid4_suffix("group", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/console.api.storage.halo.run/v1alpha1/policies/{name}/configs/{group}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/categories, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_status_size.reader(), quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/categories"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/categories, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "children":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "postTemplate":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "preventParentPostCascadeQuery":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "postCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "visiblePostCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiscontenthalorunv1alpha1categoriespost,
            'dependencies':
            [
                _apis_content_halo_run_v1alpha1_categories_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/content.halo.run/v1alpha1/categories"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/categories/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_categories_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/categories/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/categories/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_categories_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/categories/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/categories/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_categories_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/categories/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/categories/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("categories"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_categories_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_categories_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "children":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "postTemplate":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "preventParentPostCascadeQuery":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "postCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "visiblePostCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/categories/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/comments, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/comments"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/comments, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approved":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approvedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "creationTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "ipAddress":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastReadTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "owner":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "subjectRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "top":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "userAgent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "hasNewReply":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastReplyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "replyCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "unreadReplyCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "visibleReplyCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiscontenthalorunv1alpha1commentspost,
            'dependencies':
            [
                _apis_content_halo_run_v1alpha1_comments_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/content.halo.run/v1alpha1/comments"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/comments/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_comments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/comments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/comments/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_comments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/comments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/comments/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_comments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/comments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/comments/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("comments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_comments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_comments_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approved":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approvedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "creationTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "ipAddress":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastReadTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "owner":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_comments_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "subjectRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_comments_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "top":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "userAgent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "hasNewReply":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastReplyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "replyCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "unreadReplyCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "visibleReplyCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/comments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/posts, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/posts, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "categories":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "excerpt":
                {
                    "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "htmlMetas":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "tags":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiscontenthalorunv1alpha1postspost,
            'dependencies':
            [
                _apis_content_halo_run_v1alpha1_posts_post_metadata_name.writer(),
                _apis_content_halo_run_v1alpha1_posts_post_spec_headSnapshot.writer()
            ]
        }

    },

],
requestId="/apis/content.halo.run/v1alpha1/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/posts/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_posts_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/posts/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_posts_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/posts/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_posts_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/posts/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_posts_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_posts_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "categories":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "excerpt":
                {
                    "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "htmlMetas":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "tags":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/replies, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("replies"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/replies"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/replies, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("replies"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approved":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approvedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "commentName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "creationTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "ipAddress":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "owner":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "quoteReply":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "top":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "userAgent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiscontenthalorunv1alpha1repliespost,
            'dependencies':
            [
                _apis_content_halo_run_v1alpha1_replies_post_metadata_name.writer(),
                _apis_content_halo_run_v1alpha1_replies_post_spec_commentName.writer()
            ]
        }

    },

],
requestId="/apis/content.halo.run/v1alpha1/replies"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/replies/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("replies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_replies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/replies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/replies/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("replies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_replies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/replies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/replies/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("replies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_replies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/replies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/replies/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("replies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_replies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_replies_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowNotification":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approved":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "approvedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "commentName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "content":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "creationTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "hidden":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "ipAddress":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "owner":
                {
                    "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
                    "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_replies_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "quoteReply":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "top":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "userAgent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/replies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/singlepages, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/singlepages"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/singlepages, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "excerpt":
                {
                    "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "htmlMetas":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiscontenthalorunv1alpha1singlepagespost,
            'dependencies':
            [
                _apis_content_halo_run_v1alpha1_singlepages_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/content.halo.run/v1alpha1/singlepages"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/singlepages/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/singlepages/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/singlepages/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/singlepages/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/singlepages/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/singlepages/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/singlepages/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("singlepages"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_singlepages_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "excerpt":
                {
                    "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "htmlMetas":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/singlepages/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/snapshots, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshots"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/snapshots"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/snapshots, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshots"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "contentPatch":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "parentSnapshotName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawPatch":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "subjectRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiscontenthalorunv1alpha1snapshotspost,
            'dependencies':
            [
                _apis_content_halo_run_v1alpha1_snapshots_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/content.halo.run/v1alpha1/snapshots"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/snapshots/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshots"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/snapshots/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/snapshots/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshots"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/snapshots/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/snapshots/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshots"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/snapshots/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/snapshots/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshots"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "contentPatch":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "parentSnapshotName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawPatch":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "subjectRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_snapshots_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/snapshots/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/tags, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/tags"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/tags, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "color":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "postCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "visiblePostCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apiscontenthalorunv1alpha1tagspost,
            'dependencies':
            [
                _apis_content_halo_run_v1alpha1_tags_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/content.halo.run/v1alpha1/tags"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/tags/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_tags_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/tags/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/tags/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_tags_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/tags/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/tags/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_tags_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/tags/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/content.halo.run/v1alpha1/tags/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("tags"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_tags_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_content_halo_run_v1alpha1_tags_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "color":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "postCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "visiblePostCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/content.halo.run/v1alpha1/tags/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/metrics.halo.run/v1alpha1/counters, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("metrics.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("counters"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/metrics.halo.run/v1alpha1/counters"
)
req_collection.add_request(request)

# Endpoint: /apis/metrics.halo.run/v1alpha1/counters, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("metrics.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("counters"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "approvedComment":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "downvote":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "totalComment":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "upvote":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "visit":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apismetricshalorunv1alpha1counterspost,
            'dependencies':
            [
                _apis_metrics_halo_run_v1alpha1_counters_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/metrics.halo.run/v1alpha1/counters"
)
req_collection.add_request(request)

# Endpoint: /apis/metrics.halo.run/v1alpha1/counters/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("metrics.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("counters"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/metrics.halo.run/v1alpha1/counters/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/metrics.halo.run/v1alpha1/counters/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("metrics.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("counters"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/metrics.halo.run/v1alpha1/counters/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/metrics.halo.run/v1alpha1/counters/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("metrics.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("counters"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/metrics.halo.run/v1alpha1/counters/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/metrics.halo.run/v1alpha1/counters/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("metrics.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("counters"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "approvedComment":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "downvote":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_metrics_halo_run_v1alpha1_counters_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "totalComment":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "upvote":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
    "visit":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/metrics.halo.run/v1alpha1/counters/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/migration.halo.run/v1alpha1/backups, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backups"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_status_size.reader(), quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/migration.halo.run/v1alpha1/backups"
)
req_collection.add_request(request)

# Endpoint: /apis/migration.halo.run/v1alpha1/backups, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backups"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "expiresAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "format":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "completionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "failureMessage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "failureReason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "filename":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['PENDING','RUNNING','SUCCEEDED','FAILED']  ,quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "startTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apismigrationhalorunv1alpha1backupspost,
            'dependencies':
            [
                _apis_migration_halo_run_v1alpha1_backups_post_metadata_name.writer(),
                _apis_migration_halo_run_v1alpha1_backups_post_status_filename.writer(),
                _apis_migration_halo_run_v1alpha1_backups_post_status_size.writer()
            ]
        }

    },

],
requestId="/apis/migration.halo.run/v1alpha1/backups"
)
req_collection.add_request(request)

# Endpoint: /apis/migration.halo.run/v1alpha1/backups/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/migration.halo.run/v1alpha1/backups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/migration.halo.run/v1alpha1/backups/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/migration.halo.run/v1alpha1/backups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/migration.halo.run/v1alpha1/backups/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/migration.halo.run/v1alpha1/backups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/migration.halo.run/v1alpha1/backups/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("migration.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("backups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_migration_halo_run_v1alpha1_backups_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "expiresAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "format":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "completionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "failureMessage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "failureReason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "filename":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['PENDING','RUNNING','SUCCEEDED','FAILED']  ,quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "startTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/migration.halo.run/v1alpha1/backups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifications, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifications"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifications, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "htmlContent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastReadAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "rawContent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "recipient":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "unread":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisnotificationhalorunv1alpha1notificationspost,
            'dependencies':
            [
                _apis_notification_halo_run_v1alpha1_notifications_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/notification.halo.run/v1alpha1/notifications"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifications/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifications/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifications/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifications/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifications/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifications/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifications/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifications_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "htmlContent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastReadAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "rawContent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "recipient":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "unread":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifications/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notificationtemplates, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notificationtemplates"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notificationtemplates"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notificationtemplates, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notificationtemplates"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "reasonSelector":
                {
                    "language":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reasonType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "template":
                {
                    "htmlBody":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "rawBody":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisnotificationhalorunv1alpha1notificationtemplatespost,
            'dependencies':
            [
                _apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/notification.halo.run/v1alpha1/notificationtemplates"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notificationtemplates/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notificationtemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notificationtemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notificationtemplates/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notificationtemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notificationtemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notificationtemplates/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notificationtemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notificationtemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notificationtemplates/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notificationtemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notificationtemplates_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "reasonSelector":
                {
                    "language":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reasonType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "template":
                {
                    "htmlBody":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "rawBody":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notificationtemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifierDescriptors, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifierDescriptors"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifierDescriptors"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifierDescriptors, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifierDescriptors"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "notifierExtName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "receiverSettingRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "senderSettingRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisnotificationhalorunv1alpha1notifierDescriptorspost,
            'dependencies':
            [
                _apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/notification.halo.run/v1alpha1/notifierDescriptors"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifierDescriptors"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifierDescriptors"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifierDescriptors"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notifierDescriptors"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "notifierExtName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "receiverSettingRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "senderSettingRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_notifierDescriptors_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/notifierDescriptors/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasons, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasons"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasons"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasons, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasons"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "attributes":
                {
                    "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("""
                }
            ,
            "author":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "reasonType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "subject":
                {
                    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisnotificationhalorunv1alpha1reasonspost,
            'dependencies':
            [
                _apis_notification_halo_run_v1alpha1_reasons_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/notification.halo.run/v1alpha1/reasons"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasons/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasons"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasons/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasons/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasons"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasons/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasons/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasons"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasons/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasons/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasons"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "attributes":
                {
                    "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string("""
                }
            ,
            "author":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "reasonType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "subject":
                {
                    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasons_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasons/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasontypes, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasontypes"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasontypes"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasontypes, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasontypes"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "properties":
            [
                {
                    "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "optional":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ]
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisnotificationhalorunv1alpha1reasontypespost,
            'dependencies':
            [
                _apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/notification.halo.run/v1alpha1/reasontypes"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasontypes/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasontypes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasontypes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasontypes/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasontypes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasontypes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasontypes/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasontypes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasontypes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/reasontypes/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reasontypes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "properties":
            [
                {
                    "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_reasontypes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "optional":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ]
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/reasontypes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/subscriptions, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("subscriptions"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/subscriptions"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/subscriptions, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("subscriptions"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "disabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "reason":
                {
                    "expression":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reasonType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "subject":
                        {
                            "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                        }
                }
            ,
            "subscriber":
                {
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "unsubscribeToken":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisnotificationhalorunv1alpha1subscriptionspost,
            'dependencies':
            [
                _apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/notification.halo.run/v1alpha1/subscriptions"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/subscriptions/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("subscriptions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/subscriptions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/subscriptions/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("subscriptions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/subscriptions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/subscriptions/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("subscriptions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/subscriptions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/notification.halo.run/v1alpha1/subscriptions/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("notification.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("subscriptions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "disabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "reason":
                {
                    "expression":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reasonType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "subject":
                        {
                            "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                        }
                }
            ,
            "subscriber":
                {
                    "name":"""),
    primitives.restler_static_string(_apis_notification_halo_run_v1alpha1_subscriptions_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "unsubscribeToken":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/notification.halo.run/v1alpha1/subscriptions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensiondefinitions, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensiondefinitions"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensiondefinitions"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensiondefinitions, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensiondefinitions"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "className":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "extensionPointName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "icon":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apispluginhalorunv1alpha1extensiondefinitionspost,
            'dependencies':
            [
                _apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/plugin.halo.run/v1alpha1/extensiondefinitions"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensiondefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensiondefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensiondefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensiondefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensiondefinitions_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "className":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "extensionPointName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "icon":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensiondefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensionpointdefinitions, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensionpointdefinitions"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensionpointdefinitions"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensionpointdefinitions, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensionpointdefinitions"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "className":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "icon":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "type":"""),
    primitives.restler_fuzzable_group("type", ['SINGLETON','MULTI_INSTANCE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apispluginhalorunv1alpha1extensionpointdefinitionspost,
            'dependencies':
            [
                _apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/plugin.halo.run/v1alpha1/extensionpointdefinitions"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensionpointdefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensionpointdefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensionpointdefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("extensionpointdefinitions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_extensionpointdefinitions_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "className":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "icon":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "type":"""),
    primitives.restler_fuzzable_group("type", ['SINGLETON','MULTI_INSTANCE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/extensionpointdefinitions/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/plugins, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/plugins"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/plugins, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "author":
                {
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "configMapName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "enabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "homepage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "issues":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "license":
            [
                {
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pluginDependencies":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "repo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "requires":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "settingName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "entry":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastProbeState":"""),
    primitives.restler_fuzzable_group("lastProbeState", ['CREATED','DISABLED','RESOLVED','STARTED','STOPPED','FAILED','UNLOADED']  ,quoted=True),
    primitives.restler_static_string(""",
            "lastStartTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "loadLocation":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['PENDING','STARTING','CREATED','DISABLING','DISABLED','RESOLVED','STARTED','STOPPED','FAILED','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
            "stylesheet":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apispluginhalorunv1alpha1pluginspost,
            'dependencies':
            [
                _apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.writer(),
                _apis_plugin_halo_run_v1alpha1_plugins_post_spec_enabled.writer()
            ]
        }

    },

],
requestId="/apis/plugin.halo.run/v1alpha1/plugins"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/plugins/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/plugins/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/plugins/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/plugins/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/plugins/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/plugins/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/plugins/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugins"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "author":
                {
                    "name":"""),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "configMapName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "enabled":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "homepage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "issues":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "license":
            [
                {
                    "name":"""),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_plugins_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pluginDependencies":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "repo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "requires":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "settingName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "entry":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastProbeState":"""),
    primitives.restler_fuzzable_group("lastProbeState", ['CREATED','DISABLED','RESOLVED','STARTED','STOPPED','FAILED','UNLOADED']  ,quoted=True),
    primitives.restler_static_string(""",
            "lastStartTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "loadLocation":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['PENDING','STARTING','CREATED','DISABLING','DISABLED','RESOLVED','STARTED','STOPPED','FAILED','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
            "stylesheet":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/plugins/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/reverseproxies, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reverseproxies"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/reverseproxies"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/reverseproxies, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reverseproxies"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "rules":
    [
        {
            "file":
                {
                    "directory":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "filename":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "path":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ]}"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apispluginhalorunv1alpha1reverseproxiespost,
            'dependencies':
            [
                _apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/plugin.halo.run/v1alpha1/reverseproxies"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/reverseproxies/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reverseproxies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/reverseproxies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/reverseproxies/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reverseproxies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/reverseproxies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/reverseproxies/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reverseproxies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/reverseproxies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/plugin.halo.run/v1alpha1/reverseproxies/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("plugin.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("reverseproxies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_plugin_halo_run_v1alpha1_reverseproxies_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "rules":
    [
        {
            "file":
                {
                    "directory":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "filename":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "path":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ]}"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/plugin.halo.run/v1alpha1/reverseproxies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/devices, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/devices"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/devices, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "ipAddress":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastAccessedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "lastAuthenticatedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "principalName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rememberMeSeriesId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "sessionId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "userAgent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "browser":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "os":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apissecurityhalorunv1alpha1devicespost,
            'dependencies':
            [
                _apis_security_halo_run_v1alpha1_devices_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/security.halo.run/v1alpha1/devices"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/devices/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_devices_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/devices/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/devices/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_devices_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/devices/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/devices/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_devices_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/devices/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/devices/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_devices_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_devices_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "ipAddress":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "lastAccessedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "lastAuthenticatedTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "principalName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rememberMeSeriesId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "sessionId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "userAgent":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "browser":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "os":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/devices/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/personalaccesstokens, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/personalaccesstokens"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/personalaccesstokens, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "expiresAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "lastUsed":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "revoked":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "revokesAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "roles":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "scopes":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "tokenId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apissecurityhalorunv1alpha1personalaccesstokenspost,
            'dependencies':
            [
                _apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name.writer()
            ]
        }

    },

],
requestId="/apis/security.halo.run/v1alpha1/personalaccesstokens"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/personalaccesstokens/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/personalaccesstokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/personalaccesstokens/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/personalaccesstokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/personalaccesstokens/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/personalaccesstokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/personalaccesstokens/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "expiresAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "lastUsed":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_personalaccesstokens_post_spec_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "revoked":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "revokesAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "roles":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "scopes":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "tokenId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/personalaccesstokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/remembermetokens, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("remembermetokens"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/remembermetokens"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/remembermetokens, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("remembermetokens"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "lastUsed":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "series":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "tokenValue":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apissecurityhalorunv1alpha1remembermetokenspost,
            'dependencies':
            [
                _apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/security.halo.run/v1alpha1/remembermetokens"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/remembermetokens/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("remembermetokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/remembermetokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/remembermetokens/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("remembermetokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/remembermetokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/remembermetokens/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("remembermetokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/remembermetokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/security.halo.run/v1alpha1/remembermetokens/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("remembermetokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_security_halo_run_v1alpha1_remembermetokens_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "lastUsed":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "series":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "tokenValue":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/security.halo.run/v1alpha1/remembermetokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/attachments, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/attachments"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/attachments, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "groupName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "mediaType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "ownerName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "policyName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "tags":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ]
        }
    ,
    "status":
        {
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "thumbnails":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisstoragehalorunv1alpha1attachmentspost,
            'dependencies':
            [
                _apis_storage_halo_run_v1alpha1_attachments_post_metadata_name.writer(),
                _apis_storage_halo_run_v1alpha1_attachments_post_spec_ownerName.writer()
            ]
        }

    },

],
requestId="/apis/storage.halo.run/v1alpha1/attachments"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/attachments/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/attachments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/attachments/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/attachments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/attachments/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/attachments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/attachments/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("attachments"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_attachments_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "groupName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "mediaType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "ownerName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "policyName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "tags":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ]
        }
    ,
    "status":
        {
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "thumbnails":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/attachments/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/groups, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("groups"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/groups"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/groups, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("groups"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "totalAttachments":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "updateTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisstoragehalorunv1alpha1groupspost,
            'dependencies':
            [
                _apis_storage_halo_run_v1alpha1_groups_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/storage.halo.run/v1alpha1/groups"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/groups/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("groups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_groups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/groups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/groups/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("groups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_groups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/groups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/groups/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("groups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_groups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/groups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/groups/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("groups"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_groups_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_groups_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "totalAttachments":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "updateTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/groups/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/localthumbnails, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("localthumbnails"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/localthumbnails"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/localthumbnails, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("localthumbnails"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "filePath":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "imageSignature":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "imageUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_group("size", ['S','M','L','XL']  ,quoted=True),
    primitives.restler_static_string(""",
            "thumbSignature":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "thumbnailUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['PENDING','SUCCEEDED','FAILED']  ,quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisstoragehalorunv1alpha1localthumbnailspost,
            'dependencies':
            [
                _apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/storage.halo.run/v1alpha1/localthumbnails"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/localthumbnails/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("localthumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/localthumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/localthumbnails/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("localthumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/localthumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/localthumbnails/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("localthumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/localthumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/localthumbnails/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("localthumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_localthumbnails_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "filePath":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "imageSignature":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "imageUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_group("size", ['S','M','L','XL']  ,quoted=True),
    primitives.restler_static_string(""",
            "thumbSignature":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "thumbnailUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['PENDING','SUCCEEDED','FAILED']  ,quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/localthumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policies, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policies"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policies, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "configMapName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "templateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisstoragehalorunv1alpha1policiespost,
            'dependencies':
            [
                _apis_storage_halo_run_v1alpha1_policies_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/storage.halo.run/v1alpha1/policies"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policies/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policies/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policies/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policies/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policies"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policies_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policies_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "configMapName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "templateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policies/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policytemplates, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policytemplates"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policytemplates"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policytemplates, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policytemplates"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "settingName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisstoragehalorunv1alpha1policytemplatespost,
            'dependencies':
            [
                _apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/storage.halo.run/v1alpha1/policytemplates"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policytemplates/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policytemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policytemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policytemplates/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policytemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policytemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policytemplates/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policytemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policytemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/policytemplates/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("policytemplates"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_policytemplates_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "settingName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/policytemplates/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/thumbnails, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("thumbnails"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/thumbnails"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/thumbnails, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("thumbnails"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "imageSignature":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "imageUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_group("size", ['S','M','L','XL']  ,quoted=True),
    primitives.restler_static_string(""",
            "thumbnailUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisstoragehalorunv1alpha1thumbnailspost,
            'dependencies':
            [
                _apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/storage.halo.run/v1alpha1/thumbnails"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/thumbnails/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("thumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/thumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/thumbnails/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("thumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/thumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/thumbnails/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("thumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/thumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/storage.halo.run/v1alpha1/thumbnails/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("storage.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("thumbnails"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_storage_halo_run_v1alpha1_thumbnails_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "imageSignature":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "imageUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "size":"""),
    primitives.restler_fuzzable_group("size", ['S','M','L','XL']  ,quoted=True),
    primitives.restler_static_string(""",
            "thumbnailUri":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/storage.halo.run/v1alpha1/thumbnails/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/theme.halo.run/v1alpha1/themes, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("theme.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/theme.halo.run/v1alpha1/themes"
)
req_collection.add_request(request)

# Endpoint: /apis/theme.halo.run/v1alpha1/themes, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("theme.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "author":
                {
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "configMapName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "customTemplates":
                {
                    "category":
                    [
                        {
                            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "file":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                            "screenshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "page":
                    [
                        {
                            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "file":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                            "screenshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "post":
                    [
                        {
                            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "file":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                            "screenshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ]
                }
            ,
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "homepage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "issues":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "license":
            [
                {
                    "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
                    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "repo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "requires":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "settingName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "location":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['READY','FAILED','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),
    
    {

        'post_send':
        {
            'parser': parse_apisthemehalorunv1alpha1themespost,
            'dependencies':
            [
                _apis_theme_halo_run_v1alpha1_themes_post_metadata_name.writer()
            ]
        }

    },

],
requestId="/apis/theme.halo.run/v1alpha1/themes"
)
req_collection.add_request(request)

# Endpoint: /apis/theme.halo.run/v1alpha1/themes/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("theme.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/theme.halo.run/v1alpha1/themes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/theme.halo.run/v1alpha1/themes/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("theme.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/theme.halo.run/v1alpha1/themes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/theme.halo.run/v1alpha1/themes/{name}, method: Patch
request = requests.Request([
    primitives.restler_static_string("PATCH "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("theme.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/theme.halo.run/v1alpha1/themes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/theme.halo.run/v1alpha1/themes/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("theme.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("themes"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "author":
                {
                    "name":"""),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "website":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "configMapName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "customTemplates":
                {
                    "category":
                    [
                        {
                            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "file":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                            "screenshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "page":
                    [
                        {
                            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "file":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                            "screenshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ],
                    "post":
                    [
                        {
                            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "file":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                            "name":"""),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                            "screenshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                        }
                    ]
                }
            ,
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "displayName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "homepage":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "issues":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "license":
            [
                {
                    "name":"""),
    primitives.restler_static_string(_apis_theme_halo_run_v1alpha1_themes_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "url":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "logo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "repo":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "requires":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "settingName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "location":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_group("phase", ['READY','FAILED','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/theme.halo.run/v1alpha1/themes/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.auth.halo.run/v1alpha1/user-connections/{registerId}/disconnect, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.auth.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("user-connections"),
    primitives.restler_static_string("/"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("disconnect"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.auth.halo.run/v1alpha1/user-connections/{registerId}/disconnect"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("page="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("size="),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("labelSelector="),
    primitives.restler_custom_payload("labelSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("fieldSelector="),
    primitives.restler_custom_payload("fieldSelector", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("sort="),
    primitives.restler_custom_payload("sort", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("publishPhase="),
    primitives.restler_fuzzable_group("publishPhase", ['DRAFT','PENDING_APPROVAL','PUBLISHED','FAILED']  ,quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("keyword="),
    primitives.restler_custom_payload("keyword", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("categoryWithChildren="),
    primitives.restler_custom_payload("categoryWithChildren", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "categories":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "excerpt":
                {
                    "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "htmlMetas":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "tags":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts/{name}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "allowComment":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "baseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "categories":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "cover":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "deleted":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "excerpt":
                {
                    "autoGenerate":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                    "raw":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ,
            "headSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "htmlMetas":
            [
                """),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("""
            ],
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "pinned":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "priority":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "publish":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "publishTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "releaseSnapshot":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "slug":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "tags":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "template":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "title":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "visible":"""),
    primitives.restler_fuzzable_group("visible", ['PUBLIC','INTERNAL','PRIVATE']  ,quoted=True),
    primitives.restler_static_string("""
        }
    ,
    "status":
        {
            "commentsCount":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "conditions":
            [
                "empty":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
                {
                    "lastTransitionTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
                    "message":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "reason":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "status":"""),
    primitives.restler_fuzzable_group("status", ['TRUE','FALSE','UNKNOWN']  ,quoted=True),
    primitives.restler_static_string(""",
                    "type":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
            ],
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "excerpt":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "hideFromList":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "inProgress":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "observedVersion":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string(""",
            "permalink":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "phase":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts/{name}/draft, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("draft"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("patched="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts/{name}/draft"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts/{name}/draft, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("draft"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "contentPatch":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "contributors":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "lastModifyTime":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "owner":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "parentSnapshotName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawPatch":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "rawType":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "subjectRef":
                {
                    "group":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
                    "name":"""),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=True),
    primitives.restler_static_string(""",
                    "version":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
                }
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts/{name}/draft"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts/{name}/publish, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("publish"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts/{name}/publish"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts/{name}/recycle, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("recycle"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts/{name}/recycle"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/posts/{name}/unpublish, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("posts"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("unpublish"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/posts/{name}/unpublish"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.content.halo.run/v1alpha1/snapshots/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.content.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("snapshots"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("postName="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string("&"),
    primitives.restler_static_string("patched="),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.content.halo.run/v1alpha1/snapshots/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.halo.run/v1alpha1/annotationsettings, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("annotationsettings"),
    primitives.restler_static_string("?"),
    primitives.restler_static_string("targetRef="),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.halo.run/v1alpha1/annotationsettings"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.halo.run/v1alpha1/user-preferences/{group}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("user-preferences"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_spec_targetRef_group.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.halo.run/v1alpha1/user-preferences/{group}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.halo.run/v1alpha1/user-preferences/{group}, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("user-preferences"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_spec_targetRef_group.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.halo.run/v1alpha1/user-preferences/{group}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/settings, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authentications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("two-factor"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/settings"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/settings/disabled, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authentications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("two-factor"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("disabled"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/settings/disabled"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/settings/enabled, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authentications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("two-factor"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("settings"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("enabled"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/settings/enabled"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/totp, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authentications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("two-factor"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("totp"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "code":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "secret":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/totp"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/totp/-, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authentications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("two-factor"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("totp"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("-"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/totp/-"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/totp/auth-link, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("authentications"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("two-factor"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("totp"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("auth-link"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/authentications/two-factor/totp/auth-link"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/devices, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/devices"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/devices/{deviceId}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("devices"),
    primitives.restler_static_string("/"),
    primitives.restler_fuzzable_string("fuzzstring", quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/devices/{deviceId}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "apiVersion":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "kind":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "metadata":
        {
            "annotations":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "creationTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "deletionTimestamp":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "finalizers":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "generateName":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "labels":"""),
    primitives.restler_fuzzable_object("{ \"fuzz\": false }"),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "version":"""),
    primitives.restler_fuzzable_int("1"),
    primitives.restler_static_string("""
        }
    ,
    "spec":
        {
            "description":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "expiresAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "lastUsed":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "name":"""),
    primitives.restler_custom_payload_uuid4_suffix("name", quoted=True),
    primitives.restler_static_string(""",
            "revoked":"""),
    primitives.restler_fuzzable_bool("true"),
    primitives.restler_static_string(""",
            "revokesAt":"""),
    primitives.restler_fuzzable_datetime("2019-06-26T20:20:39+00:00", quoted=True),
    primitives.restler_static_string(""",
            "roles":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "scopes":
            [
                """),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
            ],
            "tokenId":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
            "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("""
        }
    }"""),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}, method: Delete
request = requests.Request([
    primitives.restler_static_string("DELETE "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}, method: Get
request = requests.Request([
    primitives.restler_static_string("GET "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}/actions/restoration, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("actions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("restoration"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}/actions/restoration"
)
req_collection.add_request(request)

# Endpoint: /apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}/actions/revocation, method: Put
request = requests.Request([
    primitives.restler_static_string("PUT "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("apis"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("uc.api.security.halo.run"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("v1alpha1"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("personalaccesstokens"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string(_api_v1alpha1_annotationsettings_post_metadata_name.reader(), quoted=False),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("actions"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("revocation"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),

],
requestId="/apis/uc.api.security.halo.run/v1alpha1/personalaccesstokens/{name}/actions/revocation"
)
req_collection.add_request(request)

# Endpoint: /system/setup, method: Post
request = requests.Request([
    primitives.restler_static_string("POST "),
    primitives.restler_basepath(""),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("system"),
    primitives.restler_static_string("/"),
    primitives.restler_static_string("setup"),
    primitives.restler_static_string(" HTTP/1.1\r\n"),
    primitives.restler_static_string("Accept: application/json\r\n"),
    primitives.restler_static_string("Host: 127.0.0.1:8090\r\n"),
    primitives.restler_static_string("Content-Type: "),
    primitives.restler_static_string("application/json"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_refreshable_authentication_token("authentication_token_tag"),
    primitives.restler_static_string("\r\n"),
    primitives.restler_static_string("{"),
    primitives.restler_static_string("""
    "email":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "externalUrl":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "language":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "password":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "siteTitle":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string(""",
    "username":"""),
    primitives.restler_fuzzable_string("fuzzstring", quoted=True),
    primitives.restler_static_string("}"),
    primitives.restler_static_string("\r\n"),

],
requestId="/system/setup"
)
req_collection.add_request(request)
