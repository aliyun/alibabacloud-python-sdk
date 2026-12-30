# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import builtins as _builtins
import importlib as _importlib

from typing import Dict

from alibabacloud_appstream_center20210901 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.core import DaraCore
from darabonba.runtime import RuntimeOptions

def _get_product_version(package_name):
  try:
    return _importlib.import_module('importlib.metadata').version(package_name) or 'u'
  except ImportError:
    try:
      return _importlib.import_module('pkg_resources').get_distribution(package_name).version or 'u'
    except Exception:
      pass
  except Exception:
    pass
  try:
    return _importlib.import_module(__package__).__version__ or 'u'
  except Exception:
    return 'u'

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        _endpoint_source = _builtins.getattr(self, '_endpoint', None)
        self._product_id = 'appstream-center'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('appstream-center', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)
        if _builtins.getattr(self, '_attribute_map', None) is not None:
            if self._attribute_map.key is None:
                self._attribute_map.key = {}
            self._attribute_map.key['productVersion'] = _get_product_version("alibabacloud_appstream_center20210901")
            if not _builtins.getattr(self, '_endpoint', None):
                self._attribute_map.key['endpointSource'] = 'u'
            elif _builtins.getattr(self, '_endpoint', None) != _endpoint_source:
                self._attribute_map.key['endpointSource'] = 'l'
            else:
                self._attribute_map.key['endpointSource'] = 'p'

    def get_endpoint(
        self,
        product_id: str,
        region_id: str,
        endpoint_rule: str,
        network: str,
        suffix: str,
        endpoint_map: Dict[str, str],
        endpoint: str,
    ) -> str:
        if not DaraCore.is_null(endpoint):
            return endpoint
        if not DaraCore.is_null(endpoint_map) and not DaraCore.is_null(endpoint_map.get(region_id)):
            return endpoint_map.get(region_id)
        return Utils.get_endpoint_rules(product_id, region_id, endpoint_rule, network, suffix)

    def add_provider_template_to_model_template_with_options(
        self,
        request: main_models.AddProviderTemplateToModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddProviderTemplateToModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddProviderTemplateToModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddProviderTemplateToModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_provider_template_to_model_template_with_options_async(
        self,
        request: main_models.AddProviderTemplateToModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddProviderTemplateToModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddProviderTemplateToModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddProviderTemplateToModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_provider_template_to_model_template(
        self,
        request: main_models.AddProviderTemplateToModelTemplateRequest,
    ) -> main_models.AddProviderTemplateToModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.add_provider_template_to_model_template_with_options(request, runtime)

    async def add_provider_template_to_model_template_async(
        self,
        request: main_models.AddProviderTemplateToModelTemplateRequest,
    ) -> main_models.AddProviderTemplateToModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.add_provider_template_to_model_template_with_options_async(request, runtime)

    def approve_ota_task_with_options(
        self,
        request: main_models.ApproveOtaTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ApproveOtaTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.ota_type):
            body['OtaType'] = request.ota_type
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ApproveOtaTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApproveOtaTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def approve_ota_task_with_options_async(
        self,
        request: main_models.ApproveOtaTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ApproveOtaTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.ota_type):
            body['OtaType'] = request.ota_type
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ApproveOtaTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApproveOtaTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def approve_ota_task(
        self,
        request: main_models.ApproveOtaTaskRequest,
    ) -> main_models.ApproveOtaTaskResponse:
        runtime = RuntimeOptions()
        return self.approve_ota_task_with_options(request, runtime)

    async def approve_ota_task_async(
        self,
        request: main_models.ApproveOtaTaskRequest,
    ) -> main_models.ApproveOtaTaskResponse:
        runtime = RuntimeOptions()
        return await self.approve_ota_task_with_options_async(request, runtime)

    def assign_wuying_server_private_addresses_with_options(
        self,
        request: main_models.AssignWuyingServerPrivateAddressesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssignWuyingServerPrivateAddressesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.secondary_private_ip_address_count):
            body['SecondaryPrivateIpAddressCount'] = request.secondary_private_ip_address_count
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AssignWuyingServerPrivateAddresses',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssignWuyingServerPrivateAddressesResponse(),
            self.call_api(params, req, runtime)
        )

    async def assign_wuying_server_private_addresses_with_options_async(
        self,
        request: main_models.AssignWuyingServerPrivateAddressesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AssignWuyingServerPrivateAddressesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.secondary_private_ip_address_count):
            body['SecondaryPrivateIpAddressCount'] = request.secondary_private_ip_address_count
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AssignWuyingServerPrivateAddresses',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AssignWuyingServerPrivateAddressesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def assign_wuying_server_private_addresses(
        self,
        request: main_models.AssignWuyingServerPrivateAddressesRequest,
    ) -> main_models.AssignWuyingServerPrivateAddressesResponse:
        runtime = RuntimeOptions()
        return self.assign_wuying_server_private_addresses_with_options(request, runtime)

    async def assign_wuying_server_private_addresses_async(
        self,
        request: main_models.AssignWuyingServerPrivateAddressesRequest,
    ) -> main_models.AssignWuyingServerPrivateAddressesResponse:
        runtime = RuntimeOptions()
        return await self.assign_wuying_server_private_addresses_with_options_async(request, runtime)

    def authorize_instance_group_with_options(
        self,
        tmp_req: main_models.AuthorizeInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AuthorizeInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.AuthorizeInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.user_meta):
            request.user_meta_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_meta, 'UserMeta', 'json')
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        body_flat = {}
        if not DaraCore.is_null(request.authorize_user_group_ids):
            body_flat['AuthorizeUserGroupIds'] = request.authorize_user_group_ids
        if not DaraCore.is_null(request.authorize_user_ids):
            body_flat['AuthorizeUserIds'] = request.authorize_user_ids
        if not DaraCore.is_null(request.avatar_id):
            body['AvatarId'] = request.avatar_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.un_authorize_user_group_ids):
            body_flat['UnAuthorizeUserGroupIds'] = request.un_authorize_user_group_ids
        if not DaraCore.is_null(request.un_authorize_user_ids):
            body_flat['UnAuthorizeUserIds'] = request.un_authorize_user_ids
        if not DaraCore.is_null(request.user_meta_shrink):
            body['UserMeta'] = request.user_meta_shrink
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AuthorizeInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AuthorizeInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def authorize_instance_group_with_options_async(
        self,
        tmp_req: main_models.AuthorizeInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AuthorizeInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.AuthorizeInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.user_meta):
            request.user_meta_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_meta, 'UserMeta', 'json')
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        body_flat = {}
        if not DaraCore.is_null(request.authorize_user_group_ids):
            body_flat['AuthorizeUserGroupIds'] = request.authorize_user_group_ids
        if not DaraCore.is_null(request.authorize_user_ids):
            body_flat['AuthorizeUserIds'] = request.authorize_user_ids
        if not DaraCore.is_null(request.avatar_id):
            body['AvatarId'] = request.avatar_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.un_authorize_user_group_ids):
            body_flat['UnAuthorizeUserGroupIds'] = request.un_authorize_user_group_ids
        if not DaraCore.is_null(request.un_authorize_user_ids):
            body_flat['UnAuthorizeUserIds'] = request.un_authorize_user_ids
        if not DaraCore.is_null(request.user_meta_shrink):
            body['UserMeta'] = request.user_meta_shrink
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AuthorizeInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AuthorizeInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def authorize_instance_group(
        self,
        request: main_models.AuthorizeInstanceGroupRequest,
    ) -> main_models.AuthorizeInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.authorize_instance_group_with_options(request, runtime)

    async def authorize_instance_group_async(
        self,
        request: main_models.AuthorizeInstanceGroupRequest,
    ) -> main_models.AuthorizeInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.authorize_instance_group_with_options_async(request, runtime)

    def authorize_users_for_app_with_options(
        self,
        tmp_req: main_models.AuthorizeUsersForAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AuthorizeUsersForAppResponse:
        tmp_req.validate()
        request = main_models.AuthorizeUsersForAppShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.user_meta):
            request.user_meta_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_meta, 'UserMeta', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.authorize_user_ids):
            body['AuthorizeUserIds'] = request.authorize_user_ids
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.un_authorize_user_ids):
            body['UnAuthorizeUserIds'] = request.un_authorize_user_ids
        if not DaraCore.is_null(request.user_meta_shrink):
            body['UserMeta'] = request.user_meta_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AuthorizeUsersForApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AuthorizeUsersForAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def authorize_users_for_app_with_options_async(
        self,
        tmp_req: main_models.AuthorizeUsersForAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AuthorizeUsersForAppResponse:
        tmp_req.validate()
        request = main_models.AuthorizeUsersForAppShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.user_meta):
            request.user_meta_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_meta, 'UserMeta', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.authorize_user_ids):
            body['AuthorizeUserIds'] = request.authorize_user_ids
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.un_authorize_user_ids):
            body['UnAuthorizeUserIds'] = request.un_authorize_user_ids
        if not DaraCore.is_null(request.user_meta_shrink):
            body['UserMeta'] = request.user_meta_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AuthorizeUsersForApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AuthorizeUsersForAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def authorize_users_for_app(
        self,
        request: main_models.AuthorizeUsersForAppRequest,
    ) -> main_models.AuthorizeUsersForAppResponse:
        runtime = RuntimeOptions()
        return self.authorize_users_for_app_with_options(request, runtime)

    async def authorize_users_for_app_async(
        self,
        request: main_models.AuthorizeUsersForAppRequest,
    ) -> main_models.AuthorizeUsersForAppResponse:
        runtime = RuntimeOptions()
        return await self.authorize_users_for_app_with_options_async(request, runtime)

    def batch_config_runtime_channel_with_options(
        self,
        request: main_models.BatchConfigRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchConfigRuntimeChannelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.channel_configs):
            body['ChannelConfigs'] = request.channel_configs
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BatchConfigRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchConfigRuntimeChannelResponse(),
            self.call_api(params, req, runtime)
        )

    async def batch_config_runtime_channel_with_options_async(
        self,
        request: main_models.BatchConfigRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchConfigRuntimeChannelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.channel_configs):
            body['ChannelConfigs'] = request.channel_configs
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BatchConfigRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchConfigRuntimeChannelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def batch_config_runtime_channel(
        self,
        request: main_models.BatchConfigRuntimeChannelRequest,
    ) -> main_models.BatchConfigRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return self.batch_config_runtime_channel_with_options(request, runtime)

    async def batch_config_runtime_channel_async(
        self,
        request: main_models.BatchConfigRuntimeChannelRequest,
    ) -> main_models.BatchConfigRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return await self.batch_config_runtime_channel_with_options_async(request, runtime)

    def batch_create_llm_templates_with_options(
        self,
        request: main_models.BatchCreateLlmTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchCreateLlmTemplatesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.llm_template_items):
            body['LlmTemplateItems'] = request.llm_template_items
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.provider_name):
            body['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_template_id):
            body['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BatchCreateLlmTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchCreateLlmTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def batch_create_llm_templates_with_options_async(
        self,
        request: main_models.BatchCreateLlmTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchCreateLlmTemplatesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.llm_template_items):
            body['LlmTemplateItems'] = request.llm_template_items
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.provider_name):
            body['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_template_id):
            body['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BatchCreateLlmTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchCreateLlmTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def batch_create_llm_templates(
        self,
        request: main_models.BatchCreateLlmTemplatesRequest,
    ) -> main_models.BatchCreateLlmTemplatesResponse:
        runtime = RuntimeOptions()
        return self.batch_create_llm_templates_with_options(request, runtime)

    async def batch_create_llm_templates_async(
        self,
        request: main_models.BatchCreateLlmTemplatesRequest,
    ) -> main_models.BatchCreateLlmTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.batch_create_llm_templates_with_options_async(request, runtime)

    def builder_image_by_parent_with_options(
        self,
        tmp_req: main_models.BuilderImageByParentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BuilderImageByParentResponse:
        tmp_req.validate()
        request = main_models.BuilderImageByParentShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.property_map):
            request.property_map_shrink = Utils.array_to_string_with_specified_style(tmp_req.property_map, 'PropertyMap', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.data_disk_size):
            body['DataDiskSize'] = request.data_disk_size
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.distro):
            body['Distro'] = request.distro
        if not DaraCore.is_null(request.driver_id_list):
            body['DriverIdList'] = request.driver_id_list
        if not DaraCore.is_null(request.image_create_mode):
            body['ImageCreateMode'] = request.image_create_mode
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.language):
            body['Language'] = request.language
        if not DaraCore.is_null(request.node_instance_type):
            body['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.package_type):
            body['PackageType'] = request.package_type
        if not DaraCore.is_null(request.parent_image_id):
            body['ParentImageId'] = request.parent_image_id
        if not DaraCore.is_null(request.performance_type):
            body['PerformanceType'] = request.performance_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.property_map_shrink):
            body['PropertyMap'] = request.property_map_shrink
        if not DaraCore.is_null(request.resource_list):
            body['ResourceList'] = request.resource_list
        if not DaraCore.is_null(request.run_mode):
            body['RunMode'] = request.run_mode
        if not DaraCore.is_null(request.source_region):
            body['SourceRegion'] = request.source_region
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.v_switch_id_list):
            body['VSwitchIdList'] = request.v_switch_id_list
        if not DaraCore.is_null(request.version_name):
            body['VersionName'] = request.version_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BuilderImageByParent',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BuilderImageByParentResponse(),
            self.call_api(params, req, runtime)
        )

    async def builder_image_by_parent_with_options_async(
        self,
        tmp_req: main_models.BuilderImageByParentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BuilderImageByParentResponse:
        tmp_req.validate()
        request = main_models.BuilderImageByParentShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.property_map):
            request.property_map_shrink = Utils.array_to_string_with_specified_style(tmp_req.property_map, 'PropertyMap', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.data_disk_size):
            body['DataDiskSize'] = request.data_disk_size
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.distro):
            body['Distro'] = request.distro
        if not DaraCore.is_null(request.driver_id_list):
            body['DriverIdList'] = request.driver_id_list
        if not DaraCore.is_null(request.image_create_mode):
            body['ImageCreateMode'] = request.image_create_mode
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.language):
            body['Language'] = request.language
        if not DaraCore.is_null(request.node_instance_type):
            body['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.package_type):
            body['PackageType'] = request.package_type
        if not DaraCore.is_null(request.parent_image_id):
            body['ParentImageId'] = request.parent_image_id
        if not DaraCore.is_null(request.performance_type):
            body['PerformanceType'] = request.performance_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.property_map_shrink):
            body['PropertyMap'] = request.property_map_shrink
        if not DaraCore.is_null(request.resource_list):
            body['ResourceList'] = request.resource_list
        if not DaraCore.is_null(request.run_mode):
            body['RunMode'] = request.run_mode
        if not DaraCore.is_null(request.source_region):
            body['SourceRegion'] = request.source_region
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.v_switch_id_list):
            body['VSwitchIdList'] = request.v_switch_id_list
        if not DaraCore.is_null(request.version_name):
            body['VersionName'] = request.version_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BuilderImageByParent',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BuilderImageByParentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def builder_image_by_parent(
        self,
        request: main_models.BuilderImageByParentRequest,
    ) -> main_models.BuilderImageByParentResponse:
        runtime = RuntimeOptions()
        return self.builder_image_by_parent_with_options(request, runtime)

    async def builder_image_by_parent_async(
        self,
        request: main_models.BuilderImageByParentRequest,
    ) -> main_models.BuilderImageByParentResponse:
        runtime = RuntimeOptions()
        return await self.builder_image_by_parent_with_options_async(request, runtime)

    def clear_agent_instance_memory_with_options(
        self,
        request: main_models.ClearAgentInstanceMemoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ClearAgentInstanceMemoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_instance_id):
            body['AgentInstanceId'] = request.agent_instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ClearAgentInstanceMemory',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ClearAgentInstanceMemoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def clear_agent_instance_memory_with_options_async(
        self,
        request: main_models.ClearAgentInstanceMemoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ClearAgentInstanceMemoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_instance_id):
            body['AgentInstanceId'] = request.agent_instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ClearAgentInstanceMemory',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ClearAgentInstanceMemoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def clear_agent_instance_memory(
        self,
        request: main_models.ClearAgentInstanceMemoryRequest,
    ) -> main_models.ClearAgentInstanceMemoryResponse:
        runtime = RuntimeOptions()
        return self.clear_agent_instance_memory_with_options(request, runtime)

    async def clear_agent_instance_memory_async(
        self,
        request: main_models.ClearAgentInstanceMemoryRequest,
    ) -> main_models.ClearAgentInstanceMemoryResponse:
        runtime = RuntimeOptions()
        return await self.clear_agent_instance_memory_with_options_async(request, runtime)

    def config_resource_group_model_template_with_options(
        self,
        request: main_models.ConfigResourceGroupModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfigResourceGroupModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.resource_group_id):
            body['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConfigResourceGroupModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfigResourceGroupModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def config_resource_group_model_template_with_options_async(
        self,
        request: main_models.ConfigResourceGroupModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfigResourceGroupModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.resource_group_id):
            body['ResourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConfigResourceGroupModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfigResourceGroupModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def config_resource_group_model_template(
        self,
        request: main_models.ConfigResourceGroupModelTemplateRequest,
    ) -> main_models.ConfigResourceGroupModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.config_resource_group_model_template_with_options(request, runtime)

    async def config_resource_group_model_template_async(
        self,
        request: main_models.ConfigResourceGroupModelTemplateRequest,
    ) -> main_models.ConfigResourceGroupModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.config_resource_group_model_template_with_options_async(request, runtime)

    def config_runtime_channel_with_options(
        self,
        request: main_models.ConfigRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfigRuntimeChannelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.config):
            body['Config'] = request.config
        if not DaraCore.is_null(request.config_mode):
            body['ConfigMode'] = request.config_mode
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConfigRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfigRuntimeChannelResponse(),
            self.call_api(params, req, runtime)
        )

    async def config_runtime_channel_with_options_async(
        self,
        request: main_models.ConfigRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfigRuntimeChannelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.config):
            body['Config'] = request.config
        if not DaraCore.is_null(request.config_mode):
            body['ConfigMode'] = request.config_mode
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConfigRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfigRuntimeChannelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def config_runtime_channel(
        self,
        request: main_models.ConfigRuntimeChannelRequest,
    ) -> main_models.ConfigRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return self.config_runtime_channel_with_options(request, runtime)

    async def config_runtime_channel_async(
        self,
        request: main_models.ConfigRuntimeChannelRequest,
    ) -> main_models.ConfigRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return await self.config_runtime_channel_with_options_async(request, runtime)

    def config_runtime_model_template_with_options(
        self,
        request: main_models.ConfigRuntimeModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfigRuntimeModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConfigRuntimeModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfigRuntimeModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def config_runtime_model_template_with_options_async(
        self,
        request: main_models.ConfigRuntimeModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfigRuntimeModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConfigRuntimeModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfigRuntimeModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def config_runtime_model_template(
        self,
        request: main_models.ConfigRuntimeModelTemplateRequest,
    ) -> main_models.ConfigRuntimeModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.config_runtime_model_template_with_options(request, runtime)

    async def config_runtime_model_template_async(
        self,
        request: main_models.ConfigRuntimeModelTemplateRequest,
    ) -> main_models.ConfigRuntimeModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.config_runtime_model_template_with_options_async(request, runtime)

    def create_and_bind_app_with_options(
        self,
        request: main_models.CreateAndBindAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAndBindAppResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_icon_url):
            body['AppIconUrl'] = request.app_icon_url
        if not DaraCore.is_null(request.app_name):
            body['AppName'] = request.app_name
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.origin_app_type):
            body['OriginAppType'] = request.origin_app_type
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.url_suffix):
            body['UrlSuffix'] = request.url_suffix
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAndBindApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAndBindAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_and_bind_app_with_options_async(
        self,
        request: main_models.CreateAndBindAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAndBindAppResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_icon_url):
            body['AppIconUrl'] = request.app_icon_url
        if not DaraCore.is_null(request.app_name):
            body['AppName'] = request.app_name
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.origin_app_type):
            body['OriginAppType'] = request.origin_app_type
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.url_suffix):
            body['UrlSuffix'] = request.url_suffix
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAndBindApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAndBindAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_and_bind_app(
        self,
        request: main_models.CreateAndBindAppRequest,
    ) -> main_models.CreateAndBindAppResponse:
        runtime = RuntimeOptions()
        return self.create_and_bind_app_with_options(request, runtime)

    async def create_and_bind_app_async(
        self,
        request: main_models.CreateAndBindAppRequest,
    ) -> main_models.CreateAndBindAppResponse:
        runtime = RuntimeOptions()
        return await self.create_and_bind_app_with_options_async(request, runtime)

    def create_app_instance_group_with_options(
        self,
        tmp_req: main_models.CreateAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.CreateAppInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        if not DaraCore.is_null(tmp_req.runtime_policy):
            request.runtime_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.runtime_policy, 'RuntimePolicy', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        if not DaraCore.is_null(tmp_req.user_define_policy):
            request.user_define_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_define_policy, 'UserDefinePolicy', 'json')
        if not DaraCore.is_null(tmp_req.user_info):
            request.user_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_info, 'UserInfo', 'json')
        if not DaraCore.is_null(tmp_req.video_policy):
            request.video_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.video_policy, 'VideoPolicy', 'json')
        query = {}
        if not DaraCore.is_null(request.user_define_policy_shrink):
            query['UserDefinePolicy'] = request.user_define_policy_shrink
        body = {}
        if not DaraCore.is_null(request.app_center_image_id):
            body['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_group_name):
            body['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_package_type):
            body['AppPackageType'] = request.app_package_type
        if not DaraCore.is_null(request.app_policy_id):
            body['AppPolicyId'] = request.app_policy_id
        if not DaraCore.is_null(request.auth_mode):
            body['AuthMode'] = request.auth_mode
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_resource_mode):
            body['ChargeResourceMode'] = request.charge_resource_mode
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cluster_id):
            body['ClusterId'] = request.cluster_id
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.node_pool_shrink):
            body['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.pre_open_app_id):
            body['PreOpenAppId'] = request.pre_open_app_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.runtime_policy_shrink):
            body['RuntimePolicy'] = request.runtime_policy_shrink
        if not DaraCore.is_null(request.security_policy_shrink):
            body['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.session_timeout):
            body['SessionTimeout'] = request.session_timeout
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        if not DaraCore.is_null(request.sub_pay_type):
            body['SubPayType'] = request.sub_pay_type
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        if not DaraCore.is_null(request.user_info_shrink):
            body['UserInfo'] = request.user_info_shrink
        if not DaraCore.is_null(request.users):
            body['Users'] = request.users
        if not DaraCore.is_null(request.video_policy_shrink):
            body['VideoPolicy'] = request.video_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_app_instance_group_with_options_async(
        self,
        tmp_req: main_models.CreateAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.CreateAppInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        if not DaraCore.is_null(tmp_req.runtime_policy):
            request.runtime_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.runtime_policy, 'RuntimePolicy', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        if not DaraCore.is_null(tmp_req.user_define_policy):
            request.user_define_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_define_policy, 'UserDefinePolicy', 'json')
        if not DaraCore.is_null(tmp_req.user_info):
            request.user_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_info, 'UserInfo', 'json')
        if not DaraCore.is_null(tmp_req.video_policy):
            request.video_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.video_policy, 'VideoPolicy', 'json')
        query = {}
        if not DaraCore.is_null(request.user_define_policy_shrink):
            query['UserDefinePolicy'] = request.user_define_policy_shrink
        body = {}
        if not DaraCore.is_null(request.app_center_image_id):
            body['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_group_name):
            body['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_package_type):
            body['AppPackageType'] = request.app_package_type
        if not DaraCore.is_null(request.app_policy_id):
            body['AppPolicyId'] = request.app_policy_id
        if not DaraCore.is_null(request.auth_mode):
            body['AuthMode'] = request.auth_mode
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_resource_mode):
            body['ChargeResourceMode'] = request.charge_resource_mode
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cluster_id):
            body['ClusterId'] = request.cluster_id
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.node_pool_shrink):
            body['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.pre_open_app_id):
            body['PreOpenAppId'] = request.pre_open_app_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.runtime_policy_shrink):
            body['RuntimePolicy'] = request.runtime_policy_shrink
        if not DaraCore.is_null(request.security_policy_shrink):
            body['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.session_timeout):
            body['SessionTimeout'] = request.session_timeout
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        if not DaraCore.is_null(request.sub_pay_type):
            body['SubPayType'] = request.sub_pay_type
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        if not DaraCore.is_null(request.user_info_shrink):
            body['UserInfo'] = request.user_info_shrink
        if not DaraCore.is_null(request.users):
            body['Users'] = request.users
        if not DaraCore.is_null(request.video_policy_shrink):
            body['VideoPolicy'] = request.video_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_app_instance_group(
        self,
        request: main_models.CreateAppInstanceGroupRequest,
    ) -> main_models.CreateAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.create_app_instance_group_with_options(request, runtime)

    async def create_app_instance_group_async(
        self,
        request: main_models.CreateAppInstanceGroupRequest,
    ) -> main_models.CreateAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.create_app_instance_group_with_options_async(request, runtime)

    def create_browser_instance_group_with_options(
        self,
        tmp_req: main_models.CreateBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateBrowserInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.CreateBrowserInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.browser_config):
            request.browser_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.browser_config, 'BrowserConfig', 'json')
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        if not DaraCore.is_null(tmp_req.policy):
            request.policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.policy, 'Policy', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'Tag', 'json')
        if not DaraCore.is_null(tmp_req.timers):
            request.timers_shrink = Utils.array_to_string_with_specified_style(tmp_req.timers, 'Timers', 'json')
        if not DaraCore.is_null(tmp_req.user_info):
            request.user_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_info, 'UserInfo', 'json')
        if not DaraCore.is_null(tmp_req.users):
            request.users_shrink = Utils.array_to_string_with_specified_style(tmp_req.users, 'Users', 'json')
        body = {}
        if not DaraCore.is_null(request.app_package_type):
            body['AppPackageType'] = request.app_package_type
        if not DaraCore.is_null(request.auth_notification_enabled):
            body['AuthNotificationEnabled'] = request.auth_notification_enabled
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.browser_config_shrink):
            body['BrowserConfig'] = request.browser_config_shrink
        if not DaraCore.is_null(request.charge_resource_mode):
            body['ChargeResourceMode'] = request.charge_resource_mode
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cloud_browser_name):
            body['CloudBrowserName'] = request.cloud_browser_name
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.instance_type):
            body['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.max_amount):
            body['MaxAmount'] = request.max_amount
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.node_pool_shrink):
            body['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.policy_shrink):
            body['Policy'] = request.policy_shrink
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.security_policy_shrink):
            body['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        if not DaraCore.is_null(request.sub_pay_type):
            body['SubPayType'] = request.sub_pay_type
        if not DaraCore.is_null(request.tag_shrink):
            body['Tag'] = request.tag_shrink
        if not DaraCore.is_null(request.timers_shrink):
            body['Timers'] = request.timers_shrink
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        if not DaraCore.is_null(request.user_info_shrink):
            body['UserInfo'] = request.user_info_shrink
        if not DaraCore.is_null(request.users_shrink):
            body['Users'] = request.users_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateBrowserInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_browser_instance_group_with_options_async(
        self,
        tmp_req: main_models.CreateBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateBrowserInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.CreateBrowserInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.browser_config):
            request.browser_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.browser_config, 'BrowserConfig', 'json')
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        if not DaraCore.is_null(tmp_req.policy):
            request.policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.policy, 'Policy', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'Tag', 'json')
        if not DaraCore.is_null(tmp_req.timers):
            request.timers_shrink = Utils.array_to_string_with_specified_style(tmp_req.timers, 'Timers', 'json')
        if not DaraCore.is_null(tmp_req.user_info):
            request.user_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_info, 'UserInfo', 'json')
        if not DaraCore.is_null(tmp_req.users):
            request.users_shrink = Utils.array_to_string_with_specified_style(tmp_req.users, 'Users', 'json')
        body = {}
        if not DaraCore.is_null(request.app_package_type):
            body['AppPackageType'] = request.app_package_type
        if not DaraCore.is_null(request.auth_notification_enabled):
            body['AuthNotificationEnabled'] = request.auth_notification_enabled
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.browser_config_shrink):
            body['BrowserConfig'] = request.browser_config_shrink
        if not DaraCore.is_null(request.charge_resource_mode):
            body['ChargeResourceMode'] = request.charge_resource_mode
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cloud_browser_name):
            body['CloudBrowserName'] = request.cloud_browser_name
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.instance_type):
            body['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.max_amount):
            body['MaxAmount'] = request.max_amount
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.node_pool_shrink):
            body['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.policy_shrink):
            body['Policy'] = request.policy_shrink
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.security_policy_shrink):
            body['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        if not DaraCore.is_null(request.sub_pay_type):
            body['SubPayType'] = request.sub_pay_type
        if not DaraCore.is_null(request.tag_shrink):
            body['Tag'] = request.tag_shrink
        if not DaraCore.is_null(request.timers_shrink):
            body['Timers'] = request.timers_shrink
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        if not DaraCore.is_null(request.user_info_shrink):
            body['UserInfo'] = request.user_info_shrink
        if not DaraCore.is_null(request.users_shrink):
            body['Users'] = request.users_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateBrowserInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_browser_instance_group(
        self,
        request: main_models.CreateBrowserInstanceGroupRequest,
    ) -> main_models.CreateBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.create_browser_instance_group_with_options(request, runtime)

    async def create_browser_instance_group_async(
        self,
        request: main_models.CreateBrowserInstanceGroupRequest,
    ) -> main_models.CreateBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.create_browser_instance_group_with_options_async(request, runtime)

    def create_export_task_with_options(
        self,
        request: main_models.CreateExportTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateExportTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.export_fields):
            body['ExportFields'] = request.export_fields
        if not DaraCore.is_null(request.query_param_json):
            body['QueryParamJson'] = request.query_param_json
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateExportTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExportTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_export_task_with_options_async(
        self,
        request: main_models.CreateExportTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateExportTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.export_fields):
            body['ExportFields'] = request.export_fields
        if not DaraCore.is_null(request.query_param_json):
            body['QueryParamJson'] = request.query_param_json
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateExportTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExportTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_export_task(
        self,
        request: main_models.CreateExportTaskRequest,
    ) -> main_models.CreateExportTaskResponse:
        runtime = RuntimeOptions()
        return self.create_export_task_with_options(request, runtime)

    async def create_export_task_async(
        self,
        request: main_models.CreateExportTaskRequest,
    ) -> main_models.CreateExportTaskResponse:
        runtime = RuntimeOptions()
        return await self.create_export_task_with_options_async(request, runtime)

    def create_image_by_instance_with_options(
        self,
        request: main_models.CreateImageByInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateImageByInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tag_list):
            query['TagList'] = request.tag_list
        body = {}
        if not DaraCore.is_null(request.auto_clean_userdata):
            body['AutoCleanUserdata'] = request.auto_clean_userdata
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.copy_profile):
            body['CopyProfile'] = request.copy_profile
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.disk_type):
            body['DiskType'] = request.disk_type
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_type):
            body['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.sub_instance_id):
            body['SubInstanceId'] = request.sub_instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateImageByInstance',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateImageByInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_image_by_instance_with_options_async(
        self,
        request: main_models.CreateImageByInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateImageByInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tag_list):
            query['TagList'] = request.tag_list
        body = {}
        if not DaraCore.is_null(request.auto_clean_userdata):
            body['AutoCleanUserdata'] = request.auto_clean_userdata
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.copy_profile):
            body['CopyProfile'] = request.copy_profile
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.disk_type):
            body['DiskType'] = request.disk_type
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.instance_type):
            body['InstanceType'] = request.instance_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.sub_instance_id):
            body['SubInstanceId'] = request.sub_instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateImageByInstance',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateImageByInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_image_by_instance(
        self,
        request: main_models.CreateImageByInstanceRequest,
    ) -> main_models.CreateImageByInstanceResponse:
        runtime = RuntimeOptions()
        return self.create_image_by_instance_with_options(request, runtime)

    async def create_image_by_instance_async(
        self,
        request: main_models.CreateImageByInstanceRequest,
    ) -> main_models.CreateImageByInstanceResponse:
        runtime = RuntimeOptions()
        return await self.create_image_by_instance_with_options_async(request, runtime)

    def create_image_from_app_instance_group_with_options(
        self,
        request: main_models.CreateImageFromAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateImageFromAppInstanceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_center_image_name):
            body['AppCenterImageName'] = request.app_center_image_name
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateImageFromAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateImageFromAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_image_from_app_instance_group_with_options_async(
        self,
        request: main_models.CreateImageFromAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateImageFromAppInstanceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_center_image_name):
            body['AppCenterImageName'] = request.app_center_image_name
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateImageFromAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateImageFromAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_image_from_app_instance_group(
        self,
        request: main_models.CreateImageFromAppInstanceGroupRequest,
    ) -> main_models.CreateImageFromAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.create_image_from_app_instance_group_with_options(request, runtime)

    async def create_image_from_app_instance_group_async(
        self,
        request: main_models.CreateImageFromAppInstanceGroupRequest,
    ) -> main_models.CreateImageFromAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.create_image_from_app_instance_group_with_options_async(request, runtime)

    def create_model_provider_template_with_options(
        self,
        request: main_models.CreateModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateModelProviderTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.enable_wuying_proxy):
            query['EnableWuyingProxy'] = request.enable_wuying_proxy
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_type):
            query['ProviderType'] = request.provider_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateModelProviderTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_model_provider_template_with_options_async(
        self,
        request: main_models.CreateModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateModelProviderTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.enable_wuying_proxy):
            query['EnableWuyingProxy'] = request.enable_wuying_proxy
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_type):
            query['ProviderType'] = request.provider_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateModelProviderTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_model_provider_template(
        self,
        request: main_models.CreateModelProviderTemplateRequest,
    ) -> main_models.CreateModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return self.create_model_provider_template_with_options(request, runtime)

    async def create_model_provider_template_async(
        self,
        request: main_models.CreateModelProviderTemplateRequest,
    ) -> main_models.CreateModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return await self.create_model_provider_template_with_options_async(request, runtime)

    def create_model_template_with_options(
        self,
        request: main_models.CreateModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.ref_scope):
            query['RefScope'] = request.ref_scope
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_model_template_with_options_async(
        self,
        request: main_models.CreateModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.ref_scope):
            query['RefScope'] = request.ref_scope
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_model_template(
        self,
        request: main_models.CreateModelTemplateRequest,
    ) -> main_models.CreateModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.create_model_template_with_options(request, runtime)

    async def create_model_template_async(
        self,
        request: main_models.CreateModelTemplateRequest,
    ) -> main_models.CreateModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.create_model_template_with_options_async(request, runtime)

    def create_wuying_server_with_options(
        self,
        tmp_req: main_models.CreateWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWuyingServerResponse:
        tmp_req.validate()
        request = main_models.CreateWuyingServerShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.model_config):
            request.model_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.model_config, 'ModelConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.amount):
            body['Amount'] = request.amount
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.bandwidth):
            body['Bandwidth'] = request.bandwidth
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        body_flat = {}
        if not DaraCore.is_null(request.data_disk):
            body_flat['DataDisk'] = request.data_disk
        if not DaraCore.is_null(request.erdma_enabled):
            body['ErdmaEnabled'] = request.erdma_enabled
        if not DaraCore.is_null(request.gpu_driver_version):
            body['GpuDriverVersion'] = request.gpu_driver_version
        if not DaraCore.is_null(request.host_name):
            body['HostName'] = request.host_name
        if not DaraCore.is_null(request.idempotence_token):
            body['IdempotenceToken'] = request.idempotence_token
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.max_price):
            body['MaxPrice'] = request.max_price
        if not DaraCore.is_null(request.model_config_shrink):
            body['ModelConfig'] = request.model_config_shrink
        if not DaraCore.is_null(request.network_strategy_type):
            body['NetworkStrategyType'] = request.network_strategy_type
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.password):
            body['Password'] = request.password
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.saving_plan_id):
            body['SavingPlanId'] = request.saving_plan_id
        if not DaraCore.is_null(request.server_instance_type):
            body['ServerInstanceType'] = request.server_instance_type
        if not DaraCore.is_null(request.server_port_range):
            body['ServerPortRange'] = request.server_port_range
        if not DaraCore.is_null(request.sub_pay_type):
            body['SubPayType'] = request.sub_pay_type
        if not DaraCore.is_null(request.system_disk_category):
            body['SystemDiskCategory'] = request.system_disk_category
        if not DaraCore.is_null(request.system_disk_performance_level):
            body['SystemDiskPerformanceLevel'] = request.system_disk_performance_level
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.v_switch_ids):
            body['VSwitchIds'] = request.v_switch_ids
        if not DaraCore.is_null(request.virtual_node_pool_id):
            body['VirtualNodePoolId'] = request.virtual_node_pool_id
        if not DaraCore.is_null(request.wuying_server_name):
            body['WuyingServerName'] = request.wuying_server_name
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_wuying_server_with_options_async(
        self,
        tmp_req: main_models.CreateWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWuyingServerResponse:
        tmp_req.validate()
        request = main_models.CreateWuyingServerShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.model_config):
            request.model_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.model_config, 'ModelConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.amount):
            body['Amount'] = request.amount
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.bandwidth):
            body['Bandwidth'] = request.bandwidth
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        body_flat = {}
        if not DaraCore.is_null(request.data_disk):
            body_flat['DataDisk'] = request.data_disk
        if not DaraCore.is_null(request.erdma_enabled):
            body['ErdmaEnabled'] = request.erdma_enabled
        if not DaraCore.is_null(request.gpu_driver_version):
            body['GpuDriverVersion'] = request.gpu_driver_version
        if not DaraCore.is_null(request.host_name):
            body['HostName'] = request.host_name
        if not DaraCore.is_null(request.idempotence_token):
            body['IdempotenceToken'] = request.idempotence_token
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.max_price):
            body['MaxPrice'] = request.max_price
        if not DaraCore.is_null(request.model_config_shrink):
            body['ModelConfig'] = request.model_config_shrink
        if not DaraCore.is_null(request.network_strategy_type):
            body['NetworkStrategyType'] = request.network_strategy_type
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.password):
            body['Password'] = request.password
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.saving_plan_id):
            body['SavingPlanId'] = request.saving_plan_id
        if not DaraCore.is_null(request.server_instance_type):
            body['ServerInstanceType'] = request.server_instance_type
        if not DaraCore.is_null(request.server_port_range):
            body['ServerPortRange'] = request.server_port_range
        if not DaraCore.is_null(request.sub_pay_type):
            body['SubPayType'] = request.sub_pay_type
        if not DaraCore.is_null(request.system_disk_category):
            body['SystemDiskCategory'] = request.system_disk_category
        if not DaraCore.is_null(request.system_disk_performance_level):
            body['SystemDiskPerformanceLevel'] = request.system_disk_performance_level
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.v_switch_ids):
            body['VSwitchIds'] = request.v_switch_ids
        if not DaraCore.is_null(request.virtual_node_pool_id):
            body['VirtualNodePoolId'] = request.virtual_node_pool_id
        if not DaraCore.is_null(request.wuying_server_name):
            body['WuyingServerName'] = request.wuying_server_name
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_wuying_server(
        self,
        request: main_models.CreateWuyingServerRequest,
    ) -> main_models.CreateWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.create_wuying_server_with_options(request, runtime)

    async def create_wuying_server_async(
        self,
        request: main_models.CreateWuyingServerRequest,
    ) -> main_models.CreateWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.create_wuying_server_with_options_async(request, runtime)

    def delete_adaptor_with_options(
        self,
        request: main_models.DeleteAdaptorRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAdaptorResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.adaptor_id):
            body['AdaptorId'] = request.adaptor_id
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAdaptor',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAdaptorResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_adaptor_with_options_async(
        self,
        request: main_models.DeleteAdaptorRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAdaptorResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.adaptor_id):
            body['AdaptorId'] = request.adaptor_id
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAdaptor',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAdaptorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_adaptor(
        self,
        request: main_models.DeleteAdaptorRequest,
    ) -> main_models.DeleteAdaptorResponse:
        runtime = RuntimeOptions()
        return self.delete_adaptor_with_options(request, runtime)

    async def delete_adaptor_async(
        self,
        request: main_models.DeleteAdaptorRequest,
    ) -> main_models.DeleteAdaptorResponse:
        runtime = RuntimeOptions()
        return await self.delete_adaptor_with_options_async(request, runtime)

    def delete_app_with_options(
        self,
        request: main_models.DeleteAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_app_with_options_async(
        self,
        request: main_models.DeleteAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_app(
        self,
        request: main_models.DeleteAppRequest,
    ) -> main_models.DeleteAppResponse:
        runtime = RuntimeOptions()
        return self.delete_app_with_options(request, runtime)

    async def delete_app_async(
        self,
        request: main_models.DeleteAppRequest,
    ) -> main_models.DeleteAppResponse:
        runtime = RuntimeOptions()
        return await self.delete_app_with_options_async(request, runtime)

    def delete_app_instance_group_with_options(
        self,
        request: main_models.DeleteAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppInstanceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_app_instance_group_with_options_async(
        self,
        request: main_models.DeleteAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppInstanceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_app_instance_group(
        self,
        request: main_models.DeleteAppInstanceGroupRequest,
    ) -> main_models.DeleteAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.delete_app_instance_group_with_options(request, runtime)

    async def delete_app_instance_group_async(
        self,
        request: main_models.DeleteAppInstanceGroupRequest,
    ) -> main_models.DeleteAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.delete_app_instance_group_with_options_async(request, runtime)

    def delete_app_instances_with_options(
        self,
        request: main_models.DeleteAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppInstancesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_ids):
            body['AppInstanceIds'] = request.app_instance_ids
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppInstances',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_app_instances_with_options_async(
        self,
        request: main_models.DeleteAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppInstancesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_ids):
            body['AppInstanceIds'] = request.app_instance_ids
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppInstances',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_app_instances(
        self,
        request: main_models.DeleteAppInstancesRequest,
    ) -> main_models.DeleteAppInstancesResponse:
        runtime = RuntimeOptions()
        return self.delete_app_instances_with_options(request, runtime)

    async def delete_app_instances_async(
        self,
        request: main_models.DeleteAppInstancesRequest,
    ) -> main_models.DeleteAppInstancesResponse:
        runtime = RuntimeOptions()
        return await self.delete_app_instances_with_options_async(request, runtime)

    def delete_image_with_options(
        self,
        request: main_models.DeleteImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_image_with_options_async(
        self,
        request: main_models.DeleteImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_image(
        self,
        request: main_models.DeleteImageRequest,
    ) -> main_models.DeleteImageResponse:
        runtime = RuntimeOptions()
        return self.delete_image_with_options(request, runtime)

    async def delete_image_async(
        self,
        request: main_models.DeleteImageRequest,
    ) -> main_models.DeleteImageResponse:
        runtime = RuntimeOptions()
        return await self.delete_image_with_options_async(request, runtime)

    def delete_llm_template_with_options(
        self,
        request: main_models.DeleteLlmTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLlmTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.llm_template_id):
            query['LlmTemplateId'] = request.llm_template_id
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLlmTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLlmTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_llm_template_with_options_async(
        self,
        request: main_models.DeleteLlmTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLlmTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.llm_template_id):
            query['LlmTemplateId'] = request.llm_template_id
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLlmTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLlmTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_llm_template(
        self,
        request: main_models.DeleteLlmTemplateRequest,
    ) -> main_models.DeleteLlmTemplateResponse:
        runtime = RuntimeOptions()
        return self.delete_llm_template_with_options(request, runtime)

    async def delete_llm_template_async(
        self,
        request: main_models.DeleteLlmTemplateRequest,
    ) -> main_models.DeleteLlmTemplateResponse:
        runtime = RuntimeOptions()
        return await self.delete_llm_template_with_options_async(request, runtime)

    def delete_model_provider_template_with_options(
        self,
        request: main_models.DeleteModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteModelProviderTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteModelProviderTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_model_provider_template_with_options_async(
        self,
        request: main_models.DeleteModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteModelProviderTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteModelProviderTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_model_provider_template(
        self,
        request: main_models.DeleteModelProviderTemplateRequest,
    ) -> main_models.DeleteModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return self.delete_model_provider_template_with_options(request, runtime)

    async def delete_model_provider_template_async(
        self,
        request: main_models.DeleteModelProviderTemplateRequest,
    ) -> main_models.DeleteModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return await self.delete_model_provider_template_with_options_async(request, runtime)

    def delete_model_template_with_options(
        self,
        request: main_models.DeleteModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_model_template_with_options_async(
        self,
        request: main_models.DeleteModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_model_template(
        self,
        request: main_models.DeleteModelTemplateRequest,
    ) -> main_models.DeleteModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.delete_model_template_with_options(request, runtime)

    async def delete_model_template_async(
        self,
        request: main_models.DeleteModelTemplateRequest,
    ) -> main_models.DeleteModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.delete_model_template_with_options_async(request, runtime)

    def delete_wuying_server_with_options(
        self,
        request: main_models.DeleteWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_wuying_server_with_options_async(
        self,
        request: main_models.DeleteWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_wuying_server(
        self,
        request: main_models.DeleteWuyingServerRequest,
    ) -> main_models.DeleteWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.delete_wuying_server_with_options(request, runtime)

    async def delete_wuying_server_async(
        self,
        request: main_models.DeleteWuyingServerRequest,
    ) -> main_models.DeleteWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.delete_wuying_server_with_options_async(request, runtime)

    def deliver_to_user_sls_with_options(
        self,
        request: main_models.DeliverToUserSlsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeliverToUserSlsResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.delivery_scopes):
            body_flat['DeliveryScopes'] = request.delivery_scopes
        if not DaraCore.is_null(request.existed_project_name):
            body['ExistedProjectName'] = request.existed_project_name
        if not DaraCore.is_null(request.log_store_name):
            body['LogStoreName'] = request.log_store_name
        if not DaraCore.is_null(request.project_name):
            body['ProjectName'] = request.project_name
        if not DaraCore.is_null(request.sls_region_id):
            body['SlsRegionId'] = request.sls_region_id
        if not DaraCore.is_null(request.ttl):
            body['Ttl'] = request.ttl
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeliverToUserSls',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeliverToUserSlsResponse(),
            self.call_api(params, req, runtime)
        )

    async def deliver_to_user_sls_with_options_async(
        self,
        request: main_models.DeliverToUserSlsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeliverToUserSlsResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.delivery_scopes):
            body_flat['DeliveryScopes'] = request.delivery_scopes
        if not DaraCore.is_null(request.existed_project_name):
            body['ExistedProjectName'] = request.existed_project_name
        if not DaraCore.is_null(request.log_store_name):
            body['LogStoreName'] = request.log_store_name
        if not DaraCore.is_null(request.project_name):
            body['ProjectName'] = request.project_name
        if not DaraCore.is_null(request.sls_region_id):
            body['SlsRegionId'] = request.sls_region_id
        if not DaraCore.is_null(request.ttl):
            body['Ttl'] = request.ttl
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeliverToUserSls',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeliverToUserSlsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def deliver_to_user_sls(
        self,
        request: main_models.DeliverToUserSlsRequest,
    ) -> main_models.DeliverToUserSlsResponse:
        runtime = RuntimeOptions()
        return self.deliver_to_user_sls_with_options(request, runtime)

    async def deliver_to_user_sls_async(
        self,
        request: main_models.DeliverToUserSlsRequest,
    ) -> main_models.DeliverToUserSlsResponse:
        runtime = RuntimeOptions()
        return await self.deliver_to_user_sls_with_options_async(request, runtime)

    def describe_events_with_options(
        self,
        request: main_models.DescribeEventsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeEventsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            body['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_instance_id):
            body['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_time):
            body['EndTime'] = request.end_time
        if not DaraCore.is_null(request.end_user_ids):
            body['EndUserIds'] = request.end_user_ids
        if not DaraCore.is_null(request.event_id):
            body['EventId'] = request.event_id
        if not DaraCore.is_null(request.event_type):
            body['EventType'] = request.event_type
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.member_eni_ip):
            body['MemberEniIp'] = request.member_eni_ip
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeEvents',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeEventsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_events_with_options_async(
        self,
        request: main_models.DescribeEventsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeEventsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            body['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_instance_id):
            body['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_time):
            body['EndTime'] = request.end_time
        if not DaraCore.is_null(request.end_user_ids):
            body['EndUserIds'] = request.end_user_ids
        if not DaraCore.is_null(request.event_id):
            body['EventId'] = request.event_id
        if not DaraCore.is_null(request.event_type):
            body['EventType'] = request.event_type
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.member_eni_ip):
            body['MemberEniIp'] = request.member_eni_ip
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeEvents',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeEventsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_events(
        self,
        request: main_models.DescribeEventsRequest,
    ) -> main_models.DescribeEventsResponse:
        runtime = RuntimeOptions()
        return self.describe_events_with_options(request, runtime)

    async def describe_events_async(
        self,
        request: main_models.DescribeEventsRequest,
    ) -> main_models.DescribeEventsResponse:
        runtime = RuntimeOptions()
        return await self.describe_events_with_options_async(request, runtime)

    def describe_export_tasks_with_options(
        self,
        request: main_models.DescribeExportTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeExportTasksResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeExportTasks',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeExportTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_export_tasks_with_options_async(
        self,
        request: main_models.DescribeExportTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeExportTasksResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeExportTasks',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeExportTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_export_tasks(
        self,
        request: main_models.DescribeExportTasksRequest,
    ) -> main_models.DescribeExportTasksResponse:
        runtime = RuntimeOptions()
        return self.describe_export_tasks_with_options(request, runtime)

    async def describe_export_tasks_async(
        self,
        request: main_models.DescribeExportTasksRequest,
    ) -> main_models.DescribeExportTasksResponse:
        runtime = RuntimeOptions()
        return await self.describe_export_tasks_with_options_async(request, runtime)

    def describe_share_image_with_options(
        self,
        request: main_models.DescribeShareImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeShareImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeShareImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeShareImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_share_image_with_options_async(
        self,
        request: main_models.DescribeShareImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeShareImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeShareImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeShareImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_share_image(
        self,
        request: main_models.DescribeShareImageRequest,
    ) -> main_models.DescribeShareImageResponse:
        runtime = RuntimeOptions()
        return self.describe_share_image_with_options(request, runtime)

    async def describe_share_image_async(
        self,
        request: main_models.DescribeShareImageRequest,
    ) -> main_models.DescribeShareImageResponse:
        runtime = RuntimeOptions()
        return await self.describe_share_image_with_options_async(request, runtime)

    def describe_sls_delivery_config_with_options(
        self,
        request: main_models.DescribeSlsDeliveryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSlsDeliveryConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.log_store_name):
            query['LogStoreName'] = request.log_store_name
        if not DaraCore.is_null(request.project_name):
            query['ProjectName'] = request.project_name
        if not DaraCore.is_null(request.sls_region_id):
            query['SlsRegionId'] = request.sls_region_id
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.delivery_scopes):
            body_flat['DeliveryScopes'] = request.delivery_scopes
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSlsDeliveryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSlsDeliveryConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_sls_delivery_config_with_options_async(
        self,
        request: main_models.DescribeSlsDeliveryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSlsDeliveryConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.log_store_name):
            query['LogStoreName'] = request.log_store_name
        if not DaraCore.is_null(request.project_name):
            query['ProjectName'] = request.project_name
        if not DaraCore.is_null(request.sls_region_id):
            query['SlsRegionId'] = request.sls_region_id
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.delivery_scopes):
            body_flat['DeliveryScopes'] = request.delivery_scopes
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSlsDeliveryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSlsDeliveryConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_sls_delivery_config(
        self,
        request: main_models.DescribeSlsDeliveryConfigRequest,
    ) -> main_models.DescribeSlsDeliveryConfigResponse:
        runtime = RuntimeOptions()
        return self.describe_sls_delivery_config_with_options(request, runtime)

    async def describe_sls_delivery_config_async(
        self,
        request: main_models.DescribeSlsDeliveryConfigRequest,
    ) -> main_models.DescribeSlsDeliveryConfigResponse:
        runtime = RuntimeOptions()
        return await self.describe_sls_delivery_config_with_options_async(request, runtime)

    def describe_user_profile_path_rules_with_options(
        self,
        request: main_models.DescribeUserProfilePathRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeUserProfilePathRulesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.rule_type):
            body['RuleType'] = request.rule_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeUserProfilePathRules',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeUserProfilePathRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_user_profile_path_rules_with_options_async(
        self,
        request: main_models.DescribeUserProfilePathRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeUserProfilePathRulesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.rule_type):
            body['RuleType'] = request.rule_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeUserProfilePathRules',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeUserProfilePathRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_user_profile_path_rules(
        self,
        request: main_models.DescribeUserProfilePathRulesRequest,
    ) -> main_models.DescribeUserProfilePathRulesResponse:
        runtime = RuntimeOptions()
        return self.describe_user_profile_path_rules_with_options(request, runtime)

    async def describe_user_profile_path_rules_async(
        self,
        request: main_models.DescribeUserProfilePathRulesRequest,
    ) -> main_models.DescribeUserProfilePathRulesResponse:
        runtime = RuntimeOptions()
        return await self.describe_user_profile_path_rules_with_options_async(request, runtime)

    def describe_wuying_server_with_options(
        self,
        request: main_models.DescribeWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_wuying_server_with_options_async(
        self,
        request: main_models.DescribeWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_wuying_server(
        self,
        request: main_models.DescribeWuyingServerRequest,
    ) -> main_models.DescribeWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.describe_wuying_server_with_options(request, runtime)

    async def describe_wuying_server_async(
        self,
        request: main_models.DescribeWuyingServerRequest,
    ) -> main_models.DescribeWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.describe_wuying_server_with_options_async(request, runtime)

    def describe_wuying_server_eip_info_with_options(
        self,
        request: main_models.DescribeWuyingServerEipInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWuyingServerEipInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.isp):
            body['Isp'] = request.isp
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWuyingServerEipInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWuyingServerEipInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_wuying_server_eip_info_with_options_async(
        self,
        request: main_models.DescribeWuyingServerEipInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWuyingServerEipInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.isp):
            body['Isp'] = request.isp
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWuyingServerEipInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWuyingServerEipInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_wuying_server_eip_info(
        self,
        request: main_models.DescribeWuyingServerEipInfoRequest,
    ) -> main_models.DescribeWuyingServerEipInfoResponse:
        runtime = RuntimeOptions()
        return self.describe_wuying_server_eip_info_with_options(request, runtime)

    async def describe_wuying_server_eip_info_async(
        self,
        request: main_models.DescribeWuyingServerEipInfoRequest,
    ) -> main_models.DescribeWuyingServerEipInfoResponse:
        runtime = RuntimeOptions()
        return await self.describe_wuying_server_eip_info_with_options_async(request, runtime)

    def finish_validate_with_options(
        self,
        request: main_models.FinishValidateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FinishValidateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FinishValidate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FinishValidateResponse(),
            self.call_api(params, req, runtime)
        )

    async def finish_validate_with_options_async(
        self,
        request: main_models.FinishValidateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FinishValidateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FinishValidate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FinishValidateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def finish_validate(
        self,
        request: main_models.FinishValidateRequest,
    ) -> main_models.FinishValidateResponse:
        runtime = RuntimeOptions()
        return self.finish_validate_with_options(request, runtime)

    async def finish_validate_async(
        self,
        request: main_models.FinishValidateRequest,
    ) -> main_models.FinishValidateResponse:
        runtime = RuntimeOptions()
        return await self.finish_validate_with_options_async(request, runtime)

    def get_agent_runtime_statistic_with_options(
        self,
        request: main_models.GetAgentRuntimeStatisticRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentRuntimeStatisticResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentRuntimeStatistic',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentRuntimeStatisticResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_runtime_statistic_with_options_async(
        self,
        request: main_models.GetAgentRuntimeStatisticRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentRuntimeStatisticResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentRuntimeStatistic',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentRuntimeStatisticResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_runtime_statistic(
        self,
        request: main_models.GetAgentRuntimeStatisticRequest,
    ) -> main_models.GetAgentRuntimeStatisticResponse:
        runtime = RuntimeOptions()
        return self.get_agent_runtime_statistic_with_options(request, runtime)

    async def get_agent_runtime_statistic_async(
        self,
        request: main_models.GetAgentRuntimeStatisticRequest,
    ) -> main_models.GetAgentRuntimeStatisticResponse:
        runtime = RuntimeOptions()
        return await self.get_agent_runtime_statistic_with_options_async(request, runtime)

    def get_app_instance_group_with_options(
        self,
        request: main_models.GetAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAppInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_app_instance_group_with_options_async(
        self,
        request: main_models.GetAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAppInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_app_instance_group(
        self,
        request: main_models.GetAppInstanceGroupRequest,
    ) -> main_models.GetAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.get_app_instance_group_with_options(request, runtime)

    async def get_app_instance_group_async(
        self,
        request: main_models.GetAppInstanceGroupRequest,
    ) -> main_models.GetAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.get_app_instance_group_with_options_async(request, runtime)

    def get_auth_code_with_options(
        self,
        request: main_models.GetAuthCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAuthCodeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetAuthCode',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuthCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auth_code_with_options_async(
        self,
        request: main_models.GetAuthCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAuthCodeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version_id):
            body['AppVersionId'] = request.app_version_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetAuthCode',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuthCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auth_code(
        self,
        request: main_models.GetAuthCodeRequest,
    ) -> main_models.GetAuthCodeResponse:
        runtime = RuntimeOptions()
        return self.get_auth_code_with_options(request, runtime)

    async def get_auth_code_async(
        self,
        request: main_models.GetAuthCodeRequest,
    ) -> main_models.GetAuthCodeResponse:
        runtime = RuntimeOptions()
        return await self.get_auth_code_with_options_async(request, runtime)

    def get_browser_instance_group_with_options(
        self,
        request: main_models.GetBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBrowserInstanceGroupResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBrowserInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_browser_instance_group_with_options_async(
        self,
        request: main_models.GetBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBrowserInstanceGroupResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBrowserInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_browser_instance_group(
        self,
        request: main_models.GetBrowserInstanceGroupRequest,
    ) -> main_models.GetBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.get_browser_instance_group_with_options(request, runtime)

    async def get_browser_instance_group_async(
        self,
        request: main_models.GetBrowserInstanceGroupRequest,
    ) -> main_models.GetBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.get_browser_instance_group_with_options_async(request, runtime)

    def get_connection_ticket_with_options(
        self,
        request: main_models.GetConnectionTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetConnectionTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_type):
            body['AccessType'] = request.access_type
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id_list):
            body['AppInstanceGroupIdList'] = request.app_instance_group_id_list
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.app_instance_id):
            body['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.app_policy_id):
            body['AppPolicyId'] = request.app_policy_id
        if not DaraCore.is_null(request.app_start_param):
            body['AppStartParam'] = request.app_start_param
        if not DaraCore.is_null(request.app_version):
            body['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_user_id):
            body['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.environment_config):
            body['EnvironmentConfig'] = request.environment_config
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetConnectionTicket',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetConnectionTicketResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_connection_ticket_with_options_async(
        self,
        request: main_models.GetConnectionTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetConnectionTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_type):
            body['AccessType'] = request.access_type
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id_list):
            body['AppInstanceGroupIdList'] = request.app_instance_group_id_list
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.app_instance_id):
            body['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.app_policy_id):
            body['AppPolicyId'] = request.app_policy_id
        if not DaraCore.is_null(request.app_start_param):
            body['AppStartParam'] = request.app_start_param
        if not DaraCore.is_null(request.app_version):
            body['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_user_id):
            body['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.environment_config):
            body['EnvironmentConfig'] = request.environment_config
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetConnectionTicket',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetConnectionTicketResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_connection_ticket(
        self,
        request: main_models.GetConnectionTicketRequest,
    ) -> main_models.GetConnectionTicketResponse:
        runtime = RuntimeOptions()
        return self.get_connection_ticket_with_options(request, runtime)

    async def get_connection_ticket_async(
        self,
        request: main_models.GetConnectionTicketRequest,
    ) -> main_models.GetConnectionTicketResponse:
        runtime = RuntimeOptions()
        return await self.get_connection_ticket_with_options_async(request, runtime)

    def get_debug_app_instance_with_options(
        self,
        request: main_models.GetDebugAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDebugAppInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDebugAppInstance',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDebugAppInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_debug_app_instance_with_options_async(
        self,
        request: main_models.GetDebugAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDebugAppInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDebugAppInstance',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDebugAppInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_debug_app_instance(
        self,
        request: main_models.GetDebugAppInstanceRequest,
    ) -> main_models.GetDebugAppInstanceResponse:
        runtime = RuntimeOptions()
        return self.get_debug_app_instance_with_options(request, runtime)

    async def get_debug_app_instance_async(
        self,
        request: main_models.GetDebugAppInstanceRequest,
    ) -> main_models.GetDebugAppInstanceResponse:
        runtime = RuntimeOptions()
        return await self.get_debug_app_instance_with_options_async(request, runtime)

    def get_effective_image_by_id_with_options(
        self,
        request: main_models.GetEffectiveImageByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetEffectiveImageByIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.content_locale):
            body['ContentLocale'] = request.content_locale
        if not DaraCore.is_null(request.ignore_filter):
            body['IgnoreFilter'] = request.ignore_filter
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_type):
            body['ImageType'] = request.image_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.show_hidden):
            body['ShowHidden'] = request.show_hidden
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetEffectiveImageById',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEffectiveImageByIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_effective_image_by_id_with_options_async(
        self,
        request: main_models.GetEffectiveImageByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetEffectiveImageByIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.content_locale):
            body['ContentLocale'] = request.content_locale
        if not DaraCore.is_null(request.ignore_filter):
            body['IgnoreFilter'] = request.ignore_filter
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_type):
            body['ImageType'] = request.image_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.show_hidden):
            body['ShowHidden'] = request.show_hidden
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetEffectiveImageById',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEffectiveImageByIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_effective_image_by_id(
        self,
        request: main_models.GetEffectiveImageByIdRequest,
    ) -> main_models.GetEffectiveImageByIdResponse:
        runtime = RuntimeOptions()
        return self.get_effective_image_by_id_with_options(request, runtime)

    async def get_effective_image_by_id_async(
        self,
        request: main_models.GetEffectiveImageByIdRequest,
    ) -> main_models.GetEffectiveImageByIdResponse:
        runtime = RuntimeOptions()
        return await self.get_effective_image_by_id_with_options_async(request, runtime)

    def get_file_upload_info_with_options(
        self,
        request: main_models.GetFileUploadInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFileUploadInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFileUploadInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFileUploadInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_file_upload_info_with_options_async(
        self,
        request: main_models.GetFileUploadInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFileUploadInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFileUploadInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFileUploadInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_file_upload_info(
        self,
        request: main_models.GetFileUploadInfoRequest,
    ) -> main_models.GetFileUploadInfoResponse:
        runtime = RuntimeOptions()
        return self.get_file_upload_info_with_options(request, runtime)

    async def get_file_upload_info_async(
        self,
        request: main_models.GetFileUploadInfoRequest,
    ) -> main_models.GetFileUploadInfoResponse:
        runtime = RuntimeOptions()
        return await self.get_file_upload_info_with_options_async(request, runtime)

    def get_image_by_id_with_options(
        self,
        request: main_models.GetImageByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageByIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.ignore_filter):
            body['IgnoreFilter'] = request.ignore_filter
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.show_hidden):
            body['ShowHidden'] = request.show_hidden
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetImageById',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageByIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_image_by_id_with_options_async(
        self,
        request: main_models.GetImageByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageByIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.ignore_filter):
            body['IgnoreFilter'] = request.ignore_filter
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.show_hidden):
            body['ShowHidden'] = request.show_hidden
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetImageById',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageByIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_image_by_id(
        self,
        request: main_models.GetImageByIdRequest,
    ) -> main_models.GetImageByIdResponse:
        runtime = RuntimeOptions()
        return self.get_image_by_id_with_options(request, runtime)

    async def get_image_by_id_async(
        self,
        request: main_models.GetImageByIdRequest,
    ) -> main_models.GetImageByIdResponse:
        runtime = RuntimeOptions()
        return await self.get_image_by_id_with_options_async(request, runtime)

    def get_image_distribute_info_with_options(
        self,
        request: main_models.GetImageDistributeInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageDistributeInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetImageDistributeInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageDistributeInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_image_distribute_info_with_options_async(
        self,
        request: main_models.GetImageDistributeInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageDistributeInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetImageDistributeInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageDistributeInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_image_distribute_info(
        self,
        request: main_models.GetImageDistributeInfoRequest,
    ) -> main_models.GetImageDistributeInfoResponse:
        runtime = RuntimeOptions()
        return self.get_image_distribute_info_with_options(request, runtime)

    async def get_image_distribute_info_async(
        self,
        request: main_models.GetImageDistributeInfoRequest,
    ) -> main_models.GetImageDistributeInfoResponse:
        runtime = RuntimeOptions()
        return await self.get_image_distribute_info_with_options_async(request, runtime)

    def get_model_provider_template_with_options(
        self,
        request: main_models.GetModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetModelProviderTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetModelProviderTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_model_provider_template_with_options_async(
        self,
        request: main_models.GetModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetModelProviderTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetModelProviderTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_model_provider_template(
        self,
        request: main_models.GetModelProviderTemplateRequest,
    ) -> main_models.GetModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return self.get_model_provider_template_with_options(request, runtime)

    async def get_model_provider_template_async(
        self,
        request: main_models.GetModelProviderTemplateRequest,
    ) -> main_models.GetModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return await self.get_model_provider_template_with_options_async(request, runtime)

    def get_mqtt_ticket_with_options(
        self,
        tmp_req: main_models.GetMqttTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMqttTicketResponse:
        tmp_req.validate()
        request = main_models.GetMqttTicketShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.properties):
            request.properties_shrink = Utils.array_to_string_with_specified_style(tmp_req.properties, 'Properties', 'json')
        body = {}
        if not DaraCore.is_null(request.client_os):
            body['ClientOS'] = request.client_os
        if not DaraCore.is_null(request.client_type):
            body['ClientType'] = request.client_type
        if not DaraCore.is_null(request.client_version):
            body['ClientVersion'] = request.client_version
        if not DaraCore.is_null(request.properties_shrink):
            body['Properties'] = request.properties_shrink
        if not DaraCore.is_null(request.uuid):
            body['Uuid'] = request.uuid
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetMqttTicket',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMqttTicketResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mqtt_ticket_with_options_async(
        self,
        tmp_req: main_models.GetMqttTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMqttTicketResponse:
        tmp_req.validate()
        request = main_models.GetMqttTicketShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.properties):
            request.properties_shrink = Utils.array_to_string_with_specified_style(tmp_req.properties, 'Properties', 'json')
        body = {}
        if not DaraCore.is_null(request.client_os):
            body['ClientOS'] = request.client_os
        if not DaraCore.is_null(request.client_type):
            body['ClientType'] = request.client_type
        if not DaraCore.is_null(request.client_version):
            body['ClientVersion'] = request.client_version
        if not DaraCore.is_null(request.properties_shrink):
            body['Properties'] = request.properties_shrink
        if not DaraCore.is_null(request.uuid):
            body['Uuid'] = request.uuid
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetMqttTicket',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMqttTicketResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mqtt_ticket(
        self,
        request: main_models.GetMqttTicketRequest,
    ) -> main_models.GetMqttTicketResponse:
        runtime = RuntimeOptions()
        return self.get_mqtt_ticket_with_options(request, runtime)

    async def get_mqtt_ticket_async(
        self,
        request: main_models.GetMqttTicketRequest,
    ) -> main_models.GetMqttTicketResponse:
        runtime = RuntimeOptions()
        return await self.get_mqtt_ticket_with_options_async(request, runtime)

    def get_ota_task_by_task_id_with_options(
        self,
        request: main_models.GetOtaTaskByTaskIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOtaTaskByTaskIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetOtaTaskByTaskId',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOtaTaskByTaskIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ota_task_by_task_id_with_options_async(
        self,
        request: main_models.GetOtaTaskByTaskIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOtaTaskByTaskIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetOtaTaskByTaskId',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOtaTaskByTaskIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ota_task_by_task_id(
        self,
        request: main_models.GetOtaTaskByTaskIdRequest,
    ) -> main_models.GetOtaTaskByTaskIdResponse:
        runtime = RuntimeOptions()
        return self.get_ota_task_by_task_id_with_options(request, runtime)

    async def get_ota_task_by_task_id_async(
        self,
        request: main_models.GetOtaTaskByTaskIdRequest,
    ) -> main_models.GetOtaTaskByTaskIdResponse:
        runtime = RuntimeOptions()
        return await self.get_ota_task_by_task_id_with_options_async(request, runtime)

    def get_resource_group_agent_model_settings_with_options(
        self,
        request: main_models.GetResourceGroupAgentModelSettingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceGroupAgentModelSettingsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.resource_group_ids):
            query['ResourceGroupIds'] = request.resource_group_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceGroupAgentModelSettings',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceGroupAgentModelSettingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_group_agent_model_settings_with_options_async(
        self,
        request: main_models.GetResourceGroupAgentModelSettingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceGroupAgentModelSettingsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.resource_group_ids):
            query['ResourceGroupIds'] = request.resource_group_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceGroupAgentModelSettings',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceGroupAgentModelSettingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_group_agent_model_settings(
        self,
        request: main_models.GetResourceGroupAgentModelSettingsRequest,
    ) -> main_models.GetResourceGroupAgentModelSettingsResponse:
        runtime = RuntimeOptions()
        return self.get_resource_group_agent_model_settings_with_options(request, runtime)

    async def get_resource_group_agent_model_settings_async(
        self,
        request: main_models.GetResourceGroupAgentModelSettingsRequest,
    ) -> main_models.GetResourceGroupAgentModelSettingsResponse:
        runtime = RuntimeOptions()
        return await self.get_resource_group_agent_model_settings_with_options_async(request, runtime)

    def get_resource_modify_price_with_options(
        self,
        request: main_models.GetResourceModifyPriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceModifyPriceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.amount):
            query['Amount'] = request.amount
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceModifyPrice',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceModifyPriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_modify_price_with_options_async(
        self,
        request: main_models.GetResourceModifyPriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceModifyPriceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.amount):
            query['Amount'] = request.amount
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceModifyPrice',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceModifyPriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_modify_price(
        self,
        request: main_models.GetResourceModifyPriceRequest,
    ) -> main_models.GetResourceModifyPriceResponse:
        runtime = RuntimeOptions()
        return self.get_resource_modify_price_with_options(request, runtime)

    async def get_resource_modify_price_async(
        self,
        request: main_models.GetResourceModifyPriceRequest,
    ) -> main_models.GetResourceModifyPriceResponse:
        runtime = RuntimeOptions()
        return await self.get_resource_modify_price_with_options_async(request, runtime)

    def get_resource_price_with_options(
        self,
        request: main_models.GetResourcePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourcePriceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.amount):
            query['Amount'] = request.amount
        if not DaraCore.is_null(request.app_instance_type):
            query['AppInstanceType'] = request.app_instance_type
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.node_instance_type):
            query['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.period):
            query['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            query['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourcePrice',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourcePriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_price_with_options_async(
        self,
        request: main_models.GetResourcePriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourcePriceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.amount):
            query['Amount'] = request.amount
        if not DaraCore.is_null(request.app_instance_type):
            query['AppInstanceType'] = request.app_instance_type
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.node_instance_type):
            query['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.period):
            query['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            query['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourcePrice',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourcePriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_price(
        self,
        request: main_models.GetResourcePriceRequest,
    ) -> main_models.GetResourcePriceResponse:
        runtime = RuntimeOptions()
        return self.get_resource_price_with_options(request, runtime)

    async def get_resource_price_async(
        self,
        request: main_models.GetResourcePriceRequest,
    ) -> main_models.GetResourcePriceResponse:
        runtime = RuntimeOptions()
        return await self.get_resource_price_with_options_async(request, runtime)

    def get_resource_quota_with_options(
        self,
        request: main_models.GetResourceQuotaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceQuota',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_quota_with_options_async(
        self,
        request: main_models.GetResourceQuotaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceQuota',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_quota(
        self,
        request: main_models.GetResourceQuotaRequest,
    ) -> main_models.GetResourceQuotaResponse:
        runtime = RuntimeOptions()
        return self.get_resource_quota_with_options(request, runtime)

    async def get_resource_quota_async(
        self,
        request: main_models.GetResourceQuotaRequest,
    ) -> main_models.GetResourceQuotaResponse:
        runtime = RuntimeOptions()
        return await self.get_resource_quota_with_options_async(request, runtime)

    def get_resource_renew_price_with_options(
        self,
        request: main_models.GetResourceRenewPriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceRenewPriceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.period):
            query['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            query['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceRenewPrice',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceRenewPriceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_renew_price_with_options_async(
        self,
        request: main_models.GetResourceRenewPriceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceRenewPriceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.period):
            query['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            query['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceRenewPrice',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceRenewPriceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_renew_price(
        self,
        request: main_models.GetResourceRenewPriceRequest,
    ) -> main_models.GetResourceRenewPriceResponse:
        runtime = RuntimeOptions()
        return self.get_resource_renew_price_with_options(request, runtime)

    async def get_resource_renew_price_async(
        self,
        request: main_models.GetResourceRenewPriceRequest,
    ) -> main_models.GetResourceRenewPriceResponse:
        runtime = RuntimeOptions()
        return await self.get_resource_renew_price_with_options_async(request, runtime)

    def get_runtime_channel_with_options(
        self,
        request: main_models.GetRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRuntimeChannelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.include_risk_info):
            query['IncludeRiskInfo'] = request.include_risk_info
        if not DaraCore.is_null(request.runtime_id):
            query['RuntimeId'] = request.runtime_id
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRuntimeChannelResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_runtime_channel_with_options_async(
        self,
        request: main_models.GetRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRuntimeChannelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.include_risk_info):
            query['IncludeRiskInfo'] = request.include_risk_info
        if not DaraCore.is_null(request.runtime_id):
            query['RuntimeId'] = request.runtime_id
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRuntimeChannelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_runtime_channel(
        self,
        request: main_models.GetRuntimeChannelRequest,
    ) -> main_models.GetRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return self.get_runtime_channel_with_options(request, runtime)

    async def get_runtime_channel_async(
        self,
        request: main_models.GetRuntimeChannelRequest,
    ) -> main_models.GetRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return await self.get_runtime_channel_with_options_async(request, runtime)

    def get_runtime_channel_qr_code_detail_with_options(
        self,
        request: main_models.GetRuntimeChannelQrCodeDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRuntimeChannelQrCodeDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            query['Code'] = request.code
        if not DaraCore.is_null(request.runtime_id):
            query['RuntimeId'] = request.runtime_id
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRuntimeChannelQrCodeDetail',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRuntimeChannelQrCodeDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_runtime_channel_qr_code_detail_with_options_async(
        self,
        request: main_models.GetRuntimeChannelQrCodeDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRuntimeChannelQrCodeDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            query['Code'] = request.code
        if not DaraCore.is_null(request.runtime_id):
            query['RuntimeId'] = request.runtime_id
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRuntimeChannelQrCodeDetail',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRuntimeChannelQrCodeDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_runtime_channel_qr_code_detail(
        self,
        request: main_models.GetRuntimeChannelQrCodeDetailRequest,
    ) -> main_models.GetRuntimeChannelQrCodeDetailResponse:
        runtime = RuntimeOptions()
        return self.get_runtime_channel_qr_code_detail_with_options(request, runtime)

    async def get_runtime_channel_qr_code_detail_async(
        self,
        request: main_models.GetRuntimeChannelQrCodeDetailRequest,
    ) -> main_models.GetRuntimeChannelQrCodeDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_runtime_channel_qr_code_detail_with_options_async(request, runtime)

    def get_runtime_model_config_with_options(
        self,
        request: main_models.GetRuntimeModelConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRuntimeModelConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.include_risk_info):
            query['IncludeRiskInfo'] = request.include_risk_info
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.runtime_id):
            query['RuntimeId'] = request.runtime_id
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        if not DaraCore.is_null(request.smart_model):
            query['SmartModel'] = request.smart_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRuntimeModelConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRuntimeModelConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_runtime_model_config_with_options_async(
        self,
        request: main_models.GetRuntimeModelConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRuntimeModelConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.include_risk_info):
            query['IncludeRiskInfo'] = request.include_risk_info
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.runtime_id):
            query['RuntimeId'] = request.runtime_id
        if not DaraCore.is_null(request.runtime_type):
            query['RuntimeType'] = request.runtime_type
        if not DaraCore.is_null(request.smart_model):
            query['SmartModel'] = request.smart_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRuntimeModelConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRuntimeModelConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_runtime_model_config(
        self,
        request: main_models.GetRuntimeModelConfigRequest,
    ) -> main_models.GetRuntimeModelConfigResponse:
        runtime = RuntimeOptions()
        return self.get_runtime_model_config_with_options(request, runtime)

    async def get_runtime_model_config_async(
        self,
        request: main_models.GetRuntimeModelConfigRequest,
    ) -> main_models.GetRuntimeModelConfigResponse:
        runtime = RuntimeOptions()
        return await self.get_runtime_model_config_with_options_async(request, runtime)

    def get_task_with_options(
        self,
        request: main_models.GetTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.entity_id):
            body['EntityId'] = request.entity_id
        if not DaraCore.is_null(request.entity_type):
            body['EntityType'] = request.entity_type
        if not DaraCore.is_null(request.entity_version_id):
            body['EntityVersionId'] = request.entity_version_id
        if not DaraCore.is_null(request.task_category):
            body['TaskCategory'] = request.task_category
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_task_with_options_async(
        self,
        request: main_models.GetTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.entity_id):
            body['EntityId'] = request.entity_id
        if not DaraCore.is_null(request.entity_type):
            body['EntityType'] = request.entity_type
        if not DaraCore.is_null(request.entity_version_id):
            body['EntityVersionId'] = request.entity_version_id
        if not DaraCore.is_null(request.task_category):
            body['TaskCategory'] = request.task_category
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_task(
        self,
        request: main_models.GetTaskRequest,
    ) -> main_models.GetTaskResponse:
        runtime = RuntimeOptions()
        return self.get_task_with_options(request, runtime)

    async def get_task_async(
        self,
        request: main_models.GetTaskRequest,
    ) -> main_models.GetTaskResponse:
        runtime = RuntimeOptions()
        return await self.get_task_with_options_async(request, runtime)

    def get_tenant_memory_config_with_options(
        self,
        request: main_models.GetTenantMemoryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantMemoryConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_instance_id):
            body['AgentInstanceId'] = request.agent_instance_id
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantMemoryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantMemoryConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_tenant_memory_config_with_options_async(
        self,
        request: main_models.GetTenantMemoryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantMemoryConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_instance_id):
            body['AgentInstanceId'] = request.agent_instance_id
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantMemoryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantMemoryConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_tenant_memory_config(
        self,
        request: main_models.GetTenantMemoryConfigRequest,
    ) -> main_models.GetTenantMemoryConfigResponse:
        runtime = RuntimeOptions()
        return self.get_tenant_memory_config_with_options(request, runtime)

    async def get_tenant_memory_config_async(
        self,
        request: main_models.GetTenantMemoryConfigRequest,
    ) -> main_models.GetTenantMemoryConfigResponse:
        runtime = RuntimeOptions()
        return await self.get_tenant_memory_config_with_options_async(request, runtime)

    def get_upload_info_with_options(
        self,
        request: main_models.GetUploadInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.file_type):
            body['FileType'] = request.file_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_upload_info_with_options_async(
        self,
        request: main_models.GetUploadInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.file_type):
            body['FileType'] = request.file_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_upload_info(
        self,
        request: main_models.GetUploadInfoRequest,
    ) -> main_models.GetUploadInfoResponse:
        runtime = RuntimeOptions()
        return self.get_upload_info_with_options(request, runtime)

    async def get_upload_info_async(
        self,
        request: main_models.GetUploadInfoRequest,
    ) -> main_models.GetUploadInfoResponse:
        runtime = RuntimeOptions()
        return await self.get_upload_info_with_options_async(request, runtime)

    def import_image_with_options(
        self,
        request: main_models.ImportImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImportImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.boot_mode):
            body['BootMode'] = request.boot_mode
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.enable_security_check):
            body['EnableSecurityCheck'] = request.enable_security_check
        if not DaraCore.is_null(request.gpu_category):
            body['GpuCategory'] = request.gpu_category
        if not DaraCore.is_null(request.gpu_driver_type):
            body['GpuDriverType'] = request.gpu_driver_type
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.license_type):
            body['LicenseType'] = request.license_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.oss_object_path):
            body['OssObjectPath'] = request.oss_object_path
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.protocol_type):
            body['ProtocolType'] = request.protocol_type
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ImportImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImportImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def import_image_with_options_async(
        self,
        request: main_models.ImportImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImportImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.boot_mode):
            body['BootMode'] = request.boot_mode
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.enable_security_check):
            body['EnableSecurityCheck'] = request.enable_security_check
        if not DaraCore.is_null(request.gpu_category):
            body['GpuCategory'] = request.gpu_category
        if not DaraCore.is_null(request.gpu_driver_type):
            body['GpuDriverType'] = request.gpu_driver_type
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.license_type):
            body['LicenseType'] = request.license_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.oss_object_path):
            body['OssObjectPath'] = request.oss_object_path
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.protocol_type):
            body['ProtocolType'] = request.protocol_type
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ImportImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImportImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def import_image(
        self,
        request: main_models.ImportImageRequest,
    ) -> main_models.ImportImageResponse:
        runtime = RuntimeOptions()
        return self.import_image_with_options(request, runtime)

    async def import_image_async(
        self,
        request: main_models.ImportImageRequest,
    ) -> main_models.ImportImageResponse:
        runtime = RuntimeOptions()
        return await self.import_image_with_options_async(request, runtime)

    def list_agent_instance_memory_with_options(
        self,
        request: main_models.ListAgentInstanceMemoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentInstanceMemoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.end_user_ids):
            query['EndUserIds'] = request.end_user_ids
        if not DaraCore.is_null(request.excluded_end_user_ids):
            query['ExcludedEndUserIds'] = request.excluded_end_user_ids
        if not DaraCore.is_null(request.memory_statuses):
            query['MemoryStatuses'] = request.memory_statuses
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.search_keyword):
            query['SearchKeyword'] = request.search_keyword
        if not DaraCore.is_null(request.search_type):
            query['SearchType'] = request.search_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentInstanceMemory',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentInstanceMemoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_instance_memory_with_options_async(
        self,
        request: main_models.ListAgentInstanceMemoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentInstanceMemoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.end_user_ids):
            query['EndUserIds'] = request.end_user_ids
        if not DaraCore.is_null(request.excluded_end_user_ids):
            query['ExcludedEndUserIds'] = request.excluded_end_user_ids
        if not DaraCore.is_null(request.memory_statuses):
            query['MemoryStatuses'] = request.memory_statuses
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.search_keyword):
            query['SearchKeyword'] = request.search_keyword
        if not DaraCore.is_null(request.search_type):
            query['SearchType'] = request.search_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentInstanceMemory',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentInstanceMemoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_instance_memory(
        self,
        request: main_models.ListAgentInstanceMemoryRequest,
    ) -> main_models.ListAgentInstanceMemoryResponse:
        runtime = RuntimeOptions()
        return self.list_agent_instance_memory_with_options(request, runtime)

    async def list_agent_instance_memory_async(
        self,
        request: main_models.ListAgentInstanceMemoryRequest,
    ) -> main_models.ListAgentInstanceMemoryResponse:
        runtime = RuntimeOptions()
        return await self.list_agent_instance_memory_with_options_async(request, runtime)

    def list_agent_instance_versions_with_options(
        self,
        request: main_models.ListAgentInstanceVersionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentInstanceVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentInstanceVersions',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentInstanceVersionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_instance_versions_with_options_async(
        self,
        request: main_models.ListAgentInstanceVersionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentInstanceVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentInstanceVersions',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentInstanceVersionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_instance_versions(
        self,
        request: main_models.ListAgentInstanceVersionsRequest,
    ) -> main_models.ListAgentInstanceVersionsResponse:
        runtime = RuntimeOptions()
        return self.list_agent_instance_versions_with_options(request, runtime)

    async def list_agent_instance_versions_async(
        self,
        request: main_models.ListAgentInstanceVersionsRequest,
    ) -> main_models.ListAgentInstanceVersionsResponse:
        runtime = RuntimeOptions()
        return await self.list_agent_instance_versions_with_options_async(request, runtime)

    def list_app_with_options(
        self,
        tmp_req: main_models.ListAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppResponse:
        tmp_req.validate()
        request = main_models.ListAppShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.biz_type_list):
            request.biz_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.biz_type_list, 'BizTypeList', 'json')
        if not DaraCore.is_null(tmp_req.product_type_list):
            request.product_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.product_type_list, 'ProductTypeList', 'json')
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_name):
            body['AppName'] = request.app_name
        if not DaraCore.is_null(request.app_type):
            body['AppType'] = request.app_type
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.biz_type_list_shrink):
            body['BizTypeList'] = request.biz_type_list_shrink
        if not DaraCore.is_null(request.origin_app_type):
            body['OriginAppType'] = request.origin_app_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.product_type_list_shrink):
            body['ProductTypeList'] = request.product_type_list_shrink
        if not DaraCore.is_null(request.sub_app_type):
            body['SubAppType'] = request.sub_app_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_app_with_options_async(
        self,
        tmp_req: main_models.ListAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppResponse:
        tmp_req.validate()
        request = main_models.ListAppShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.biz_type_list):
            request.biz_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.biz_type_list, 'BizTypeList', 'json')
        if not DaraCore.is_null(tmp_req.product_type_list):
            request.product_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.product_type_list, 'ProductTypeList', 'json')
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_name):
            body['AppName'] = request.app_name
        if not DaraCore.is_null(request.app_type):
            body['AppType'] = request.app_type
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.biz_type_list_shrink):
            body['BizTypeList'] = request.biz_type_list_shrink
        if not DaraCore.is_null(request.origin_app_type):
            body['OriginAppType'] = request.origin_app_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.product_type_list_shrink):
            body['ProductTypeList'] = request.product_type_list_shrink
        if not DaraCore.is_null(request.sub_app_type):
            body['SubAppType'] = request.sub_app_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_app(
        self,
        request: main_models.ListAppRequest,
    ) -> main_models.ListAppResponse:
        runtime = RuntimeOptions()
        return self.list_app_with_options(request, runtime)

    async def list_app_async(
        self,
        request: main_models.ListAppRequest,
    ) -> main_models.ListAppResponse:
        runtime = RuntimeOptions()
        return await self.list_app_with_options_async(request, runtime)

    def list_app_instance_group_with_options(
        self,
        request: main_models.ListAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_center_image_id):
            query['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.node_instance_type):
            query['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        body = {}
        if not DaraCore.is_null(request.excluded_user_group_ids):
            body['ExcludedUserGroupIds'] = request.excluded_user_group_ids
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_app_instance_group_with_options_async(
        self,
        request: main_models.ListAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_center_image_id):
            query['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.node_instance_type):
            query['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        body = {}
        if not DaraCore.is_null(request.excluded_user_group_ids):
            body['ExcludedUserGroupIds'] = request.excluded_user_group_ids
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_app_instance_group(
        self,
        request: main_models.ListAppInstanceGroupRequest,
    ) -> main_models.ListAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.list_app_instance_group_with_options(request, runtime)

    async def list_app_instance_group_async(
        self,
        request: main_models.ListAppInstanceGroupRequest,
    ) -> main_models.ListAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.list_app_instance_group_with_options_async(request, runtime)

    def list_app_instance_type_with_options(
        self,
        request: main_models.ListAppInstanceTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppInstanceTypeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_center_image_id):
            query['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_type):
            query['AppInstanceType'] = request.app_instance_type
        if not DaraCore.is_null(request.app_instance_type_family):
            query['AppInstanceTypeFamily'] = request.app_instance_type_family
        if not DaraCore.is_null(request.app_instance_type_list):
            query['AppInstanceTypeList'] = request.app_instance_type_list
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cpu):
            query['Cpu'] = request.cpu
        if not DaraCore.is_null(request.gpu_memory):
            query['GpuMemory'] = request.gpu_memory
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.memory):
            query['Memory'] = request.memory
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.query_inventory):
            query['QueryInventory'] = request.query_inventory
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppInstanceType',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppInstanceTypeResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_app_instance_type_with_options_async(
        self,
        request: main_models.ListAppInstanceTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppInstanceTypeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_center_image_id):
            query['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_type):
            query['AppInstanceType'] = request.app_instance_type
        if not DaraCore.is_null(request.app_instance_type_family):
            query['AppInstanceTypeFamily'] = request.app_instance_type_family
        if not DaraCore.is_null(request.app_instance_type_list):
            query['AppInstanceTypeList'] = request.app_instance_type_list
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cpu):
            query['Cpu'] = request.cpu
        if not DaraCore.is_null(request.gpu_memory):
            query['GpuMemory'] = request.gpu_memory
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.memory):
            query['Memory'] = request.memory
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.query_inventory):
            query['QueryInventory'] = request.query_inventory
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppInstanceType',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppInstanceTypeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_app_instance_type(
        self,
        request: main_models.ListAppInstanceTypeRequest,
    ) -> main_models.ListAppInstanceTypeResponse:
        runtime = RuntimeOptions()
        return self.list_app_instance_type_with_options(request, runtime)

    async def list_app_instance_type_async(
        self,
        request: main_models.ListAppInstanceTypeRequest,
    ) -> main_models.ListAppInstanceTypeResponse:
        runtime = RuntimeOptions()
        return await self.list_app_instance_type_with_options_async(request, runtime)

    def list_app_instances_with_options(
        self,
        request: main_models.ListAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_id):
            query['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.include_deleted):
            query['IncludeDeleted'] = request.include_deleted
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.user_id_list):
            query['UserIdList'] = request.user_id_list
        body = {}
        if not DaraCore.is_null(request.app_instance_id_list):
            body['AppInstanceIdList'] = request.app_instance_id_list
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAppInstances',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_app_instances_with_options_async(
        self,
        request: main_models.ListAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_id):
            query['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.include_deleted):
            query['IncludeDeleted'] = request.include_deleted
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.user_id_list):
            query['UserIdList'] = request.user_id_list
        body = {}
        if not DaraCore.is_null(request.app_instance_id_list):
            body['AppInstanceIdList'] = request.app_instance_id_list
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAppInstances',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_app_instances(
        self,
        request: main_models.ListAppInstancesRequest,
    ) -> main_models.ListAppInstancesResponse:
        runtime = RuntimeOptions()
        return self.list_app_instances_with_options(request, runtime)

    async def list_app_instances_async(
        self,
        request: main_models.ListAppInstancesRequest,
    ) -> main_models.ListAppInstancesResponse:
        runtime = RuntimeOptions()
        return await self.list_app_instances_with_options_async(request, runtime)

    def list_apps_by_app_instance_group_id_with_options(
        self,
        request: main_models.ListAppsByAppInstanceGroupIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppsByAppInstanceGroupIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppsByAppInstanceGroupId',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppsByAppInstanceGroupIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_apps_by_app_instance_group_id_with_options_async(
        self,
        request: main_models.ListAppsByAppInstanceGroupIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppsByAppInstanceGroupIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppsByAppInstanceGroupId',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppsByAppInstanceGroupIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_apps_by_app_instance_group_id(
        self,
        request: main_models.ListAppsByAppInstanceGroupIdRequest,
    ) -> main_models.ListAppsByAppInstanceGroupIdResponse:
        runtime = RuntimeOptions()
        return self.list_apps_by_app_instance_group_id_with_options(request, runtime)

    async def list_apps_by_app_instance_group_id_async(
        self,
        request: main_models.ListAppsByAppInstanceGroupIdRequest,
    ) -> main_models.ListAppsByAppInstanceGroupIdResponse:
        runtime = RuntimeOptions()
        return await self.list_apps_by_app_instance_group_id_with_options_async(request, runtime)

    def list_authorized_app_instance_group_by_user_with_options(
        self,
        request: main_models.ListAuthorizedAppInstanceGroupByUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedAppInstanceGroupByUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.end_user_id):
            query['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedAppInstanceGroupByUser',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedAppInstanceGroupByUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_authorized_app_instance_group_by_user_with_options_async(
        self,
        request: main_models.ListAuthorizedAppInstanceGroupByUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedAppInstanceGroupByUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.end_user_id):
            query['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedAppInstanceGroupByUser',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedAppInstanceGroupByUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_authorized_app_instance_group_by_user(
        self,
        request: main_models.ListAuthorizedAppInstanceGroupByUserRequest,
    ) -> main_models.ListAuthorizedAppInstanceGroupByUserResponse:
        runtime = RuntimeOptions()
        return self.list_authorized_app_instance_group_by_user_with_options(request, runtime)

    async def list_authorized_app_instance_group_by_user_async(
        self,
        request: main_models.ListAuthorizedAppInstanceGroupByUserRequest,
    ) -> main_models.ListAuthorizedAppInstanceGroupByUserResponse:
        runtime = RuntimeOptions()
        return await self.list_authorized_app_instance_group_by_user_with_options_async(request, runtime)

    def list_authorized_apps_by_user_with_options(
        self,
        request: main_models.ListAuthorizedAppsByUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedAppsByUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.end_user_id):
            query['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedAppsByUser',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedAppsByUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_authorized_apps_by_user_with_options_async(
        self,
        request: main_models.ListAuthorizedAppsByUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedAppsByUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.end_user_id):
            query['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedAppsByUser',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedAppsByUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_authorized_apps_by_user(
        self,
        request: main_models.ListAuthorizedAppsByUserRequest,
    ) -> main_models.ListAuthorizedAppsByUserResponse:
        runtime = RuntimeOptions()
        return self.list_authorized_apps_by_user_with_options(request, runtime)

    async def list_authorized_apps_by_user_async(
        self,
        request: main_models.ListAuthorizedAppsByUserRequest,
    ) -> main_models.ListAuthorizedAppsByUserResponse:
        runtime = RuntimeOptions()
        return await self.list_authorized_apps_by_user_with_options_async(request, runtime)

    def list_authorized_user_groups_with_options(
        self,
        request: main_models.ListAuthorizedUserGroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedUserGroupsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.group_name):
            body['GroupName'] = request.group_name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedUserGroups',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedUserGroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_authorized_user_groups_with_options_async(
        self,
        request: main_models.ListAuthorizedUserGroupsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedUserGroupsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.group_name):
            body['GroupName'] = request.group_name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedUserGroups',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedUserGroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_authorized_user_groups(
        self,
        request: main_models.ListAuthorizedUserGroupsRequest,
    ) -> main_models.ListAuthorizedUserGroupsResponse:
        runtime = RuntimeOptions()
        return self.list_authorized_user_groups_with_options(request, runtime)

    async def list_authorized_user_groups_async(
        self,
        request: main_models.ListAuthorizedUserGroupsRequest,
    ) -> main_models.ListAuthorizedUserGroupsResponse:
        runtime = RuntimeOptions()
        return await self.list_authorized_user_groups_with_options_async(request, runtime)

    def list_authorized_users_with_options(
        self,
        request: main_models.ListAuthorizedUsersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_user_id):
            query['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.user_id_fuzzy):
            query['UserIdFuzzy'] = request.user_id_fuzzy
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedUsers',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_authorized_users_with_options_async(
        self,
        request: main_models.ListAuthorizedUsersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAuthorizedUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_user_id):
            query['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.user_id_fuzzy):
            query['UserIdFuzzy'] = request.user_id_fuzzy
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAuthorizedUsers',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAuthorizedUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_authorized_users(
        self,
        request: main_models.ListAuthorizedUsersRequest,
    ) -> main_models.ListAuthorizedUsersResponse:
        runtime = RuntimeOptions()
        return self.list_authorized_users_with_options(request, runtime)

    async def list_authorized_users_async(
        self,
        request: main_models.ListAuthorizedUsersRequest,
    ) -> main_models.ListAuthorizedUsersResponse:
        runtime = RuntimeOptions()
        return await self.list_authorized_users_with_options_async(request, runtime)

    def list_bind_info_with_options(
        self,
        request: main_models.ListBindInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBindInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id_list):
            body['AppIdList'] = request.app_id_list
        if not DaraCore.is_null(request.app_instance_group_id_list):
            body['AppInstanceGroupIdList'] = request.app_instance_group_id_list
        if not DaraCore.is_null(request.app_instance_id_list):
            body['AppInstanceIdList'] = request.app_instance_id_list
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.user_id_list):
            body['UserIdList'] = request.user_id_list
        if not DaraCore.is_null(request.wy_id_list):
            body['WyIdList'] = request.wy_id_list
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListBindInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBindInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_bind_info_with_options_async(
        self,
        request: main_models.ListBindInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBindInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id_list):
            body['AppIdList'] = request.app_id_list
        if not DaraCore.is_null(request.app_instance_group_id_list):
            body['AppInstanceGroupIdList'] = request.app_instance_group_id_list
        if not DaraCore.is_null(request.app_instance_id_list):
            body['AppInstanceIdList'] = request.app_instance_id_list
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.user_id_list):
            body['UserIdList'] = request.user_id_list
        if not DaraCore.is_null(request.wy_id_list):
            body['WyIdList'] = request.wy_id_list
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListBindInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBindInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_bind_info(
        self,
        request: main_models.ListBindInfoRequest,
    ) -> main_models.ListBindInfoResponse:
        runtime = RuntimeOptions()
        return self.list_bind_info_with_options(request, runtime)

    async def list_bind_info_async(
        self,
        request: main_models.ListBindInfoRequest,
    ) -> main_models.ListBindInfoResponse:
        runtime = RuntimeOptions()
        return await self.list_bind_info_with_options_async(request, runtime)

    def list_browser_bookmarks_with_options(
        self,
        request: main_models.ListBrowserBookmarksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBrowserBookmarksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.browser_instance_group_set_id):
            query['BrowserInstanceGroupSetId'] = request.browser_instance_group_set_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListBrowserBookmarks',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBrowserBookmarksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_browser_bookmarks_with_options_async(
        self,
        request: main_models.ListBrowserBookmarksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBrowserBookmarksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.browser_instance_group_set_id):
            query['BrowserInstanceGroupSetId'] = request.browser_instance_group_set_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListBrowserBookmarks',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBrowserBookmarksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_browser_bookmarks(
        self,
        request: main_models.ListBrowserBookmarksRequest,
    ) -> main_models.ListBrowserBookmarksResponse:
        runtime = RuntimeOptions()
        return self.list_browser_bookmarks_with_options(request, runtime)

    async def list_browser_bookmarks_async(
        self,
        request: main_models.ListBrowserBookmarksRequest,
    ) -> main_models.ListBrowserBookmarksResponse:
        runtime = RuntimeOptions()
        return await self.list_browser_bookmarks_with_options_async(request, runtime)

    def list_browser_instance_group_with_options(
        self,
        request: main_models.ListBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBrowserInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_set_id):
            query['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.browser_instance_group_name):
            query['BrowserInstanceGroupName'] = request.browser_instance_group_name
        if not DaraCore.is_null(request.cloud_browser_name):
            query['CloudBrowserName'] = request.cloud_browser_name
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.tier):
            query['Tier'] = request.tier
        body = {}
        if not DaraCore.is_null(request.excluded_user_group_ids):
            body['ExcludedUserGroupIds'] = request.excluded_user_group_ids
        body_flat = {}
        if not DaraCore.is_null(request.status):
            body_flat['Status'] = request.status
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBrowserInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_browser_instance_group_with_options_async(
        self,
        request: main_models.ListBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBrowserInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_set_id):
            query['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.browser_instance_group_name):
            query['BrowserInstanceGroupName'] = request.browser_instance_group_name
        if not DaraCore.is_null(request.cloud_browser_name):
            query['CloudBrowserName'] = request.cloud_browser_name
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.tier):
            query['Tier'] = request.tier
        body = {}
        if not DaraCore.is_null(request.excluded_user_group_ids):
            body['ExcludedUserGroupIds'] = request.excluded_user_group_ids
        body_flat = {}
        if not DaraCore.is_null(request.status):
            body_flat['Status'] = request.status
        if not DaraCore.is_null(request.user_group_ids):
            body['UserGroupIds'] = request.user_group_ids
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBrowserInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_browser_instance_group(
        self,
        request: main_models.ListBrowserInstanceGroupRequest,
    ) -> main_models.ListBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.list_browser_instance_group_with_options(request, runtime)

    async def list_browser_instance_group_async(
        self,
        request: main_models.ListBrowserInstanceGroupRequest,
    ) -> main_models.ListBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.list_browser_instance_group_with_options_async(request, runtime)

    def list_browser_restricted_urls_with_options(
        self,
        request: main_models.ListBrowserRestrictedURLsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBrowserRestrictedURLsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.browser_instance_group_set_id):
            query['BrowserInstanceGroupSetId'] = request.browser_instance_group_set_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListBrowserRestrictedURLs',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBrowserRestrictedURLsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_browser_restricted_urls_with_options_async(
        self,
        request: main_models.ListBrowserRestrictedURLsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListBrowserRestrictedURLsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.browser_instance_group_set_id):
            query['BrowserInstanceGroupSetId'] = request.browser_instance_group_set_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListBrowserRestrictedURLs',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBrowserRestrictedURLsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_browser_restricted_urls(
        self,
        request: main_models.ListBrowserRestrictedURLsRequest,
    ) -> main_models.ListBrowserRestrictedURLsResponse:
        runtime = RuntimeOptions()
        return self.list_browser_restricted_urls_with_options(request, runtime)

    async def list_browser_restricted_urls_async(
        self,
        request: main_models.ListBrowserRestrictedURLsRequest,
    ) -> main_models.ListBrowserRestrictedURLsResponse:
        runtime = RuntimeOptions()
        return await self.list_browser_restricted_urls_with_options_async(request, runtime)

    def list_command_invocation_results_with_options(
        self,
        request: main_models.ListCommandInvocationResultsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCommandInvocationResultsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_ids):
            body['AppInstanceGroupIds'] = request.app_instance_group_ids
        if not DaraCore.is_null(request.app_instance_persistent_ids):
            body['AppInstancePersistentIds'] = request.app_instance_persistent_ids
        if not DaraCore.is_null(request.invocation_id):
            body['InvocationId'] = request.invocation_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCommandInvocationResults',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCommandInvocationResultsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_command_invocation_results_with_options_async(
        self,
        request: main_models.ListCommandInvocationResultsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCommandInvocationResultsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_ids):
            body['AppInstanceGroupIds'] = request.app_instance_group_ids
        if not DaraCore.is_null(request.app_instance_persistent_ids):
            body['AppInstancePersistentIds'] = request.app_instance_persistent_ids
        if not DaraCore.is_null(request.invocation_id):
            body['InvocationId'] = request.invocation_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCommandInvocationResults',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCommandInvocationResultsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_command_invocation_results(
        self,
        request: main_models.ListCommandInvocationResultsRequest,
    ) -> main_models.ListCommandInvocationResultsResponse:
        runtime = RuntimeOptions()
        return self.list_command_invocation_results_with_options(request, runtime)

    async def list_command_invocation_results_async(
        self,
        request: main_models.ListCommandInvocationResultsRequest,
    ) -> main_models.ListCommandInvocationResultsResponse:
        runtime = RuntimeOptions()
        return await self.list_command_invocation_results_with_options_async(request, runtime)

    def list_desktop_agent_runtime_with_options(
        self,
        request: main_models.ListDesktopAgentRuntimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDesktopAgentRuntimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_im_online_status):
            query['AgentImOnlineStatus'] = request.agent_im_online_status
        if not DaraCore.is_null(request.agent_instance_statuses):
            query['AgentInstanceStatuses'] = request.agent_instance_statuses
        if not DaraCore.is_null(request.agent_instance_versions):
            query['AgentInstanceVersions'] = request.agent_instance_versions
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_platform_list):
            query['AgentPlatformList'] = request.agent_platform_list
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.agent_provider_list):
            query['AgentProviderList'] = request.agent_provider_list
        if not DaraCore.is_null(request.agent_template_ids):
            query['AgentTemplateIds'] = request.agent_template_ids
        if not DaraCore.is_null(request.auth_users):
            query['AuthUsers'] = request.auth_users
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.channel_configure):
            query['ChannelConfigure'] = request.channel_configure
        if not DaraCore.is_null(request.deployment_source):
            query['DeploymentSource'] = request.deployment_source
        if not DaraCore.is_null(request.desktop_ids):
            query['DesktopIds'] = request.desktop_ids
        if not DaraCore.is_null(request.desktop_names):
            query['DesktopNames'] = request.desktop_names
        if not DaraCore.is_null(request.desktop_statuses):
            query['DesktopStatuses'] = request.desktop_statuses
        if not DaraCore.is_null(request.has_auth_user):
            query['HasAuthUser'] = request.has_auth_user
        if not DaraCore.is_null(request.has_risk):
            query['HasRisk'] = request.has_risk
        if not DaraCore.is_null(request.include_risk_info):
            query['IncludeRiskInfo'] = request.include_risk_info
        if not DaraCore.is_null(request.management_status):
            query['ManagementStatus'] = request.management_status
        if not DaraCore.is_null(request.model_configure):
            query['ModelConfigure'] = request.model_configure
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_ids):
            query['ResourceIds'] = request.resource_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDesktopAgentRuntime',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDesktopAgentRuntimeResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_desktop_agent_runtime_with_options_async(
        self,
        request: main_models.ListDesktopAgentRuntimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDesktopAgentRuntimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_im_online_status):
            query['AgentImOnlineStatus'] = request.agent_im_online_status
        if not DaraCore.is_null(request.agent_instance_statuses):
            query['AgentInstanceStatuses'] = request.agent_instance_statuses
        if not DaraCore.is_null(request.agent_instance_versions):
            query['AgentInstanceVersions'] = request.agent_instance_versions
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_platform_list):
            query['AgentPlatformList'] = request.agent_platform_list
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.agent_provider_list):
            query['AgentProviderList'] = request.agent_provider_list
        if not DaraCore.is_null(request.agent_template_ids):
            query['AgentTemplateIds'] = request.agent_template_ids
        if not DaraCore.is_null(request.auth_users):
            query['AuthUsers'] = request.auth_users
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.channel_configure):
            query['ChannelConfigure'] = request.channel_configure
        if not DaraCore.is_null(request.deployment_source):
            query['DeploymentSource'] = request.deployment_source
        if not DaraCore.is_null(request.desktop_ids):
            query['DesktopIds'] = request.desktop_ids
        if not DaraCore.is_null(request.desktop_names):
            query['DesktopNames'] = request.desktop_names
        if not DaraCore.is_null(request.desktop_statuses):
            query['DesktopStatuses'] = request.desktop_statuses
        if not DaraCore.is_null(request.has_auth_user):
            query['HasAuthUser'] = request.has_auth_user
        if not DaraCore.is_null(request.has_risk):
            query['HasRisk'] = request.has_risk
        if not DaraCore.is_null(request.include_risk_info):
            query['IncludeRiskInfo'] = request.include_risk_info
        if not DaraCore.is_null(request.management_status):
            query['ManagementStatus'] = request.management_status
        if not DaraCore.is_null(request.model_configure):
            query['ModelConfigure'] = request.model_configure
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_group_id):
            query['ResourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_ids):
            query['ResourceIds'] = request.resource_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDesktopAgentRuntime',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDesktopAgentRuntimeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_desktop_agent_runtime(
        self,
        request: main_models.ListDesktopAgentRuntimeRequest,
    ) -> main_models.ListDesktopAgentRuntimeResponse:
        runtime = RuntimeOptions()
        return self.list_desktop_agent_runtime_with_options(request, runtime)

    async def list_desktop_agent_runtime_async(
        self,
        request: main_models.ListDesktopAgentRuntimeRequest,
    ) -> main_models.ListDesktopAgentRuntimeResponse:
        runtime = RuntimeOptions()
        return await self.list_desktop_agent_runtime_with_options_async(request, runtime)

    def list_image_with_options(
        self,
        request: main_models.ListImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.distro):
            query['Distro'] = request.distro
        if not DaraCore.is_null(request.tag_list):
            query['TagList'] = request.tag_list
        body = {}
        if not DaraCore.is_null(request.biz_region_id_list):
            body['BizRegionIdList'] = request.biz_region_id_list
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.biz_type_list):
            body['BizTypeList'] = request.biz_type_list
        if not DaraCore.is_null(request.feature_list):
            body['FeatureList'] = request.feature_list
        if not DaraCore.is_null(request.fota_version):
            body['FotaVersion'] = request.fota_version
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.image_type):
            body['ImageType'] = request.image_type
        if not DaraCore.is_null(request.language_type):
            body['LanguageType'] = request.language_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.package_type):
            body['PackageType'] = request.package_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.platform_name):
            body['PlatformName'] = request.platform_name
        if not DaraCore.is_null(request.platform_name_list):
            body['PlatformNameList'] = request.platform_name_list
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.product_type_list):
            body['ProductTypeList'] = request.product_type_list
        if not DaraCore.is_null(request.protocol_type):
            body['ProtocolType'] = request.protocol_type
        if not DaraCore.is_null(request.resource_instance_type):
            body['ResourceInstanceType'] = request.resource_instance_type
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_image_with_options_async(
        self,
        request: main_models.ListImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.distro):
            query['Distro'] = request.distro
        if not DaraCore.is_null(request.tag_list):
            query['TagList'] = request.tag_list
        body = {}
        if not DaraCore.is_null(request.biz_region_id_list):
            body['BizRegionIdList'] = request.biz_region_id_list
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.biz_type_list):
            body['BizTypeList'] = request.biz_type_list
        if not DaraCore.is_null(request.feature_list):
            body['FeatureList'] = request.feature_list
        if not DaraCore.is_null(request.fota_version):
            body['FotaVersion'] = request.fota_version
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.image_type):
            body['ImageType'] = request.image_type
        if not DaraCore.is_null(request.language_type):
            body['LanguageType'] = request.language_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.package_type):
            body['PackageType'] = request.package_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.platform_name):
            body['PlatformName'] = request.platform_name
        if not DaraCore.is_null(request.platform_name_list):
            body['PlatformNameList'] = request.platform_name_list
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.product_type_list):
            body['ProductTypeList'] = request.product_type_list
        if not DaraCore.is_null(request.protocol_type):
            body['ProtocolType'] = request.protocol_type
        if not DaraCore.is_null(request.resource_instance_type):
            body['ResourceInstanceType'] = request.resource_instance_type
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_image(
        self,
        request: main_models.ListImageRequest,
    ) -> main_models.ListImageResponse:
        runtime = RuntimeOptions()
        return self.list_image_with_options(request, runtime)

    async def list_image_async(
        self,
        request: main_models.ListImageRequest,
    ) -> main_models.ListImageResponse:
        runtime = RuntimeOptions()
        return await self.list_image_with_options_async(request, runtime)

    def list_image_base_info_with_options(
        self,
        request: main_models.ListImageBaseInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageBaseInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.image_type):
            body['ImageType'] = request.image_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.package_type):
            body['PackageType'] = request.package_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.protocol_type):
            body['ProtocolType'] = request.protocol_type
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImageBaseInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageBaseInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_image_base_info_with_options_async(
        self,
        request: main_models.ListImageBaseInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageBaseInfoResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.image_type):
            body['ImageType'] = request.image_type
        if not DaraCore.is_null(request.os_type):
            body['OsType'] = request.os_type
        if not DaraCore.is_null(request.package_type):
            body['PackageType'] = request.package_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.protocol_type):
            body['ProtocolType'] = request.protocol_type
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImageBaseInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageBaseInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_image_base_info(
        self,
        request: main_models.ListImageBaseInfoRequest,
    ) -> main_models.ListImageBaseInfoResponse:
        runtime = RuntimeOptions()
        return self.list_image_base_info_with_options(request, runtime)

    async def list_image_base_info_async(
        self,
        request: main_models.ListImageBaseInfoRequest,
    ) -> main_models.ListImageBaseInfoResponse:
        runtime = RuntimeOptions()
        return await self.list_image_base_info_with_options_async(request, runtime)

    def list_image_tags_with_options(
        self,
        request: main_models.ListImageTagsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageTagsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListImageTags',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageTagsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_image_tags_with_options_async(
        self,
        request: main_models.ListImageTagsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageTagsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListImageTags',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageTagsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_image_tags(
        self,
        request: main_models.ListImageTagsRequest,
    ) -> main_models.ListImageTagsResponse:
        runtime = RuntimeOptions()
        return self.list_image_tags_with_options(request, runtime)

    async def list_image_tags_async(
        self,
        request: main_models.ListImageTagsRequest,
    ) -> main_models.ListImageTagsResponse:
        runtime = RuntimeOptions()
        return await self.list_image_tags_with_options_async(request, runtime)

    def list_llm_templates_with_options(
        self,
        tmp_req: main_models.ListLlmTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLlmTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListLlmTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.llm_template_ids):
            request.llm_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.llm_template_ids, 'LlmTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.llm_code):
            query['LlmCode'] = request.llm_code
        if not DaraCore.is_null(request.llm_template_ids_shrink):
            query['LlmTemplateIds'] = request.llm_template_ids_shrink
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        if not DaraCore.is_null(request.smart_model):
            query['SmartModel'] = request.smart_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLlmTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLlmTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_llm_templates_with_options_async(
        self,
        tmp_req: main_models.ListLlmTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLlmTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListLlmTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.llm_template_ids):
            request.llm_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.llm_template_ids, 'LlmTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.llm_code):
            query['LlmCode'] = request.llm_code
        if not DaraCore.is_null(request.llm_template_ids_shrink):
            query['LlmTemplateIds'] = request.llm_template_ids_shrink
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        if not DaraCore.is_null(request.smart_model):
            query['SmartModel'] = request.smart_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLlmTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLlmTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_llm_templates(
        self,
        request: main_models.ListLlmTemplatesRequest,
    ) -> main_models.ListLlmTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_llm_templates_with_options(request, runtime)

    async def list_llm_templates_async(
        self,
        request: main_models.ListLlmTemplatesRequest,
    ) -> main_models.ListLlmTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_llm_templates_with_options_async(request, runtime)

    def list_model_provider_endpoints_with_options(
        self,
        request: main_models.ListModelProviderEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProviderEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProviderEndpoints',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProviderEndpointsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_model_provider_endpoints_with_options_async(
        self,
        request: main_models.ListModelProviderEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProviderEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProviderEndpoints',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProviderEndpointsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_model_provider_endpoints(
        self,
        request: main_models.ListModelProviderEndpointsRequest,
    ) -> main_models.ListModelProviderEndpointsResponse:
        runtime = RuntimeOptions()
        return self.list_model_provider_endpoints_with_options(request, runtime)

    async def list_model_provider_endpoints_async(
        self,
        request: main_models.ListModelProviderEndpointsRequest,
    ) -> main_models.ListModelProviderEndpointsResponse:
        runtime = RuntimeOptions()
        return await self.list_model_provider_endpoints_with_options_async(request, runtime)

    def list_model_provider_llm_codes_with_options(
        self,
        request: main_models.ListModelProviderLlmCodesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProviderLlmCodesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.capabilities):
            query['Capabilities'] = request.capabilities
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.llm_code):
            query['LlmCode'] = request.llm_code
        if not DaraCore.is_null(request.model_brands):
            query['ModelBrands'] = request.model_brands
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        if not DaraCore.is_null(request.recommended):
            query['Recommended'] = request.recommended
        if not DaraCore.is_null(request.recommended_levels):
            query['RecommendedLevels'] = request.recommended_levels
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProviderLlmCodes',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProviderLlmCodesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_model_provider_llm_codes_with_options_async(
        self,
        request: main_models.ListModelProviderLlmCodesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProviderLlmCodesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.capabilities):
            query['Capabilities'] = request.capabilities
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.llm_code):
            query['LlmCode'] = request.llm_code
        if not DaraCore.is_null(request.model_brands):
            query['ModelBrands'] = request.model_brands
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        if not DaraCore.is_null(request.recommended):
            query['Recommended'] = request.recommended
        if not DaraCore.is_null(request.recommended_levels):
            query['RecommendedLevels'] = request.recommended_levels
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProviderLlmCodes',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProviderLlmCodesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_model_provider_llm_codes(
        self,
        request: main_models.ListModelProviderLlmCodesRequest,
    ) -> main_models.ListModelProviderLlmCodesResponse:
        runtime = RuntimeOptions()
        return self.list_model_provider_llm_codes_with_options(request, runtime)

    async def list_model_provider_llm_codes_async(
        self,
        request: main_models.ListModelProviderLlmCodesRequest,
    ) -> main_models.ListModelProviderLlmCodesResponse:
        runtime = RuntimeOptions()
        return await self.list_model_provider_llm_codes_with_options_async(request, runtime)

    def list_model_provider_templates_with_options(
        self,
        tmp_req: main_models.ListModelProviderTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProviderTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListModelProviderTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.provider_template_ids):
            request.provider_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.provider_template_ids, 'ProviderTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_template_ids_shrink):
            query['ProviderTemplateIds'] = request.provider_template_ids_shrink
        if not DaraCore.is_null(request.provider_types):
            query['ProviderTypes'] = request.provider_types
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProviderTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProviderTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_model_provider_templates_with_options_async(
        self,
        tmp_req: main_models.ListModelProviderTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProviderTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListModelProviderTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.provider_template_ids):
            request.provider_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.provider_template_ids, 'ProviderTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_name):
            query['ProviderName'] = request.provider_name
        if not DaraCore.is_null(request.provider_template_ids_shrink):
            query['ProviderTemplateIds'] = request.provider_template_ids_shrink
        if not DaraCore.is_null(request.provider_types):
            query['ProviderTypes'] = request.provider_types
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProviderTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProviderTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_model_provider_templates(
        self,
        request: main_models.ListModelProviderTemplatesRequest,
    ) -> main_models.ListModelProviderTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_model_provider_templates_with_options(request, runtime)

    async def list_model_provider_templates_async(
        self,
        request: main_models.ListModelProviderTemplatesRequest,
    ) -> main_models.ListModelProviderTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_model_provider_templates_with_options_async(request, runtime)

    def list_model_providers_for_routing_with_options(
        self,
        request: main_models.ListModelProvidersForRoutingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProvidersForRoutingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.routing_scene):
            query['RoutingScene'] = request.routing_scene
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProvidersForRouting',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProvidersForRoutingResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_model_providers_for_routing_with_options_async(
        self,
        request: main_models.ListModelProvidersForRoutingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelProvidersForRoutingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.routing_scene):
            query['RoutingScene'] = request.routing_scene
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelProvidersForRouting',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelProvidersForRoutingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_model_providers_for_routing(
        self,
        request: main_models.ListModelProvidersForRoutingRequest,
    ) -> main_models.ListModelProvidersForRoutingResponse:
        runtime = RuntimeOptions()
        return self.list_model_providers_for_routing_with_options(request, runtime)

    async def list_model_providers_for_routing_async(
        self,
        request: main_models.ListModelProvidersForRoutingRequest,
    ) -> main_models.ListModelProvidersForRoutingResponse:
        runtime = RuntimeOptions()
        return await self.list_model_providers_for_routing_with_options_async(request, runtime)

    def list_model_template_resource_group_with_options(
        self,
        request: main_models.ListModelTemplateResourceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelTemplateResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_group_ids):
            query['ResourceGroupIds'] = request.resource_group_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelTemplateResourceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelTemplateResourceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_model_template_resource_group_with_options_async(
        self,
        request: main_models.ListModelTemplateResourceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelTemplateResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_group_ids):
            query['ResourceGroupIds'] = request.resource_group_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelTemplateResourceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelTemplateResourceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_model_template_resource_group(
        self,
        request: main_models.ListModelTemplateResourceGroupRequest,
    ) -> main_models.ListModelTemplateResourceGroupResponse:
        runtime = RuntimeOptions()
        return self.list_model_template_resource_group_with_options(request, runtime)

    async def list_model_template_resource_group_async(
        self,
        request: main_models.ListModelTemplateResourceGroupRequest,
    ) -> main_models.ListModelTemplateResourceGroupResponse:
        runtime = RuntimeOptions()
        return await self.list_model_template_resource_group_with_options_async(request, runtime)

    def list_model_templates_with_options(
        self,
        tmp_req: main_models.ListModelTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListModelTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.model_template_id_list):
            request.model_template_id_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.model_template_id_list, 'ModelTemplateIdList', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_platform_list):
            query['AgentPlatformList'] = request.agent_platform_list
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.agent_provider_list):
            query['AgentProviderList'] = request.agent_provider_list
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.has_model):
            query['HasModel'] = request.has_model
        if not DaraCore.is_null(request.include_system_default_group):
            query['IncludeSystemDefaultGroup'] = request.include_system_default_group
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.model_template_id_list_shrink):
            query['ModelTemplateIdList'] = request.model_template_id_list_shrink
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.ref_scope):
            query['RefScope'] = request.ref_scope
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_model_templates_with_options_async(
        self,
        tmp_req: main_models.ListModelTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListModelTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.model_template_id_list):
            request.model_template_id_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.model_template_id_list, 'ModelTemplateIdList', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_platform):
            query['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_platform_list):
            query['AgentPlatformList'] = request.agent_platform_list
        if not DaraCore.is_null(request.agent_provider):
            query['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.agent_provider_list):
            query['AgentProviderList'] = request.agent_provider_list
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.has_model):
            query['HasModel'] = request.has_model
        if not DaraCore.is_null(request.include_system_default_group):
            query['IncludeSystemDefaultGroup'] = request.include_system_default_group
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.model_template_id_list_shrink):
            query['ModelTemplateIdList'] = request.model_template_id_list_shrink
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.ref_scope):
            query['RefScope'] = request.ref_scope
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModelTemplates',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_model_templates(
        self,
        request: main_models.ListModelTemplatesRequest,
    ) -> main_models.ListModelTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_model_templates_with_options(request, runtime)

    async def list_model_templates_async(
        self,
        request: main_models.ListModelTemplatesRequest,
    ) -> main_models.ListModelTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_model_templates_with_options_async(request, runtime)

    def list_node_instance_type_with_options(
        self,
        request: main_models.ListNodeInstanceTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNodeInstanceTypeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cpu):
            query['Cpu'] = request.cpu
        if not DaraCore.is_null(request.gpu):
            query['Gpu'] = request.gpu
        if not DaraCore.is_null(request.gpu_memory):
            query['GpuMemory'] = request.gpu_memory
        if not DaraCore.is_null(request.gpu_spec):
            query['GpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.instance_type_for_modify):
            query['InstanceTypeForModify'] = request.instance_type_for_modify
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.memory):
            query['Memory'] = request.memory
        if not DaraCore.is_null(request.model_id):
            query['ModelId'] = request.model_id
        if not DaraCore.is_null(request.node_instance_type):
            query['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.node_instance_type_family):
            query['NodeInstanceTypeFamily'] = request.node_instance_type_family
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.order_type):
            query['OrderType'] = request.order_type
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.sort_type):
            query['SortType'] = request.sort_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListNodeInstanceType',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNodeInstanceTypeResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_node_instance_type_with_options_async(
        self,
        request: main_models.ListNodeInstanceTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNodeInstanceTypeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.charge_type):
            query['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.cpu):
            query['Cpu'] = request.cpu
        if not DaraCore.is_null(request.gpu):
            query['Gpu'] = request.gpu
        if not DaraCore.is_null(request.gpu_memory):
            query['GpuMemory'] = request.gpu_memory
        if not DaraCore.is_null(request.gpu_spec):
            query['GpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.instance_type_for_modify):
            query['InstanceTypeForModify'] = request.instance_type_for_modify
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.memory):
            query['Memory'] = request.memory
        if not DaraCore.is_null(request.model_id):
            query['ModelId'] = request.model_id
        if not DaraCore.is_null(request.node_instance_type):
            query['NodeInstanceType'] = request.node_instance_type
        if not DaraCore.is_null(request.node_instance_type_family):
            query['NodeInstanceTypeFamily'] = request.node_instance_type_family
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.order_type):
            query['OrderType'] = request.order_type
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.sort_type):
            query['SortType'] = request.sort_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListNodeInstanceType',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNodeInstanceTypeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_node_instance_type(
        self,
        request: main_models.ListNodeInstanceTypeRequest,
    ) -> main_models.ListNodeInstanceTypeResponse:
        runtime = RuntimeOptions()
        return self.list_node_instance_type_with_options(request, runtime)

    async def list_node_instance_type_async(
        self,
        request: main_models.ListNodeInstanceTypeRequest,
    ) -> main_models.ListNodeInstanceTypeResponse:
        runtime = RuntimeOptions()
        return await self.list_node_instance_type_with_options_async(request, runtime)

    def list_nodes_with_options(
        self,
        request: main_models.ListNodesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNodesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListNodes',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNodesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_nodes_with_options_async(
        self,
        request: main_models.ListNodesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNodesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListNodes',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNodesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_nodes(
        self,
        request: main_models.ListNodesRequest,
    ) -> main_models.ListNodesResponse:
        runtime = RuntimeOptions()
        return self.list_nodes_with_options(request, runtime)

    async def list_nodes_async(
        self,
        request: main_models.ListNodesRequest,
    ) -> main_models.ListNodesResponse:
        runtime = RuntimeOptions()
        return await self.list_nodes_with_options_async(request, runtime)

    def list_ota_task_with_options(
        self,
        request: main_models.ListOtaTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListOtaTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.ota_type):
            body['OtaType'] = request.ota_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListOtaTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOtaTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ota_task_with_options_async(
        self,
        request: main_models.ListOtaTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListOtaTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.ota_type):
            body['OtaType'] = request.ota_type
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListOtaTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOtaTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ota_task(
        self,
        request: main_models.ListOtaTaskRequest,
    ) -> main_models.ListOtaTaskResponse:
        runtime = RuntimeOptions()
        return self.list_ota_task_with_options(request, runtime)

    async def list_ota_task_async(
        self,
        request: main_models.ListOtaTaskRequest,
    ) -> main_models.ListOtaTaskResponse:
        runtime = RuntimeOptions()
        return await self.list_ota_task_with_options_async(request, runtime)

    def list_persistent_app_instances_with_options(
        self,
        request: main_models.ListPersistentAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPersistentAppInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_persistent_ids):
            query['AppInstancePersistentIds'] = request.app_instance_persistent_ids
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPersistentAppInstances',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPersistentAppInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_persistent_app_instances_with_options_async(
        self,
        request: main_models.ListPersistentAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPersistentAppInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_persistent_ids):
            query['AppInstancePersistentIds'] = request.app_instance_persistent_ids
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPersistentAppInstances',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPersistentAppInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_persistent_app_instances(
        self,
        request: main_models.ListPersistentAppInstancesRequest,
    ) -> main_models.ListPersistentAppInstancesResponse:
        runtime = RuntimeOptions()
        return self.list_persistent_app_instances_with_options(request, runtime)

    async def list_persistent_app_instances_async(
        self,
        request: main_models.ListPersistentAppInstancesRequest,
    ) -> main_models.ListPersistentAppInstancesResponse:
        runtime = RuntimeOptions()
        return await self.list_persistent_app_instances_with_options_async(request, runtime)

    def list_published_app_instance_group_with_options(
        self,
        request: main_models.ListPublishedAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPublishedAppInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.exclude_user_id):
            query['ExcludeUserId'] = request.exclude_user_id
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPublishedAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPublishedAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_published_app_instance_group_with_options_async(
        self,
        request: main_models.ListPublishedAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPublishedAppInstanceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.exclude_user_id):
            query['ExcludeUserId'] = request.exclude_user_id
        if not DaraCore.is_null(request.office_site_id):
            query['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPublishedAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPublishedAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_published_app_instance_group(
        self,
        request: main_models.ListPublishedAppInstanceGroupRequest,
    ) -> main_models.ListPublishedAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.list_published_app_instance_group_with_options(request, runtime)

    async def list_published_app_instance_group_async(
        self,
        request: main_models.ListPublishedAppInstanceGroupRequest,
    ) -> main_models.ListPublishedAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.list_published_app_instance_group_with_options_async(request, runtime)

    def list_published_apps_with_options(
        self,
        request: main_models.ListPublishedAppsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPublishedAppsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.exclude_user_id):
            query['ExcludeUserId'] = request.exclude_user_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPublishedApps',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPublishedAppsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_published_apps_with_options_async(
        self,
        request: main_models.ListPublishedAppsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListPublishedAppsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.exclude_user_id):
            query['ExcludeUserId'] = request.exclude_user_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPublishedApps',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPublishedAppsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_published_apps(
        self,
        request: main_models.ListPublishedAppsRequest,
    ) -> main_models.ListPublishedAppsResponse:
        runtime = RuntimeOptions()
        return self.list_published_apps_with_options(request, runtime)

    async def list_published_apps_async(
        self,
        request: main_models.ListPublishedAppsRequest,
    ) -> main_models.ListPublishedAppsResponse:
        runtime = RuntimeOptions()
        return await self.list_published_apps_with_options_async(request, runtime)

    def list_region_id_with_options(
        self,
        request: main_models.ListRegionIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListRegionIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListRegionId',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRegionIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_region_id_with_options_async(
        self,
        request: main_models.ListRegionIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListRegionIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListRegionId',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRegionIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_region_id(
        self,
        request: main_models.ListRegionIdRequest,
    ) -> main_models.ListRegionIdResponse:
        runtime = RuntimeOptions()
        return self.list_region_id_with_options(request, runtime)

    async def list_region_id_async(
        self,
        request: main_models.ListRegionIdRequest,
    ) -> main_models.ListRegionIdResponse:
        runtime = RuntimeOptions()
        return await self.list_region_id_with_options_async(request, runtime)

    def list_regions_with_options(
        self,
        request: main_models.ListRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_source):
            query['BizSource'] = request.biz_source
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRegions',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_regions_with_options_async(
        self,
        request: main_models.ListRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_source):
            query['BizSource'] = request.biz_source
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRegions',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_regions(
        self,
        request: main_models.ListRegionsRequest,
    ) -> main_models.ListRegionsResponse:
        runtime = RuntimeOptions()
        return self.list_regions_with_options(request, runtime)

    async def list_regions_async(
        self,
        request: main_models.ListRegionsRequest,
    ) -> main_models.ListRegionsResponse:
        runtime = RuntimeOptions()
        return await self.list_regions_with_options_async(request, runtime)

    def list_related_resource_with_options(
        self,
        request: main_models.ListRelatedResourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListRelatedResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListRelatedResource',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRelatedResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_related_resource_with_options_async(
        self,
        request: main_models.ListRelatedResourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListRelatedResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListRelatedResource',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRelatedResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_related_resource(
        self,
        request: main_models.ListRelatedResourceRequest,
    ) -> main_models.ListRelatedResourceResponse:
        runtime = RuntimeOptions()
        return self.list_related_resource_with_options(request, runtime)

    async def list_related_resource_async(
        self,
        request: main_models.ListRelatedResourceRequest,
    ) -> main_models.ListRelatedResourceResponse:
        runtime = RuntimeOptions()
        return await self.list_related_resource_with_options_async(request, runtime)

    def list_tag_cloud_resources_with_options(
        self,
        request: main_models.ListTagCloudResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagCloudResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_ids):
            body['ResourceIds'] = request.resource_ids
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListTagCloudResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagCloudResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tag_cloud_resources_with_options_async(
        self,
        request: main_models.ListTagCloudResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagCloudResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_ids):
            body['ResourceIds'] = request.resource_ids
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListTagCloudResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagCloudResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tag_cloud_resources(
        self,
        request: main_models.ListTagCloudResourcesRequest,
    ) -> main_models.ListTagCloudResourcesResponse:
        runtime = RuntimeOptions()
        return self.list_tag_cloud_resources_with_options(request, runtime)

    async def list_tag_cloud_resources_async(
        self,
        request: main_models.ListTagCloudResourcesRequest,
    ) -> main_models.ListTagCloudResourcesResponse:
        runtime = RuntimeOptions()
        return await self.list_tag_cloud_resources_with_options_async(request, runtime)

    def list_tag_resources_with_options(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        body_flat = {}
        if not DaraCore.is_null(request.tag):
            body_flat['Tag'] = request.tag
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tag_resources_with_options_async(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        body_flat = {}
        if not DaraCore.is_null(request.tag):
            body_flat['Tag'] = request.tag
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tag_resources(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        return self.list_tag_resources_with_options(request, runtime)

    async def list_tag_resources_async(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.list_tag_resources_with_options_async(request, runtime)

    def list_task_step_with_options(
        self,
        request: main_models.ListTaskStepRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTaskStepResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTaskStep',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTaskStepResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_task_step_with_options_async(
        self,
        request: main_models.ListTaskStepRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTaskStepResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTaskStep',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTaskStepResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_task_step(
        self,
        request: main_models.ListTaskStepRequest,
    ) -> main_models.ListTaskStepResponse:
        runtime = RuntimeOptions()
        return self.list_task_step_with_options(request, runtime)

    async def list_task_step_async(
        self,
        request: main_models.ListTaskStepRequest,
    ) -> main_models.ListTaskStepResponse:
        runtime = RuntimeOptions()
        return await self.list_task_step_with_options_async(request, runtime)

    def list_tenant_config_with_options(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.ListTenantConfigResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListTenantConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTenantConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tenant_config_with_options_async(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.ListTenantConfigResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListTenantConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTenantConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tenant_config(self) -> main_models.ListTenantConfigResponse:
        runtime = RuntimeOptions()
        return self.list_tenant_config_with_options(runtime)

    async def list_tenant_config_async(self) -> main_models.ListTenantConfigResponse:
        runtime = RuntimeOptions()
        return await self.list_tenant_config_with_options_async(runtime)

    def list_wuying_server_with_options(
        self,
        request: main_models.ListWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWuyingServerResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.add_virtual_node_pool_status_list):
            body_flat['AddVirtualNodePoolStatusList'] = request.add_virtual_node_pool_status_list
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.create_time_end):
            body['CreateTimeEnd'] = request.create_time_end
        if not DaraCore.is_null(request.create_time_start):
            body['CreateTimeStart'] = request.create_time_start
        if not DaraCore.is_null(request.expired_time_end):
            body['ExpiredTimeEnd'] = request.expired_time_end
        if not DaraCore.is_null(request.expired_time_start):
            body['ExpiredTimeStart'] = request.expired_time_start
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.model_name):
            body['ModelName'] = request.model_name
        if not DaraCore.is_null(request.network_interface_ip):
            body['NetworkInterfaceIp'] = request.network_interface_ip
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.server_instance_type):
            body['ServerInstanceType'] = request.server_instance_type
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.users):
            body_flat['Users'] = request.users
        if not DaraCore.is_null(request.virtual_node_pool_id):
            body['VirtualNodePoolId'] = request.virtual_node_pool_id
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        if not DaraCore.is_null(request.wuying_server_name_or_id):
            body['WuyingServerNameOrId'] = request.wuying_server_name_or_id
        if not DaraCore.is_null(request.zone_id):
            body['ZoneId'] = request.zone_id
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_wuying_server_with_options_async(
        self,
        request: main_models.ListWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWuyingServerResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.add_virtual_node_pool_status_list):
            body_flat['AddVirtualNodePoolStatusList'] = request.add_virtual_node_pool_status_list
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.create_time_end):
            body['CreateTimeEnd'] = request.create_time_end
        if not DaraCore.is_null(request.create_time_start):
            body['CreateTimeStart'] = request.create_time_start
        if not DaraCore.is_null(request.expired_time_end):
            body['ExpiredTimeEnd'] = request.expired_time_end
        if not DaraCore.is_null(request.expired_time_start):
            body['ExpiredTimeStart'] = request.expired_time_start
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.model_name):
            body['ModelName'] = request.model_name
        if not DaraCore.is_null(request.network_interface_ip):
            body['NetworkInterfaceIp'] = request.network_interface_ip
        if not DaraCore.is_null(request.office_site_id):
            body['OfficeSiteId'] = request.office_site_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.server_instance_type):
            body['ServerInstanceType'] = request.server_instance_type
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.users):
            body_flat['Users'] = request.users
        if not DaraCore.is_null(request.virtual_node_pool_id):
            body['VirtualNodePoolId'] = request.virtual_node_pool_id
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        if not DaraCore.is_null(request.wuying_server_name_or_id):
            body['WuyingServerNameOrId'] = request.wuying_server_name_or_id
        if not DaraCore.is_null(request.zone_id):
            body['ZoneId'] = request.zone_id
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_wuying_server(
        self,
        request: main_models.ListWuyingServerRequest,
    ) -> main_models.ListWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.list_wuying_server_with_options(request, runtime)

    async def list_wuying_server_async(
        self,
        request: main_models.ListWuyingServerRequest,
    ) -> main_models.ListWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.list_wuying_server_with_options_async(request, runtime)

    def list_wuying_server_workload_template_with_options(
        self,
        request: main_models.ListWuyingServerWorkloadTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWuyingServerWorkloadTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.virtual_node_pool_id):
            query['VirtualNodePoolId'] = request.virtual_node_pool_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWuyingServerWorkloadTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWuyingServerWorkloadTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_wuying_server_workload_template_with_options_async(
        self,
        request: main_models.ListWuyingServerWorkloadTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWuyingServerWorkloadTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.virtual_node_pool_id):
            query['VirtualNodePoolId'] = request.virtual_node_pool_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWuyingServerWorkloadTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWuyingServerWorkloadTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_wuying_server_workload_template(
        self,
        request: main_models.ListWuyingServerWorkloadTemplateRequest,
    ) -> main_models.ListWuyingServerWorkloadTemplateResponse:
        runtime = RuntimeOptions()
        return self.list_wuying_server_workload_template_with_options(request, runtime)

    async def list_wuying_server_workload_template_async(
        self,
        request: main_models.ListWuyingServerWorkloadTemplateRequest,
    ) -> main_models.ListWuyingServerWorkloadTemplateResponse:
        runtime = RuntimeOptions()
        return await self.list_wuying_server_workload_template_with_options_async(request, runtime)

    def list_zones_with_options(
        self,
        request: main_models.ListZonesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListZonesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListZones',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListZonesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_zones_with_options_async(
        self,
        request: main_models.ListZonesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListZonesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListZones',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListZonesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_zones(
        self,
        request: main_models.ListZonesRequest,
    ) -> main_models.ListZonesResponse:
        runtime = RuntimeOptions()
        return self.list_zones_with_options(request, runtime)

    async def list_zones_async(
        self,
        request: main_models.ListZonesRequest,
    ) -> main_models.ListZonesResponse:
        runtime = RuntimeOptions()
        return await self.list_zones_with_options_async(request, runtime)

    def log_off_all_sessions_in_app_instance_group_with_options(
        self,
        request: main_models.LogOffAllSessionsInAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LogOffAllSessionsInAppInstanceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LogOffAllSessionsInAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LogOffAllSessionsInAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def log_off_all_sessions_in_app_instance_group_with_options_async(
        self,
        request: main_models.LogOffAllSessionsInAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LogOffAllSessionsInAppInstanceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LogOffAllSessionsInAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LogOffAllSessionsInAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def log_off_all_sessions_in_app_instance_group(
        self,
        request: main_models.LogOffAllSessionsInAppInstanceGroupRequest,
    ) -> main_models.LogOffAllSessionsInAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.log_off_all_sessions_in_app_instance_group_with_options(request, runtime)

    async def log_off_all_sessions_in_app_instance_group_async(
        self,
        request: main_models.LogOffAllSessionsInAppInstanceGroupRequest,
    ) -> main_models.LogOffAllSessionsInAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.log_off_all_sessions_in_app_instance_group_with_options_async(request, runtime)

    def modify_agent_instance_memory_config_with_options(
        self,
        request: main_models.ModifyAgentInstanceMemoryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAgentInstanceMemoryConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_instance_ids):
            body['AgentInstanceIds'] = request.agent_instance_ids
        if not DaraCore.is_null(request.enabled):
            body['Enabled'] = request.enabled
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAgentInstanceMemoryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAgentInstanceMemoryConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_agent_instance_memory_config_with_options_async(
        self,
        request: main_models.ModifyAgentInstanceMemoryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAgentInstanceMemoryConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_instance_ids):
            body['AgentInstanceIds'] = request.agent_instance_ids
        if not DaraCore.is_null(request.enabled):
            body['Enabled'] = request.enabled
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAgentInstanceMemoryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAgentInstanceMemoryConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_agent_instance_memory_config(
        self,
        request: main_models.ModifyAgentInstanceMemoryConfigRequest,
    ) -> main_models.ModifyAgentInstanceMemoryConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_agent_instance_memory_config_with_options(request, runtime)

    async def modify_agent_instance_memory_config_async(
        self,
        request: main_models.ModifyAgentInstanceMemoryConfigRequest,
    ) -> main_models.ModifyAgentInstanceMemoryConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_agent_instance_memory_config_with_options_async(request, runtime)

    def modify_app_instance_group_attribute_with_options(
        self,
        tmp_req: main_models.ModifyAppInstanceGroupAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInstanceGroupAttributeResponse:
        tmp_req.validate()
        request = main_models.ModifyAppInstanceGroupAttributeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.node_pool_shrink):
            query['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.session_timeout):
            query['SessionTimeout'] = request.session_timeout
        body = {}
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.per_session_per_app):
            body['PerSessionPerApp'] = request.per_session_per_app
        if not DaraCore.is_null(request.pre_open_app_id):
            body['PreOpenAppId'] = request.pre_open_app_id
        if not DaraCore.is_null(request.pre_open_mode):
            body['PreOpenMode'] = request.pre_open_mode
        if not DaraCore.is_null(request.security_policy_shrink):
            body['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInstanceGroupAttribute',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInstanceGroupAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_app_instance_group_attribute_with_options_async(
        self,
        tmp_req: main_models.ModifyAppInstanceGroupAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInstanceGroupAttributeResponse:
        tmp_req.validate()
        request = main_models.ModifyAppInstanceGroupAttributeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        if not DaraCore.is_null(tmp_req.security_policy):
            request.security_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_policy, 'SecurityPolicy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            query['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.node_pool_shrink):
            query['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.session_timeout):
            query['SessionTimeout'] = request.session_timeout
        body = {}
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.per_session_per_app):
            body['PerSessionPerApp'] = request.per_session_per_app
        if not DaraCore.is_null(request.pre_open_app_id):
            body['PreOpenAppId'] = request.pre_open_app_id
        if not DaraCore.is_null(request.pre_open_mode):
            body['PreOpenMode'] = request.pre_open_mode
        if not DaraCore.is_null(request.security_policy_shrink):
            body['SecurityPolicy'] = request.security_policy_shrink
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInstanceGroupAttribute',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInstanceGroupAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_app_instance_group_attribute(
        self,
        request: main_models.ModifyAppInstanceGroupAttributeRequest,
    ) -> main_models.ModifyAppInstanceGroupAttributeResponse:
        runtime = RuntimeOptions()
        return self.modify_app_instance_group_attribute_with_options(request, runtime)

    async def modify_app_instance_group_attribute_async(
        self,
        request: main_models.ModifyAppInstanceGroupAttributeRequest,
    ) -> main_models.ModifyAppInstanceGroupAttributeResponse:
        runtime = RuntimeOptions()
        return await self.modify_app_instance_group_attribute_with_options_async(request, runtime)

    def modify_app_instance_group_charge_type_with_options(
        self,
        tmp_req: main_models.ModifyAppInstanceGroupChargeTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInstanceGroupChargeTypeResponse:
        tmp_req.validate()
        request = main_models.ModifyAppInstanceGroupChargeTypeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.app_instance_group_ids):
            request.app_instance_group_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.app_instance_group_ids, 'AppInstanceGroupIds', 'json')
        body = {}
        if not DaraCore.is_null(request.app_instance_group_ids_shrink):
            body['AppInstanceGroupIds'] = request.app_instance_group_ids_shrink
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInstanceGroupChargeType',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInstanceGroupChargeTypeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_app_instance_group_charge_type_with_options_async(
        self,
        tmp_req: main_models.ModifyAppInstanceGroupChargeTypeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInstanceGroupChargeTypeResponse:
        tmp_req.validate()
        request = main_models.ModifyAppInstanceGroupChargeTypeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.app_instance_group_ids):
            request.app_instance_group_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.app_instance_group_ids, 'AppInstanceGroupIds', 'json')
        body = {}
        if not DaraCore.is_null(request.app_instance_group_ids_shrink):
            body['AppInstanceGroupIds'] = request.app_instance_group_ids_shrink
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.auto_renew):
            body['AutoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.charge_type):
            body['ChargeType'] = request.charge_type
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInstanceGroupChargeType',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInstanceGroupChargeTypeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_app_instance_group_charge_type(
        self,
        request: main_models.ModifyAppInstanceGroupChargeTypeRequest,
    ) -> main_models.ModifyAppInstanceGroupChargeTypeResponse:
        runtime = RuntimeOptions()
        return self.modify_app_instance_group_charge_type_with_options(request, runtime)

    async def modify_app_instance_group_charge_type_async(
        self,
        request: main_models.ModifyAppInstanceGroupChargeTypeRequest,
    ) -> main_models.ModifyAppInstanceGroupChargeTypeResponse:
        runtime = RuntimeOptions()
        return await self.modify_app_instance_group_charge_type_with_options_async(request, runtime)

    def modify_app_policy_with_options(
        self,
        tmp_req: main_models.ModifyAppPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppPolicyResponse:
        tmp_req.validate()
        request = main_models.ModifyAppPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.video_policy):
            request.video_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.video_policy, 'VideoPolicy', 'json')
        query = {}
        if not DaraCore.is_null(request.app_policy_id):
            query['AppPolicyId'] = request.app_policy_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.video_policy_shrink):
            query['VideoPolicy'] = request.video_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppPolicy',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_app_policy_with_options_async(
        self,
        tmp_req: main_models.ModifyAppPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppPolicyResponse:
        tmp_req.validate()
        request = main_models.ModifyAppPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.video_policy):
            request.video_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.video_policy, 'VideoPolicy', 'json')
        query = {}
        if not DaraCore.is_null(request.app_policy_id):
            query['AppPolicyId'] = request.app_policy_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.video_policy_shrink):
            query['VideoPolicy'] = request.video_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppPolicy',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_app_policy(
        self,
        request: main_models.ModifyAppPolicyRequest,
    ) -> main_models.ModifyAppPolicyResponse:
        runtime = RuntimeOptions()
        return self.modify_app_policy_with_options(request, runtime)

    async def modify_app_policy_async(
        self,
        request: main_models.ModifyAppPolicyRequest,
    ) -> main_models.ModifyAppPolicyResponse:
        runtime = RuntimeOptions()
        return await self.modify_app_policy_with_options_async(request, runtime)

    def modify_browser_instance_group_with_options(
        self,
        tmp_req: main_models.ModifyBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyBrowserInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.ModifyBrowserInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.browser_config):
            request.browser_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.browser_config, 'BrowserConfig', 'json')
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.policy):
            request.policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.policy, 'Policy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        if not DaraCore.is_null(tmp_req.timers):
            request.timers_shrink = Utils.array_to_string_with_specified_style(tmp_req.timers, 'Timers', 'json')
        query = {}
        if not DaraCore.is_null(request.browser_config_shrink):
            query['BrowserConfig'] = request.browser_config_shrink
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.policy_shrink):
            query['Policy'] = request.policy_shrink
        if not DaraCore.is_null(request.timers_shrink):
            query['Timers'] = request.timers_shrink
        body = {}
        if not DaraCore.is_null(request.auth_notification_enabled):
            body['AuthNotificationEnabled'] = request.auth_notification_enabled
        if not DaraCore.is_null(request.cloud_browser_name):
            body['CloudBrowserName'] = request.cloud_browser_name
        if not DaraCore.is_null(request.max_amount):
            body['MaxAmount'] = request.max_amount
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyBrowserInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_browser_instance_group_with_options_async(
        self,
        tmp_req: main_models.ModifyBrowserInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyBrowserInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.ModifyBrowserInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.browser_config):
            request.browser_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.browser_config, 'BrowserConfig', 'json')
        if not DaraCore.is_null(tmp_req.network):
            request.network_shrink = Utils.array_to_string_with_specified_style(tmp_req.network, 'Network', 'json')
        if not DaraCore.is_null(tmp_req.policy):
            request.policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.policy, 'Policy', 'json')
        if not DaraCore.is_null(tmp_req.storage_policy):
            request.storage_policy_shrink = Utils.array_to_string_with_specified_style(tmp_req.storage_policy, 'StoragePolicy', 'json')
        if not DaraCore.is_null(tmp_req.timers):
            request.timers_shrink = Utils.array_to_string_with_specified_style(tmp_req.timers, 'Timers', 'json')
        query = {}
        if not DaraCore.is_null(request.browser_config_shrink):
            query['BrowserConfig'] = request.browser_config_shrink
        if not DaraCore.is_null(request.browser_instance_group_id):
            query['BrowserInstanceGroupId'] = request.browser_instance_group_id
        if not DaraCore.is_null(request.policy_shrink):
            query['Policy'] = request.policy_shrink
        if not DaraCore.is_null(request.timers_shrink):
            query['Timers'] = request.timers_shrink
        body = {}
        if not DaraCore.is_null(request.auth_notification_enabled):
            body['AuthNotificationEnabled'] = request.auth_notification_enabled
        if not DaraCore.is_null(request.cloud_browser_name):
            body['CloudBrowserName'] = request.cloud_browser_name
        if not DaraCore.is_null(request.max_amount):
            body['MaxAmount'] = request.max_amount
        if not DaraCore.is_null(request.network_shrink):
            body['Network'] = request.network_shrink
        if not DaraCore.is_null(request.storage_policy_shrink):
            body['StoragePolicy'] = request.storage_policy_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyBrowserInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyBrowserInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_browser_instance_group(
        self,
        request: main_models.ModifyBrowserInstanceGroupRequest,
    ) -> main_models.ModifyBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.modify_browser_instance_group_with_options(request, runtime)

    async def modify_browser_instance_group_async(
        self,
        request: main_models.ModifyBrowserInstanceGroupRequest,
    ) -> main_models.ModifyBrowserInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.modify_browser_instance_group_with_options_async(request, runtime)

    def modify_node_pool_amount_with_options(
        self,
        tmp_req: main_models.ModifyNodePoolAmountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyNodePoolAmountResponse:
        tmp_req.validate()
        request = main_models.ModifyNodePoolAmountShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.node_pool_shrink):
            body['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyNodePoolAmount',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyNodePoolAmountResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_node_pool_amount_with_options_async(
        self,
        tmp_req: main_models.ModifyNodePoolAmountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyNodePoolAmountResponse:
        tmp_req.validate()
        request = main_models.ModifyNodePoolAmountShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.node_pool):
            request.node_pool_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool, 'NodePool', 'json')
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.node_pool_shrink):
            body['NodePool'] = request.node_pool_shrink
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyNodePoolAmount',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyNodePoolAmountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_node_pool_amount(
        self,
        request: main_models.ModifyNodePoolAmountRequest,
    ) -> main_models.ModifyNodePoolAmountResponse:
        runtime = RuntimeOptions()
        return self.modify_node_pool_amount_with_options(request, runtime)

    async def modify_node_pool_amount_async(
        self,
        request: main_models.ModifyNodePoolAmountRequest,
    ) -> main_models.ModifyNodePoolAmountResponse:
        runtime = RuntimeOptions()
        return await self.modify_node_pool_amount_with_options_async(request, runtime)

    def modify_node_pool_attribute_with_options(
        self,
        tmp_req: main_models.ModifyNodePoolAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyNodePoolAttributeResponse:
        tmp_req.validate()
        request = main_models.ModifyNodePoolAttributeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.node_pool_strategy):
            request.node_pool_strategy_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool_strategy, 'NodePoolStrategy', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.node_capacity):
            body['NodeCapacity'] = request.node_capacity
        if not DaraCore.is_null(request.node_pool_strategy_shrink):
            body['NodePoolStrategy'] = request.node_pool_strategy_shrink
        if not DaraCore.is_null(request.pool_id):
            body['PoolId'] = request.pool_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyNodePoolAttribute',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyNodePoolAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_node_pool_attribute_with_options_async(
        self,
        tmp_req: main_models.ModifyNodePoolAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyNodePoolAttributeResponse:
        tmp_req.validate()
        request = main_models.ModifyNodePoolAttributeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.node_pool_strategy):
            request.node_pool_strategy_shrink = Utils.array_to_string_with_specified_style(tmp_req.node_pool_strategy, 'NodePoolStrategy', 'json')
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.node_capacity):
            body['NodeCapacity'] = request.node_capacity
        if not DaraCore.is_null(request.node_pool_strategy_shrink):
            body['NodePoolStrategy'] = request.node_pool_strategy_shrink
        if not DaraCore.is_null(request.pool_id):
            body['PoolId'] = request.pool_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyNodePoolAttribute',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyNodePoolAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_node_pool_attribute(
        self,
        request: main_models.ModifyNodePoolAttributeRequest,
    ) -> main_models.ModifyNodePoolAttributeResponse:
        runtime = RuntimeOptions()
        return self.modify_node_pool_attribute_with_options(request, runtime)

    async def modify_node_pool_attribute_async(
        self,
        request: main_models.ModifyNodePoolAttributeRequest,
    ) -> main_models.ModifyNodePoolAttributeResponse:
        runtime = RuntimeOptions()
        return await self.modify_node_pool_attribute_with_options_async(request, runtime)

    def modify_share_image_with_options(
        self,
        request: main_models.ModifyShareImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyShareImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.add_account):
            body['AddAccount'] = request.add_account
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.remove_account):
            body['RemoveAccount'] = request.remove_account
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyShareImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyShareImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_share_image_with_options_async(
        self,
        request: main_models.ModifyShareImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyShareImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.add_account):
            body['AddAccount'] = request.add_account
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.remove_account):
            body['RemoveAccount'] = request.remove_account
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyShareImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyShareImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_share_image(
        self,
        request: main_models.ModifyShareImageRequest,
    ) -> main_models.ModifyShareImageResponse:
        runtime = RuntimeOptions()
        return self.modify_share_image_with_options(request, runtime)

    async def modify_share_image_async(
        self,
        request: main_models.ModifyShareImageRequest,
    ) -> main_models.ModifyShareImageResponse:
        runtime = RuntimeOptions()
        return await self.modify_share_image_with_options_async(request, runtime)

    def modify_tenant_config_with_options(
        self,
        request: main_models.ModifyTenantConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyTenantConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_expire_remind):
            body['AppInstanceGroupExpireRemind'] = request.app_instance_group_expire_remind
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyTenantConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyTenantConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_tenant_config_with_options_async(
        self,
        request: main_models.ModifyTenantConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyTenantConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_expire_remind):
            body['AppInstanceGroupExpireRemind'] = request.app_instance_group_expire_remind
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyTenantConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyTenantConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_tenant_config(
        self,
        request: main_models.ModifyTenantConfigRequest,
    ) -> main_models.ModifyTenantConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_tenant_config_with_options(request, runtime)

    async def modify_tenant_config_async(
        self,
        request: main_models.ModifyTenantConfigRequest,
    ) -> main_models.ModifyTenantConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_tenant_config_with_options_async(request, runtime)

    def modify_tenant_memory_config_with_options(
        self,
        request: main_models.ModifyTenantMemoryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyTenantMemoryConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.enabled):
            body['Enabled'] = request.enabled
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyTenantMemoryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyTenantMemoryConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_tenant_memory_config_with_options_async(
        self,
        request: main_models.ModifyTenantMemoryConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyTenantMemoryConfigResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.biz_type):
            body['BizType'] = request.biz_type
        if not DaraCore.is_null(request.enabled):
            body['Enabled'] = request.enabled
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyTenantMemoryConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyTenantMemoryConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_tenant_memory_config(
        self,
        request: main_models.ModifyTenantMemoryConfigRequest,
    ) -> main_models.ModifyTenantMemoryConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_tenant_memory_config_with_options(request, runtime)

    async def modify_tenant_memory_config_async(
        self,
        request: main_models.ModifyTenantMemoryConfigRequest,
    ) -> main_models.ModifyTenantMemoryConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_tenant_memory_config_with_options_async(request, runtime)

    def modify_wuying_server_attribute_with_options(
        self,
        request: main_models.ModifyWuyingServerAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWuyingServerAttributeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.erdma_enabled):
            body['ErdmaEnabled'] = request.erdma_enabled
        if not DaraCore.is_null(request.password):
            body['Password'] = request.password
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        if not DaraCore.is_null(request.wuying_server_name):
            body['WuyingServerName'] = request.wuying_server_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWuyingServerAttribute',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWuyingServerAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_wuying_server_attribute_with_options_async(
        self,
        request: main_models.ModifyWuyingServerAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWuyingServerAttributeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.erdma_enabled):
            body['ErdmaEnabled'] = request.erdma_enabled
        if not DaraCore.is_null(request.password):
            body['Password'] = request.password
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        if not DaraCore.is_null(request.wuying_server_name):
            body['WuyingServerName'] = request.wuying_server_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWuyingServerAttribute',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWuyingServerAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_wuying_server_attribute(
        self,
        request: main_models.ModifyWuyingServerAttributeRequest,
    ) -> main_models.ModifyWuyingServerAttributeResponse:
        runtime = RuntimeOptions()
        return self.modify_wuying_server_attribute_with_options(request, runtime)

    async def modify_wuying_server_attribute_async(
        self,
        request: main_models.ModifyWuyingServerAttributeRequest,
    ) -> main_models.ModifyWuyingServerAttributeResponse:
        runtime = RuntimeOptions()
        return await self.modify_wuying_server_attribute_with_options_async(request, runtime)

    def modify_wuying_server_spec_with_options(
        self,
        request: main_models.ModifyWuyingServerSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWuyingServerSpecResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.after_status):
            body['AfterStatus'] = request.after_status
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.server_instance_type):
            body['ServerInstanceType'] = request.server_instance_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWuyingServerSpec',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWuyingServerSpecResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_wuying_server_spec_with_options_async(
        self,
        request: main_models.ModifyWuyingServerSpecRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWuyingServerSpecResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.after_status):
            body['AfterStatus'] = request.after_status
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.server_instance_type):
            body['ServerInstanceType'] = request.server_instance_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWuyingServerSpec',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWuyingServerSpecResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_wuying_server_spec(
        self,
        request: main_models.ModifyWuyingServerSpecRequest,
    ) -> main_models.ModifyWuyingServerSpecResponse:
        runtime = RuntimeOptions()
        return self.modify_wuying_server_spec_with_options(request, runtime)

    async def modify_wuying_server_spec_async(
        self,
        request: main_models.ModifyWuyingServerSpecRequest,
    ) -> main_models.ModifyWuyingServerSpecResponse:
        runtime = RuntimeOptions()
        return await self.modify_wuying_server_spec_with_options_async(request, runtime)

    def page_list_app_instance_group_user_with_options(
        self,
        request: main_models.PageListAppInstanceGroupUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PageListAppInstanceGroupUserResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PageListAppInstanceGroupUser',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PageListAppInstanceGroupUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def page_list_app_instance_group_user_with_options_async(
        self,
        request: main_models.PageListAppInstanceGroupUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PageListAppInstanceGroupUserResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PageListAppInstanceGroupUser',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PageListAppInstanceGroupUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def page_list_app_instance_group_user(
        self,
        request: main_models.PageListAppInstanceGroupUserRequest,
    ) -> main_models.PageListAppInstanceGroupUserResponse:
        runtime = RuntimeOptions()
        return self.page_list_app_instance_group_user_with_options(request, runtime)

    async def page_list_app_instance_group_user_async(
        self,
        request: main_models.PageListAppInstanceGroupUserRequest,
    ) -> main_models.PageListAppInstanceGroupUserResponse:
        runtime = RuntimeOptions()
        return await self.page_list_app_instance_group_user_with_options_async(request, runtime)

    def query_app_instance_group_report_list_with_options(
        self,
        request: main_models.QueryAppInstanceGroupReportListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAppInstanceGroupReportListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            body['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.end_user_id):
            body['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date):
            body['StatDate'] = request.stat_date
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryAppInstanceGroupReportList',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAppInstanceGroupReportListResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_app_instance_group_report_list_with_options_async(
        self,
        request: main_models.QueryAppInstanceGroupReportListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAppInstanceGroupReportListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_name):
            body['AppInstanceGroupName'] = request.app_instance_group_name
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.end_user_id):
            body['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date):
            body['StatDate'] = request.stat_date
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryAppInstanceGroupReportList',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAppInstanceGroupReportListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_app_instance_group_report_list(
        self,
        request: main_models.QueryAppInstanceGroupReportListRequest,
    ) -> main_models.QueryAppInstanceGroupReportListResponse:
        runtime = RuntimeOptions()
        return self.query_app_instance_group_report_list_with_options(request, runtime)

    async def query_app_instance_group_report_list_async(
        self,
        request: main_models.QueryAppInstanceGroupReportListRequest,
    ) -> main_models.QueryAppInstanceGroupReportListResponse:
        runtime = RuntimeOptions()
        return await self.query_app_instance_group_report_list_with_options_async(request, runtime)

    def query_connection_report_with_options(
        self,
        request: main_models.QueryConnectionReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryConnectionReportResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryConnectionReport',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryConnectionReportResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_connection_report_with_options_async(
        self,
        request: main_models.QueryConnectionReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryConnectionReportResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryConnectionReport',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryConnectionReportResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_connection_report(
        self,
        request: main_models.QueryConnectionReportRequest,
    ) -> main_models.QueryConnectionReportResponse:
        runtime = RuntimeOptions()
        return self.query_connection_report_with_options(request, runtime)

    async def query_connection_report_async(
        self,
        request: main_models.QueryConnectionReportRequest,
    ) -> main_models.QueryConnectionReportResponse:
        runtime = RuntimeOptions()
        return await self.query_connection_report_with_options_async(request, runtime)

    def query_dau_report_data_with_options(
        self,
        request: main_models.QueryDauReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDauReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryDauReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDauReportDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_dau_report_data_with_options_async(
        self,
        request: main_models.QueryDauReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDauReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryDauReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDauReportDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_dau_report_data(
        self,
        request: main_models.QueryDauReportDataRequest,
    ) -> main_models.QueryDauReportDataResponse:
        runtime = RuntimeOptions()
        return self.query_dau_report_data_with_options(request, runtime)

    async def query_dau_report_data_async(
        self,
        request: main_models.QueryDauReportDataRequest,
    ) -> main_models.QueryDauReportDataResponse:
        runtime = RuntimeOptions()
        return await self.query_dau_report_data_with_options_async(request, runtime)

    def query_mau_report_data_with_options(
        self,
        request: main_models.QueryMauReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryMauReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryMauReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryMauReportDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_mau_report_data_with_options_async(
        self,
        request: main_models.QueryMauReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryMauReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryMauReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryMauReportDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_mau_report_data(
        self,
        request: main_models.QueryMauReportDataRequest,
    ) -> main_models.QueryMauReportDataResponse:
        runtime = RuntimeOptions()
        return self.query_mau_report_data_with_options(request, runtime)

    async def query_mau_report_data_async(
        self,
        request: main_models.QueryMauReportDataRequest,
    ) -> main_models.QueryMauReportDataResponse:
        runtime = RuntimeOptions()
        return await self.query_mau_report_data_with_options_async(request, runtime)

    def query_model_usage_info_with_options(
        self,
        request: main_models.QueryModelUsageInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryModelUsageInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.model_type):
            query['ModelType'] = request.model_type
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            query['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryModelUsageInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryModelUsageInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_model_usage_info_with_options_async(
        self,
        request: main_models.QueryModelUsageInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryModelUsageInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.model_type):
            query['ModelType'] = request.model_type
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            query['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryModelUsageInfo',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryModelUsageInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_model_usage_info(
        self,
        request: main_models.QueryModelUsageInfoRequest,
    ) -> main_models.QueryModelUsageInfoResponse:
        runtime = RuntimeOptions()
        return self.query_model_usage_info_with_options(request, runtime)

    async def query_model_usage_info_async(
        self,
        request: main_models.QueryModelUsageInfoRequest,
    ) -> main_models.QueryModelUsageInfoResponse:
        runtime = RuntimeOptions()
        return await self.query_model_usage_info_with_options_async(request, runtime)

    def query_model_usage_list_with_options(
        self,
        request: main_models.QueryModelUsageListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryModelUsageListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.model_type):
            query['ModelType'] = request.model_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_type):
            query['SortType'] = request.sort_type
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            query['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryModelUsageList',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryModelUsageListResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_model_usage_list_with_options_async(
        self,
        request: main_models.QueryModelUsageListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryModelUsageListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.model_type):
            query['ModelType'] = request.model_type
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_type):
            query['SortType'] = request.sort_type
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            query['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryModelUsageList',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryModelUsageListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_model_usage_list(
        self,
        request: main_models.QueryModelUsageListRequest,
    ) -> main_models.QueryModelUsageListResponse:
        runtime = RuntimeOptions()
        return self.query_model_usage_list_with_options(request, runtime)

    async def query_model_usage_list_async(
        self,
        request: main_models.QueryModelUsageListRequest,
    ) -> main_models.QueryModelUsageListResponse:
        runtime = RuntimeOptions()
        return await self.query_model_usage_list_with_options_async(request, runtime)

    def query_network_rtt_report_with_options(
        self,
        request: main_models.QueryNetworkRttReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryNetworkRttReportResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryNetworkRttReport',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryNetworkRttReportResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_network_rtt_report_with_options_async(
        self,
        request: main_models.QueryNetworkRttReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryNetworkRttReportResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryNetworkRttReport',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryNetworkRttReportResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_network_rtt_report(
        self,
        request: main_models.QueryNetworkRttReportRequest,
    ) -> main_models.QueryNetworkRttReportResponse:
        runtime = RuntimeOptions()
        return self.query_network_rtt_report_with_options(request, runtime)

    async def query_network_rtt_report_async(
        self,
        request: main_models.QueryNetworkRttReportRequest,
    ) -> main_models.QueryNetworkRttReportResponse:
        runtime = RuntimeOptions()
        return await self.query_network_rtt_report_with_options_async(request, runtime)

    def query_node_report_data_with_options(
        self,
        request: main_models.QueryNodeReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryNodeReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            body['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryNodeReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryNodeReportDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_node_report_data_with_options_async(
        self,
        request: main_models.QueryNodeReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryNodeReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            body['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryNodeReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryNodeReportDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_node_report_data(
        self,
        request: main_models.QueryNodeReportDataRequest,
    ) -> main_models.QueryNodeReportDataResponse:
        runtime = RuntimeOptions()
        return self.query_node_report_data_with_options(request, runtime)

    async def query_node_report_data_async(
        self,
        request: main_models.QueryNodeReportDataRequest,
    ) -> main_models.QueryNodeReportDataResponse:
        runtime = RuntimeOptions()
        return await self.query_node_report_data_with_options_async(request, runtime)

    def query_session_data_with_options(
        self,
        request: main_models.QuerySessionDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QuerySessionDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.stat_date):
            body['StatDate'] = request.stat_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QuerySessionData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QuerySessionDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_session_data_with_options_async(
        self,
        request: main_models.QuerySessionDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QuerySessionDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.stat_date):
            body['StatDate'] = request.stat_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QuerySessionData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QuerySessionDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_session_data(
        self,
        request: main_models.QuerySessionDataRequest,
    ) -> main_models.QuerySessionDataResponse:
        runtime = RuntimeOptions()
        return self.query_session_data_with_options(request, runtime)

    async def query_session_data_async(
        self,
        request: main_models.QuerySessionDataRequest,
    ) -> main_models.QuerySessionDataResponse:
        runtime = RuntimeOptions()
        return await self.query_session_data_with_options_async(request, runtime)

    def query_session_report_data_with_options(
        self,
        request: main_models.QuerySessionReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QuerySessionReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            body['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QuerySessionReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QuerySessionReportDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_session_report_data_with_options_async(
        self,
        request: main_models.QuerySessionReportDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QuerySessionReportDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.stat_date_type):
            body['StatDateType'] = request.stat_date_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QuerySessionReportData',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QuerySessionReportDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_session_report_data(
        self,
        request: main_models.QuerySessionReportDataRequest,
    ) -> main_models.QuerySessionReportDataResponse:
        runtime = RuntimeOptions()
        return self.query_session_report_data_with_options(request, runtime)

    async def query_session_report_data_async(
        self,
        request: main_models.QuerySessionReportDataRequest,
    ) -> main_models.QuerySessionReportDataResponse:
        runtime = RuntimeOptions()
        return await self.query_session_report_data_with_options_async(request, runtime)

    def query_user_app_usage_aggregate_by_hour_with_options(
        self,
        request: main_models.QueryUserAppUsageAggregateByHourRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUserAppUsageAggregateByHourResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryUserAppUsageAggregateByHour',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUserAppUsageAggregateByHourResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_user_app_usage_aggregate_by_hour_with_options_async(
        self,
        request: main_models.QueryUserAppUsageAggregateByHourRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUserAppUsageAggregateByHourResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryUserAppUsageAggregateByHour',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUserAppUsageAggregateByHourResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_user_app_usage_aggregate_by_hour(
        self,
        request: main_models.QueryUserAppUsageAggregateByHourRequest,
    ) -> main_models.QueryUserAppUsageAggregateByHourResponse:
        runtime = RuntimeOptions()
        return self.query_user_app_usage_aggregate_by_hour_with_options(request, runtime)

    async def query_user_app_usage_aggregate_by_hour_async(
        self,
        request: main_models.QueryUserAppUsageAggregateByHourRequest,
    ) -> main_models.QueryUserAppUsageAggregateByHourResponse:
        runtime = RuntimeOptions()
        return await self.query_user_app_usage_aggregate_by_hour_with_options_async(request, runtime)

    def query_user_app_usage_time_rank_with_options(
        self,
        request: main_models.QueryUserAppUsageTimeRankRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUserAppUsageTimeRankResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryUserAppUsageTimeRank',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUserAppUsageTimeRankResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_user_app_usage_time_rank_with_options_async(
        self,
        request: main_models.QueryUserAppUsageTimeRankRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUserAppUsageTimeRankResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryUserAppUsageTimeRank',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUserAppUsageTimeRankResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_user_app_usage_time_rank(
        self,
        request: main_models.QueryUserAppUsageTimeRankRequest,
    ) -> main_models.QueryUserAppUsageTimeRankResponse:
        runtime = RuntimeOptions()
        return self.query_user_app_usage_time_rank_with_options(request, runtime)

    async def query_user_app_usage_time_rank_async(
        self,
        request: main_models.QueryUserAppUsageTimeRankRequest,
    ) -> main_models.QueryUserAppUsageTimeRankResponse:
        runtime = RuntimeOptions()
        return await self.query_user_app_usage_time_rank_with_options_async(request, runtime)

    def query_user_usage_report_with_options(
        self,
        request: main_models.QueryUserUsageReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUserUsageReportResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.connection_status):
            body['ConnectionStatus'] = request.connection_status
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryUserUsageReport',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUserUsageReportResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_user_usage_report_with_options_async(
        self,
        request: main_models.QueryUserUsageReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUserUsageReportResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.connection_status):
            body['ConnectionStatus'] = request.connection_status
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.user_id):
            body['UserId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryUserUsageReport',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUserUsageReportResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_user_usage_report(
        self,
        request: main_models.QueryUserUsageReportRequest,
    ) -> main_models.QueryUserUsageReportResponse:
        runtime = RuntimeOptions()
        return self.query_user_usage_report_with_options(request, runtime)

    async def query_user_usage_report_async(
        self,
        request: main_models.QueryUserUsageReportRequest,
    ) -> main_models.QueryUserUsageReportResponse:
        runtime = RuntimeOptions()
        return await self.query_user_usage_report_with_options_async(request, runtime)

    def remove_provider_template_from_model_template_with_options(
        self,
        request: main_models.RemoveProviderTemplateFromModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveProviderTemplateFromModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveProviderTemplateFromModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveProviderTemplateFromModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_provider_template_from_model_template_with_options_async(
        self,
        request: main_models.RemoveProviderTemplateFromModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveProviderTemplateFromModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveProviderTemplateFromModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveProviderTemplateFromModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_provider_template_from_model_template(
        self,
        request: main_models.RemoveProviderTemplateFromModelTemplateRequest,
    ) -> main_models.RemoveProviderTemplateFromModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.remove_provider_template_from_model_template_with_options(request, runtime)

    async def remove_provider_template_from_model_template_async(
        self,
        request: main_models.RemoveProviderTemplateFromModelTemplateRequest,
    ) -> main_models.RemoveProviderTemplateFromModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.remove_provider_template_from_model_template_with_options_async(request, runtime)

    def remove_resource_group_model_template_with_options(
        self,
        request: main_models.RemoveResourceGroupModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveResourceGroupModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.resource_group_ids):
            body['ResourceGroupIds'] = request.resource_group_ids
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveResourceGroupModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveResourceGroupModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_resource_group_model_template_with_options_async(
        self,
        request: main_models.RemoveResourceGroupModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveResourceGroupModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.resource_group_ids):
            body['ResourceGroupIds'] = request.resource_group_ids
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveResourceGroupModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveResourceGroupModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_resource_group_model_template(
        self,
        request: main_models.RemoveResourceGroupModelTemplateRequest,
    ) -> main_models.RemoveResourceGroupModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.remove_resource_group_model_template_with_options(request, runtime)

    async def remove_resource_group_model_template_async(
        self,
        request: main_models.RemoveResourceGroupModelTemplateRequest,
    ) -> main_models.RemoveResourceGroupModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.remove_resource_group_model_template_with_options_async(request, runtime)

    def remove_runtime_channel_with_options(
        self,
        request: main_models.RemoveRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveRuntimeChannelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveRuntimeChannelResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_runtime_channel_with_options_async(
        self,
        request: main_models.RemoveRuntimeChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveRuntimeChannelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveRuntimeChannel',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveRuntimeChannelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_runtime_channel(
        self,
        request: main_models.RemoveRuntimeChannelRequest,
    ) -> main_models.RemoveRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return self.remove_runtime_channel_with_options(request, runtime)

    async def remove_runtime_channel_async(
        self,
        request: main_models.RemoveRuntimeChannelRequest,
    ) -> main_models.RemoveRuntimeChannelResponse:
        runtime = RuntimeOptions()
        return await self.remove_runtime_channel_with_options_async(request, runtime)

    def remove_runtime_model_template_with_options(
        self,
        request: main_models.RemoveRuntimeModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveRuntimeModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveRuntimeModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveRuntimeModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_runtime_model_template_with_options_async(
        self,
        request: main_models.RemoveRuntimeModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveRuntimeModelTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.model_template_id):
            body['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RemoveRuntimeModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveRuntimeModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_runtime_model_template(
        self,
        request: main_models.RemoveRuntimeModelTemplateRequest,
    ) -> main_models.RemoveRuntimeModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.remove_runtime_model_template_with_options(request, runtime)

    async def remove_runtime_model_template_async(
        self,
        request: main_models.RemoveRuntimeModelTemplateRequest,
    ) -> main_models.RemoveRuntimeModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.remove_runtime_model_template_with_options_async(request, runtime)

    def renew_app_instance_group_with_options(
        self,
        tmp_req: main_models.RenewAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenewAppInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.RenewAppInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.renew_nodes):
            request.renew_nodes_shrink = Utils.array_to_string_with_specified_style(tmp_req.renew_nodes, 'RenewNodes', 'json')
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.auto_pay):
            query['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.period):
            query['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            query['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            query['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.renew_amount):
            query['RenewAmount'] = request.renew_amount
        if not DaraCore.is_null(request.renew_mode):
            query['RenewMode'] = request.renew_mode
        if not DaraCore.is_null(request.renew_nodes_shrink):
            query['RenewNodes'] = request.renew_nodes_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RenewAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenewAppInstanceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def renew_app_instance_group_with_options_async(
        self,
        tmp_req: main_models.RenewAppInstanceGroupRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenewAppInstanceGroupResponse:
        tmp_req.validate()
        request = main_models.RenewAppInstanceGroupShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.renew_nodes):
            request.renew_nodes_shrink = Utils.array_to_string_with_specified_style(tmp_req.renew_nodes, 'RenewNodes', 'json')
        query = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.auto_pay):
            query['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.period):
            query['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            query['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.promotion_id):
            query['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.renew_amount):
            query['RenewAmount'] = request.renew_amount
        if not DaraCore.is_null(request.renew_mode):
            query['RenewMode'] = request.renew_mode
        if not DaraCore.is_null(request.renew_nodes_shrink):
            query['RenewNodes'] = request.renew_nodes_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RenewAppInstanceGroup',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenewAppInstanceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def renew_app_instance_group(
        self,
        request: main_models.RenewAppInstanceGroupRequest,
    ) -> main_models.RenewAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return self.renew_app_instance_group_with_options(request, runtime)

    async def renew_app_instance_group_async(
        self,
        request: main_models.RenewAppInstanceGroupRequest,
    ) -> main_models.RenewAppInstanceGroupResponse:
        runtime = RuntimeOptions()
        return await self.renew_app_instance_group_with_options_async(request, runtime)

    def renew_wuying_server_with_options(
        self,
        request: main_models.RenewWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenewWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RenewWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenewWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def renew_wuying_server_with_options_async(
        self,
        request: main_models.RenewWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenewWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auto_pay):
            body['AutoPay'] = request.auto_pay
        if not DaraCore.is_null(request.period):
            body['Period'] = request.period
        if not DaraCore.is_null(request.period_unit):
            body['PeriodUnit'] = request.period_unit
        if not DaraCore.is_null(request.promotion_id):
            body['PromotionId'] = request.promotion_id
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RenewWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenewWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def renew_wuying_server(
        self,
        request: main_models.RenewWuyingServerRequest,
    ) -> main_models.RenewWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.renew_wuying_server_with_options(request, runtime)

    async def renew_wuying_server_async(
        self,
        request: main_models.RenewWuyingServerRequest,
    ) -> main_models.RenewWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.renew_wuying_server_with_options_async(request, runtime)

    def resize_wuying_server_disk_with_options(
        self,
        tmp_req: main_models.ResizeWuyingServerDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResizeWuyingServerDiskResponse:
        tmp_req.validate()
        request = main_models.ResizeWuyingServerDiskShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.data_disk_list):
            request.data_disk_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.data_disk_list, 'DataDiskList', 'json')
        body = {}
        if not DaraCore.is_null(request.data_disk_list_shrink):
            body['DataDiskList'] = request.data_disk_list_shrink
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.system_disk_new_size):
            body['SystemDiskNewSize'] = request.system_disk_new_size
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ResizeWuyingServerDisk',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResizeWuyingServerDiskResponse(),
            self.call_api(params, req, runtime)
        )

    async def resize_wuying_server_disk_with_options_async(
        self,
        tmp_req: main_models.ResizeWuyingServerDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResizeWuyingServerDiskResponse:
        tmp_req.validate()
        request = main_models.ResizeWuyingServerDiskShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.data_disk_list):
            request.data_disk_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.data_disk_list, 'DataDiskList', 'json')
        body = {}
        if not DaraCore.is_null(request.data_disk_list_shrink):
            body['DataDiskList'] = request.data_disk_list_shrink
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.system_disk_new_size):
            body['SystemDiskNewSize'] = request.system_disk_new_size
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ResizeWuyingServerDisk',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResizeWuyingServerDiskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def resize_wuying_server_disk(
        self,
        request: main_models.ResizeWuyingServerDiskRequest,
    ) -> main_models.ResizeWuyingServerDiskResponse:
        runtime = RuntimeOptions()
        return self.resize_wuying_server_disk_with_options(request, runtime)

    async def resize_wuying_server_disk_async(
        self,
        request: main_models.ResizeWuyingServerDiskRequest,
    ) -> main_models.ResizeWuyingServerDiskResponse:
        runtime = RuntimeOptions()
        return await self.resize_wuying_server_disk_with_options_async(request, runtime)

    def restart_wuying_server_with_options(
        self,
        request: main_models.RestartWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartWuyingServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.enable_restart_retry):
            query['EnableRestartRetry'] = request.enable_restart_retry
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        body_flat = {}
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RestartWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def restart_wuying_server_with_options_async(
        self,
        request: main_models.RestartWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartWuyingServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.enable_restart_retry):
            query['EnableRestartRetry'] = request.enable_restart_retry
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        body_flat = {}
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RestartWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def restart_wuying_server(
        self,
        request: main_models.RestartWuyingServerRequest,
    ) -> main_models.RestartWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.restart_wuying_server_with_options(request, runtime)

    async def restart_wuying_server_async(
        self,
        request: main_models.RestartWuyingServerRequest,
    ) -> main_models.RestartWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.restart_wuying_server_with_options_async(request, runtime)

    def run_app_instance_command_with_options(
        self,
        request: main_models.RunAppInstanceCommandRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RunAppInstanceCommandResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_ids):
            body['AppInstanceGroupIds'] = request.app_instance_group_ids
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.app_instance_persistent_ids):
            body['AppInstancePersistentIds'] = request.app_instance_persistent_ids
        if not DaraCore.is_null(request.command_content):
            body['CommandContent'] = request.command_content
        if not DaraCore.is_null(request.command_param):
            body['CommandParam'] = request.command_param
        if not DaraCore.is_null(request.command_type):
            body['CommandType'] = request.command_type
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.run_script_type):
            body['RunScriptType'] = request.run_script_type
        if not DaraCore.is_null(request.timeout):
            body['Timeout'] = request.timeout
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RunAppInstanceCommand',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RunAppInstanceCommandResponse(),
            self.call_api(params, req, runtime)
        )

    async def run_app_instance_command_with_options_async(
        self,
        request: main_models.RunAppInstanceCommandRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RunAppInstanceCommandResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_ids):
            body['AppInstanceGroupIds'] = request.app_instance_group_ids
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.app_instance_persistent_ids):
            body['AppInstancePersistentIds'] = request.app_instance_persistent_ids
        if not DaraCore.is_null(request.command_content):
            body['CommandContent'] = request.command_content
        if not DaraCore.is_null(request.command_param):
            body['CommandParam'] = request.command_param
        if not DaraCore.is_null(request.command_type):
            body['CommandType'] = request.command_type
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.run_script_type):
            body['RunScriptType'] = request.run_script_type
        if not DaraCore.is_null(request.timeout):
            body['Timeout'] = request.timeout
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RunAppInstanceCommand',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RunAppInstanceCommandResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def run_app_instance_command(
        self,
        request: main_models.RunAppInstanceCommandRequest,
    ) -> main_models.RunAppInstanceCommandResponse:
        runtime = RuntimeOptions()
        return self.run_app_instance_command_with_options(request, runtime)

    async def run_app_instance_command_async(
        self,
        request: main_models.RunAppInstanceCommandRequest,
    ) -> main_models.RunAppInstanceCommandResponse:
        runtime = RuntimeOptions()
        return await self.run_app_instance_command_with_options_async(request, runtime)

    def send_runtime_qr_code_config_channel_message_with_options(
        self,
        request: main_models.SendRuntimeQrCodeConfigChannelMessageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendRuntimeQrCodeConfigChannelMessageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SendRuntimeQrCodeConfigChannelMessage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendRuntimeQrCodeConfigChannelMessageResponse(),
            self.call_api(params, req, runtime)
        )

    async def send_runtime_qr_code_config_channel_message_with_options_async(
        self,
        request: main_models.SendRuntimeQrCodeConfigChannelMessageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendRuntimeQrCodeConfigChannelMessageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_platform):
            body['AgentPlatform'] = request.agent_platform
        if not DaraCore.is_null(request.agent_provider):
            body['AgentProvider'] = request.agent_provider
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.runtime_ids):
            body['RuntimeIds'] = request.runtime_ids
        if not DaraCore.is_null(request.runtime_type):
            body['RuntimeType'] = request.runtime_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SendRuntimeQrCodeConfigChannelMessage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendRuntimeQrCodeConfigChannelMessageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def send_runtime_qr_code_config_channel_message(
        self,
        request: main_models.SendRuntimeQrCodeConfigChannelMessageRequest,
    ) -> main_models.SendRuntimeQrCodeConfigChannelMessageResponse:
        runtime = RuntimeOptions()
        return self.send_runtime_qr_code_config_channel_message_with_options(request, runtime)

    async def send_runtime_qr_code_config_channel_message_async(
        self,
        request: main_models.SendRuntimeQrCodeConfigChannelMessageRequest,
    ) -> main_models.SendRuntimeQrCodeConfigChannelMessageResponse:
        runtime = RuntimeOptions()
        return await self.send_runtime_qr_code_config_channel_message_with_options_async(request, runtime)

    def set_user_profile_path_rules_with_options(
        self,
        request: main_models.SetUserProfilePathRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetUserProfilePathRulesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.user_profile_path_rules):
            body['UserProfilePathRules'] = request.user_profile_path_rules
        if not DaraCore.is_null(request.user_profile_rule_type):
            body['UserProfileRuleType'] = request.user_profile_rule_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SetUserProfilePathRules',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetUserProfilePathRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_user_profile_path_rules_with_options_async(
        self,
        request: main_models.SetUserProfilePathRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetUserProfilePathRulesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_group_set_id):
            body['AppInstanceGroupSetId'] = request.app_instance_group_set_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.user_profile_path_rules):
            body['UserProfilePathRules'] = request.user_profile_path_rules
        if not DaraCore.is_null(request.user_profile_rule_type):
            body['UserProfileRuleType'] = request.user_profile_rule_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SetUserProfilePathRules',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetUserProfilePathRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_user_profile_path_rules(
        self,
        request: main_models.SetUserProfilePathRulesRequest,
    ) -> main_models.SetUserProfilePathRulesResponse:
        runtime = RuntimeOptions()
        return self.set_user_profile_path_rules_with_options(request, runtime)

    async def set_user_profile_path_rules_async(
        self,
        request: main_models.SetUserProfilePathRulesRequest,
    ) -> main_models.SetUserProfilePathRulesResponse:
        runtime = RuntimeOptions()
        return await self.set_user_profile_path_rules_with_options_async(request, runtime)

    def start_task_for_create_image_with_options(
        self,
        request: main_models.StartTaskForCreateImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartTaskForCreateImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_create_mode):
            body['ImageCreateMode'] = request.image_create_mode
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.jump_step):
            body['JumpStep'] = request.jump_step
        if not DaraCore.is_null(request.performance_type):
            body['PerformanceType'] = request.performance_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_list):
            body['ResourceList'] = request.resource_list
        if not DaraCore.is_null(request.retry_type):
            body['RetryType'] = request.retry_type
        if not DaraCore.is_null(request.run_mode):
            body['RunMode'] = request.run_mode
        if not DaraCore.is_null(request.source_region):
            body['SourceRegion'] = request.source_region
        if not DaraCore.is_null(request.sub_instance_id):
            body['SubInstanceId'] = request.sub_instance_id
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartTaskForCreateImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartTaskForCreateImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_task_for_create_image_with_options_async(
        self,
        request: main_models.StartTaskForCreateImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartTaskForCreateImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_create_mode):
            body['ImageCreateMode'] = request.image_create_mode
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.jump_step):
            body['JumpStep'] = request.jump_step
        if not DaraCore.is_null(request.performance_type):
            body['PerformanceType'] = request.performance_type
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_list):
            body['ResourceList'] = request.resource_list
        if not DaraCore.is_null(request.retry_type):
            body['RetryType'] = request.retry_type
        if not DaraCore.is_null(request.run_mode):
            body['RunMode'] = request.run_mode
        if not DaraCore.is_null(request.source_region):
            body['SourceRegion'] = request.source_region
        if not DaraCore.is_null(request.sub_instance_id):
            body['SubInstanceId'] = request.sub_instance_id
        if not DaraCore.is_null(request.system_disk_size):
            body['SystemDiskSize'] = request.system_disk_size
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartTaskForCreateImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartTaskForCreateImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_task_for_create_image(
        self,
        request: main_models.StartTaskForCreateImageRequest,
    ) -> main_models.StartTaskForCreateImageResponse:
        runtime = RuntimeOptions()
        return self.start_task_for_create_image_with_options(request, runtime)

    async def start_task_for_create_image_async(
        self,
        request: main_models.StartTaskForCreateImageRequest,
    ) -> main_models.StartTaskForCreateImageResponse:
        runtime = RuntimeOptions()
        return await self.start_task_for_create_image_with_options_async(request, runtime)

    def start_task_for_distribute_image_with_options(
        self,
        request: main_models.StartTaskForDistributeImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartTaskForDistributeImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.destination_region_list):
            body['DestinationRegionList'] = request.destination_region_list
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.retry_type):
            body['RetryType'] = request.retry_type
        if not DaraCore.is_null(request.source_region):
            body['SourceRegion'] = request.source_region
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartTaskForDistributeImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartTaskForDistributeImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_task_for_distribute_image_with_options_async(
        self,
        request: main_models.StartTaskForDistributeImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartTaskForDistributeImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.destination_region_list):
            body['DestinationRegionList'] = request.destination_region_list
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.retry_type):
            body['RetryType'] = request.retry_type
        if not DaraCore.is_null(request.source_region):
            body['SourceRegion'] = request.source_region
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartTaskForDistributeImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartTaskForDistributeImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_task_for_distribute_image(
        self,
        request: main_models.StartTaskForDistributeImageRequest,
    ) -> main_models.StartTaskForDistributeImageResponse:
        runtime = RuntimeOptions()
        return self.start_task_for_distribute_image_with_options(request, runtime)

    async def start_task_for_distribute_image_async(
        self,
        request: main_models.StartTaskForDistributeImageRequest,
    ) -> main_models.StartTaskForDistributeImageResponse:
        runtime = RuntimeOptions()
        return await self.start_task_for_distribute_image_with_options_async(request, runtime)

    def start_wuying_server_with_options(
        self,
        request: main_models.StartWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        body_flat = {}
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_wuying_server_with_options_async(
        self,
        request: main_models.StartWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        body_flat = {}
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_wuying_server(
        self,
        request: main_models.StartWuyingServerRequest,
    ) -> main_models.StartWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.start_wuying_server_with_options(request, runtime)

    async def start_wuying_server_async(
        self,
        request: main_models.StartWuyingServerRequest,
    ) -> main_models.StartWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.start_wuying_server_with_options_async(request, runtime)

    def stop_wuying_server_with_options(
        self,
        request: main_models.StopWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.force):
            body['Force'] = request.force
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        body_flat = {}
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopWuyingServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_wuying_server_with_options_async(
        self,
        request: main_models.StopWuyingServerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopWuyingServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.force):
            body['Force'] = request.force
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        body_flat = {}
        if not DaraCore.is_null(request.wuying_server_id_list):
            body_flat['WuyingServerIdList'] = request.wuying_server_id_list
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopWuyingServer',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopWuyingServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_wuying_server(
        self,
        request: main_models.StopWuyingServerRequest,
    ) -> main_models.StopWuyingServerResponse:
        runtime = RuntimeOptions()
        return self.stop_wuying_server_with_options(request, runtime)

    async def stop_wuying_server_async(
        self,
        request: main_models.StopWuyingServerRequest,
    ) -> main_models.StopWuyingServerResponse:
        runtime = RuntimeOptions()
        return await self.stop_wuying_server_with_options_async(request, runtime)

    def submit_image_with_options(
        self,
        request: main_models.SubmitImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.destination_region_list):
            body['DestinationRegionList'] = request.destination_region_list
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_image_with_options_async(
        self,
        request: main_models.SubmitImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.destination_region_list):
            body['DestinationRegionList'] = request.destination_region_list
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_image(
        self,
        request: main_models.SubmitImageRequest,
    ) -> main_models.SubmitImageResponse:
        runtime = RuntimeOptions()
        return self.submit_image_with_options(request, runtime)

    async def submit_image_async(
        self,
        request: main_models.SubmitImageRequest,
    ) -> main_models.SubmitImageResponse:
        runtime = RuntimeOptions()
        return await self.submit_image_with_options_async(request, runtime)

    def tag_cloud_resources_with_options(
        self,
        request: main_models.TagCloudResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagCloudResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_ids):
            body['ResourceIds'] = request.resource_ids
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tags):
            body['Tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagCloudResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagCloudResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def tag_cloud_resources_with_options_async(
        self,
        request: main_models.TagCloudResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagCloudResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_ids):
            body['ResourceIds'] = request.resource_ids
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tags):
            body['Tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagCloudResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagCloudResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def tag_cloud_resources(
        self,
        request: main_models.TagCloudResourcesRequest,
    ) -> main_models.TagCloudResourcesResponse:
        runtime = RuntimeOptions()
        return self.tag_cloud_resources_with_options(request, runtime)

    async def tag_cloud_resources_async(
        self,
        request: main_models.TagCloudResourcesRequest,
    ) -> main_models.TagCloudResourcesResponse:
        runtime = RuntimeOptions()
        return await self.tag_cloud_resources_with_options_async(request, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def tag_resources_with_options_async(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def tag_resources(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        return self.tag_resources_with_options(request, runtime)

    async def tag_resources_async(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.tag_resources_with_options_async(request, runtime)

    def test_model_provider_connection_with_options(
        self,
        request: main_models.TestModelProviderConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestModelProviderConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestModelProviderConnection',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestModelProviderConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def test_model_provider_connection_with_options_async(
        self,
        request: main_models.TestModelProviderConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestModelProviderConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestModelProviderConnection',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestModelProviderConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def test_model_provider_connection(
        self,
        request: main_models.TestModelProviderConnectionRequest,
    ) -> main_models.TestModelProviderConnectionResponse:
        runtime = RuntimeOptions()
        return self.test_model_provider_connection_with_options(request, runtime)

    async def test_model_provider_connection_async(
        self,
        request: main_models.TestModelProviderConnectionRequest,
    ) -> main_models.TestModelProviderConnectionResponse:
        runtime = RuntimeOptions()
        return await self.test_model_provider_connection_with_options_async(request, runtime)

    def unassign_wuying_server_private_addresses_with_options(
        self,
        request: main_models.UnassignWuyingServerPrivateAddressesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnassignWuyingServerPrivateAddressesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.private_ip_addresses):
            body['PrivateIpAddresses'] = request.private_ip_addresses
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UnassignWuyingServerPrivateAddresses',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnassignWuyingServerPrivateAddressesResponse(),
            self.call_api(params, req, runtime)
        )

    async def unassign_wuying_server_private_addresses_with_options_async(
        self,
        request: main_models.UnassignWuyingServerPrivateAddressesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnassignWuyingServerPrivateAddressesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.private_ip_addresses):
            body['PrivateIpAddresses'] = request.private_ip_addresses
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UnassignWuyingServerPrivateAddresses',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnassignWuyingServerPrivateAddressesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def unassign_wuying_server_private_addresses(
        self,
        request: main_models.UnassignWuyingServerPrivateAddressesRequest,
    ) -> main_models.UnassignWuyingServerPrivateAddressesResponse:
        runtime = RuntimeOptions()
        return self.unassign_wuying_server_private_addresses_with_options(request, runtime)

    async def unassign_wuying_server_private_addresses_async(
        self,
        request: main_models.UnassignWuyingServerPrivateAddressesRequest,
    ) -> main_models.UnassignWuyingServerPrivateAddressesResponse:
        runtime = RuntimeOptions()
        return await self.unassign_wuying_server_private_addresses_with_options_async(request, runtime)

    def unbind_with_options(
        self,
        request: main_models.UnbindRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnbindResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_id):
            body['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.end_user_id):
            body['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Unbind',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindResponse(),
            self.call_api(params, req, runtime)
        )

    async def unbind_with_options_async(
        self,
        request: main_models.UnbindRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnbindResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_instance_group_id):
            body['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.app_instance_id):
            body['AppInstanceId'] = request.app_instance_id
        if not DaraCore.is_null(request.app_instance_persistent_id):
            body['AppInstancePersistentId'] = request.app_instance_persistent_id
        if not DaraCore.is_null(request.end_user_id):
            body['EndUserId'] = request.end_user_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Unbind',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def unbind(
        self,
        request: main_models.UnbindRequest,
    ) -> main_models.UnbindResponse:
        runtime = RuntimeOptions()
        return self.unbind_with_options(request, runtime)

    async def unbind_async(
        self,
        request: main_models.UnbindRequest,
    ) -> main_models.UnbindResponse:
        runtime = RuntimeOptions()
        return await self.unbind_with_options_async(request, runtime)

    def unbind_app_with_options(
        self,
        request: main_models.UnbindAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnbindAppResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.app_id_list):
            body_flat['AppIdList'] = request.app_id_list
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UnbindApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def unbind_app_with_options_async(
        self,
        request: main_models.UnbindAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnbindAppResponse:
        request.validate()
        body = {}
        body_flat = {}
        if not DaraCore.is_null(request.app_id_list):
            body_flat['AppIdList'] = request.app_id_list
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UnbindApp',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def unbind_app(
        self,
        request: main_models.UnbindAppRequest,
    ) -> main_models.UnbindAppResponse:
        runtime = RuntimeOptions()
        return self.unbind_app_with_options(request, runtime)

    async def unbind_app_async(
        self,
        request: main_models.UnbindAppRequest,
    ) -> main_models.UnbindAppResponse:
        runtime = RuntimeOptions()
        return await self.unbind_app_with_options_async(request, runtime)

    def untag_cloud_resources_with_options(
        self,
        request: main_models.UntagCloudResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagCloudResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_ids):
            body['ResourceIds'] = request.resource_ids
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_keys):
            body['TagKeys'] = request.tag_keys
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UntagCloudResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagCloudResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def untag_cloud_resources_with_options_async(
        self,
        request: main_models.UntagCloudResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagCloudResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_ids):
            body['ResourceIds'] = request.resource_ids
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_keys):
            body['TagKeys'] = request.tag_keys
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UntagCloudResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagCloudResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def untag_cloud_resources(
        self,
        request: main_models.UntagCloudResourcesRequest,
    ) -> main_models.UntagCloudResourcesResponse:
        runtime = RuntimeOptions()
        return self.untag_cloud_resources_with_options(request, runtime)

    async def untag_cloud_resources_async(
        self,
        request: main_models.UntagCloudResourcesRequest,
    ) -> main_models.UntagCloudResourcesResponse:
        runtime = RuntimeOptions()
        return await self.untag_cloud_resources_with_options_async(request, runtime)

    def untag_resources_with_options(
        self,
        request: main_models.UntagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.all):
            body['All'] = request.all
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key):
            body['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def untag_resources_with_options_async(
        self,
        request: main_models.UntagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.all):
            body['All'] = request.all
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key):
            body['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def untag_resources(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        return self.untag_resources_with_options(request, runtime)

    async def untag_resources_async(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.untag_resources_with_options_async(request, runtime)

    def update_adaptor_with_options(
        self,
        tmp_req: main_models.UpdateAdaptorRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAdaptorResponse:
        tmp_req.validate()
        request = main_models.UpdateAdaptorShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.user_config):
            request.user_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_config, 'UserConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.adaptor_id):
            body['AdaptorId'] = request.adaptor_id
        if not DaraCore.is_null(request.app_script):
            body['AppScript'] = request.app_script
        if not DaraCore.is_null(request.execute_file_address):
            body['ExecuteFileAddress'] = request.execute_file_address
        if not DaraCore.is_null(request.optimize_param):
            body['OptimizeParam'] = request.optimize_param
        if not DaraCore.is_null(request.silence_param):
            body['SilenceParam'] = request.silence_param
        if not DaraCore.is_null(request.user_config_shrink):
            body['UserConfig'] = request.user_config_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAdaptor',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAdaptorResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_adaptor_with_options_async(
        self,
        tmp_req: main_models.UpdateAdaptorRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAdaptorResponse:
        tmp_req.validate()
        request = main_models.UpdateAdaptorShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.user_config):
            request.user_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.user_config, 'UserConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.adaptor_id):
            body['AdaptorId'] = request.adaptor_id
        if not DaraCore.is_null(request.app_script):
            body['AppScript'] = request.app_script
        if not DaraCore.is_null(request.execute_file_address):
            body['ExecuteFileAddress'] = request.execute_file_address
        if not DaraCore.is_null(request.optimize_param):
            body['OptimizeParam'] = request.optimize_param
        if not DaraCore.is_null(request.silence_param):
            body['SilenceParam'] = request.silence_param
        if not DaraCore.is_null(request.user_config_shrink):
            body['UserConfig'] = request.user_config_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAdaptor',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAdaptorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_adaptor(
        self,
        request: main_models.UpdateAdaptorRequest,
    ) -> main_models.UpdateAdaptorResponse:
        runtime = RuntimeOptions()
        return self.update_adaptor_with_options(request, runtime)

    async def update_adaptor_async(
        self,
        request: main_models.UpdateAdaptorRequest,
    ) -> main_models.UpdateAdaptorResponse:
        runtime = RuntimeOptions()
        return await self.update_adaptor_with_options_async(request, runtime)

    def update_app_instance_group_image_with_options(
        self,
        request: main_models.UpdateAppInstanceGroupImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAppInstanceGroupImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_center_image_id):
            query['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAppInstanceGroupImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAppInstanceGroupImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_app_instance_group_image_with_options_async(
        self,
        request: main_models.UpdateAppInstanceGroupImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAppInstanceGroupImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_center_image_id):
            query['AppCenterImageId'] = request.app_center_image_id
        if not DaraCore.is_null(request.app_instance_group_id):
            query['AppInstanceGroupId'] = request.app_instance_group_id
        if not DaraCore.is_null(request.biz_region_id):
            query['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAppInstanceGroupImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAppInstanceGroupImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_app_instance_group_image(
        self,
        request: main_models.UpdateAppInstanceGroupImageRequest,
    ) -> main_models.UpdateAppInstanceGroupImageResponse:
        runtime = RuntimeOptions()
        return self.update_app_instance_group_image_with_options(request, runtime)

    async def update_app_instance_group_image_async(
        self,
        request: main_models.UpdateAppInstanceGroupImageRequest,
    ) -> main_models.UpdateAppInstanceGroupImageResponse:
        runtime = RuntimeOptions()
        return await self.update_app_instance_group_image_with_options_async(request, runtime)

    def update_image_with_options(
        self,
        request: main_models.UpdateImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.adaptor_id_list):
            body['AdaptorIdList'] = request.adaptor_id_list
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.distro):
            body['Distro'] = request.distro
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.language):
            body['Language'] = request.language
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        if not DaraCore.is_null(request.version_name):
            body['VersionName'] = request.version_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_image_with_options_async(
        self,
        request: main_models.UpdateImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.adaptor_id_list):
            body['AdaptorIdList'] = request.adaptor_id_list
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.distro):
            body['Distro'] = request.distro
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.image_name):
            body['ImageName'] = request.image_name
        if not DaraCore.is_null(request.language):
            body['Language'] = request.language
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        if not DaraCore.is_null(request.version_name):
            body['VersionName'] = request.version_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_image(
        self,
        request: main_models.UpdateImageRequest,
    ) -> main_models.UpdateImageResponse:
        runtime = RuntimeOptions()
        return self.update_image_with_options(request, runtime)

    async def update_image_async(
        self,
        request: main_models.UpdateImageRequest,
    ) -> main_models.UpdateImageResponse:
        runtime = RuntimeOptions()
        return await self.update_image_with_options_async(request, runtime)

    def update_image_task_with_options(
        self,
        request: main_models.UpdateImageTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_step):
            body['TaskStep'] = request.task_step
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImageTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_image_task_with_options_async(
        self,
        request: main_models.UpdateImageTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.biz_region_id):
            body['BizRegionId'] = request.biz_region_id
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        if not DaraCore.is_null(request.task_step):
            body['TaskStep'] = request.task_step
        if not DaraCore.is_null(request.task_type):
            body['TaskType'] = request.task_type
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImageTask',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_image_task(
        self,
        request: main_models.UpdateImageTaskRequest,
    ) -> main_models.UpdateImageTaskResponse:
        runtime = RuntimeOptions()
        return self.update_image_task_with_options(request, runtime)

    async def update_image_task_async(
        self,
        request: main_models.UpdateImageTaskRequest,
    ) -> main_models.UpdateImageTaskResponse:
        runtime = RuntimeOptions()
        return await self.update_image_task_with_options_async(request, runtime)

    def update_model_provider_template_with_options(
        self,
        tmp_req: main_models.UpdateModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateModelProviderTemplateResponse:
        tmp_req.validate()
        request = main_models.UpdateModelProviderTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config):
            request.config_shrink = Utils.array_to_string_with_specified_style(tmp_req.config, 'Config', 'json')
        query = {}
        if not DaraCore.is_null(request.config_shrink):
            query['Config'] = request.config_shrink
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.enable_wuying_proxy):
            body['EnableWuyingProxy'] = request.enable_wuying_proxy
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.provider_template_id):
            body['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateModelProviderTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_model_provider_template_with_options_async(
        self,
        tmp_req: main_models.UpdateModelProviderTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateModelProviderTemplateResponse:
        tmp_req.validate()
        request = main_models.UpdateModelProviderTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config):
            request.config_shrink = Utils.array_to_string_with_specified_style(tmp_req.config, 'Config', 'json')
        query = {}
        if not DaraCore.is_null(request.config_shrink):
            query['Config'] = request.config_shrink
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.enable_wuying_proxy):
            body['EnableWuyingProxy'] = request.enable_wuying_proxy
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.provider_template_id):
            body['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateModelProviderTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateModelProviderTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_model_provider_template(
        self,
        request: main_models.UpdateModelProviderTemplateRequest,
    ) -> main_models.UpdateModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return self.update_model_provider_template_with_options(request, runtime)

    async def update_model_provider_template_async(
        self,
        request: main_models.UpdateModelProviderTemplateRequest,
    ) -> main_models.UpdateModelProviderTemplateResponse:
        runtime = RuntimeOptions()
        return await self.update_model_provider_template_with_options_async(request, runtime)

    def update_model_template_with_options(
        self,
        request: main_models.UpdateModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.ref_scope):
            query['RefScope'] = request.ref_scope
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateModelTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_model_template_with_options_async(
        self,
        request: main_models.UpdateModelTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateModelTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.model_template_id):
            query['ModelTemplateId'] = request.model_template_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.ref_scope):
            query['RefScope'] = request.ref_scope
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateModelTemplate',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateModelTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_model_template(
        self,
        request: main_models.UpdateModelTemplateRequest,
    ) -> main_models.UpdateModelTemplateResponse:
        runtime = RuntimeOptions()
        return self.update_model_template_with_options(request, runtime)

    async def update_model_template_async(
        self,
        request: main_models.UpdateModelTemplateRequest,
    ) -> main_models.UpdateModelTemplateResponse:
        runtime = RuntimeOptions()
        return await self.update_model_template_with_options_async(request, runtime)

    def update_wuying_server_image_with_options(
        self,
        request: main_models.UpdateWuyingServerImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWuyingServerImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWuyingServerImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWuyingServerImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_wuying_server_image_with_options_async(
        self,
        request: main_models.UpdateWuyingServerImageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWuyingServerImageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.image_id):
            body['ImageId'] = request.image_id
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        if not DaraCore.is_null(request.wuying_server_id):
            body['WuyingServerId'] = request.wuying_server_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWuyingServerImage',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWuyingServerImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_wuying_server_image(
        self,
        request: main_models.UpdateWuyingServerImageRequest,
    ) -> main_models.UpdateWuyingServerImageResponse:
        runtime = RuntimeOptions()
        return self.update_wuying_server_image_with_options(request, runtime)

    async def update_wuying_server_image_async(
        self,
        request: main_models.UpdateWuyingServerImageRequest,
    ) -> main_models.UpdateWuyingServerImageResponse:
        runtime = RuntimeOptions()
        return await self.update_wuying_server_image_with_options_async(request, runtime)

    def validate_llm_template_config_with_options(
        self,
        request: main_models.ValidateLlmTemplateConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ValidateLlmTemplateConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ValidateLlmTemplateConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ValidateLlmTemplateConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def validate_llm_template_config_with_options_async(
        self,
        request: main_models.ValidateLlmTemplateConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ValidateLlmTemplateConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.provider_template_id):
            query['ProviderTemplateId'] = request.provider_template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ValidateLlmTemplateConfig',
            version = '2021-09-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ValidateLlmTemplateConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def validate_llm_template_config(
        self,
        request: main_models.ValidateLlmTemplateConfigRequest,
    ) -> main_models.ValidateLlmTemplateConfigResponse:
        runtime = RuntimeOptions()
        return self.validate_llm_template_config_with_options(request, runtime)

    async def validate_llm_template_config_async(
        self,
        request: main_models.ValidateLlmTemplateConfigRequest,
    ) -> main_models.ValidateLlmTemplateConfigResponse:
        runtime = RuntimeOptions()
        return await self.validate_llm_template_config_with_options_async(request, runtime)
