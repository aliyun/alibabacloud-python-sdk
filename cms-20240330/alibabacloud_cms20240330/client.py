# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_cms20240330 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.runtime import RuntimeOptions
from darabonba.url import Url as DaraURL

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'Cms'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'cn-beijing': 'metrics.cn-beijing.aliyuncs.com',
            'cn-zhengzhou-jva': 'metrics.cn-zhengzhou-jva.aliyuncs.com',
            'cn-heyuan': 'metrics.cn-heyuan.aliyuncs.com',
            'cn-zhangjiakou': 'metrics.cn-zhangjiakou.aliyuncs.com',
            'ap-northeast-2': 'metrics.ap-northeast-2.aliyuncs.com',
            'ap-northeast-1': 'metrics.ap-northeast-1.aliyuncs.com',
            'ap-southeast-1': 'metrics.ap-southeast-1.aliyuncs.com',
            'ap-southeast-2': 'metrics.ap-southeast-2.aliyuncs.com',
            'ap-southeast-3': 'metrics.ap-southeast-3.aliyuncs.com',
            'ap-southeast-5': 'metrics.ap-southeast-5.aliyuncs.com',
            'ap-southeast-6': 'metrics.ap-southeast-6.aliyuncs.com',
            'ap-southeast-7': 'metrics.ap-southeast-7.aliyuncs.com',
            'ap-southeast-8': 'metrics.ap-southeast-8.aliyuncs.com',
            'cn-zhongwei': 'metrics.cn-zhongwei.aliyuncs.com',
            'cn-wulanchabu': 'metrics.cn-wulanchabu.aliyuncs.com',
            'cn-qingdao': 'metrics.cn-qingdao.aliyuncs.com',
            'cn-wuhan-lr': 'metrics.cn-wuhan-lr.aliyuncs.com',
            'cn-shanghai': 'metrics.cn-shanghai.aliyuncs.com',
            'cn-hongkong': 'metrics.cn-hongkong.aliyuncs.com',
            'cn-shenzhen': 'metrics.cn-shenzhen.aliyuncs.com',
            'cn-nanjing': 'metrics.cn-nanjing.aliyuncs.com',
            'cn-fuzhou': 'metrics.cn-fuzhou.aliyuncs.com',
            'cn-chengdu': 'metrics.cn-chengdu.aliyuncs.com',
            'cn-guangzhou': 'metrics.cn-guangzhou.aliyuncs.com',
            'cn-huhehaote': 'metrics.cn-huhehaote.aliyuncs.com',
            'cn-hangzhou': 'metrics.cn-hangzhou.aliyuncs.com',
            'us-southeast-1': 'metrics.us-southeast-1.aliyuncs.com',
            'eu-west-1': 'metrics.eu-west-1.aliyuncs.com',
            'eu-west-2': 'metrics.eu-west-2.aliyuncs.com',
            'eu-west-3': 'metrics.eu-west-3.aliyuncs.com',
            'eu-central-1': 'metrics.eu-central-1.aliyuncs.com',
            'us-east-1': 'metrics.us-east-1.aliyuncs.com',
            'sa-east-1': 'metrics.sa-east-1.aliyuncs.com',
            'us-west-1': 'metrics.us-west-1.aliyuncs.com',
            'na-south-1': 'metrics.na-south-1.aliyuncs.com',
            'me-east-1': 'metrics.me-east-1.aliyuncs.com',
            'ap-south-1': 'metrics.ap-south-1.aliyuncs.com',
            'me-central-1': 'metrics.me-central-1.aliyuncs.com',
            'cn-hangzhou-finance': 'metrics.cn-hangzhou-finance.aliyuncs.com',
            'cn-shenzhen-finance-1': 'metrics.cn-shenzhen-finance-1.aliyuncs.com',
            'cn-beijing-finance-1': 'metrics.cn-beijing-finance-1.aliyuncs.com',
            'cn-shanghai-finance-1': 'metrics.cn-shanghai-finance-1.aliyuncs.com',
            'cn-wulanchabu-gic-1': 'metrics.cn-wulanchabu-gic-1.aliyuncs.com',
            'cn-heyuan-acdr-1': 'metrics.cn-heyuan-acdr-1.aliyuncs.com',
            'cn-north-2-gov-1': 'metrics.cn-north-2-gov-1.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('cms', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def active_contact_channel_with_options(
        self,
        request: main_models.ActiveContactChannelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ActiveContactChannelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code):
            query['code'] = request.code
        if not DaraCore.is_null(request.site):
            query['site'] = request.site
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ActiveContactChannel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contacts/action/activate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ActiveContactChannelResponse(),
            self.call_api(params, req, runtime)
        )

    async def active_contact_channel_with_options_async(
        self,
        request: main_models.ActiveContactChannelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ActiveContactChannelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code):
            query['code'] = request.code
        if not DaraCore.is_null(request.site):
            query['site'] = request.site
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ActiveContactChannel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contacts/action/activate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ActiveContactChannelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def active_contact_channel(
        self,
        request: main_models.ActiveContactChannelRequest,
    ) -> main_models.ActiveContactChannelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.active_contact_channel_with_options(request, headers, runtime)

    async def active_contact_channel_async(
        self,
        request: main_models.ActiveContactChannelRequest,
    ) -> main_models.ActiveContactChannelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.active_contact_channel_with_options_async(request, headers, runtime)

    def add_contexts_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.AddContextsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddContextsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.items):
            body['items'] = request.items
        if not DaraCore.is_null(request.memory_type):
            body['memoryType'] = request.memory_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddContexts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddContextsResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_contexts_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.AddContextsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddContextsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.items):
            body['items'] = request.items
        if not DaraCore.is_null(request.memory_type):
            body['memoryType'] = request.memory_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddContexts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddContextsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_contexts(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.AddContextsRequest,
    ) -> main_models.AddContextsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_contexts_with_options(workspace, context_store_name, request, headers, runtime)

    async def add_contexts_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.AddContextsRequest,
    ) -> main_models.AddContextsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_contexts_with_options_async(workspace, context_store_name, request, headers, runtime)

    def add_memories_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.AddMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddMemoriesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.async_mode):
            body['asyncMode'] = request.async_mode
        if not DaraCore.is_null(request.custom_instructions):
            body['customInstructions'] = request.custom_instructions
        if not DaraCore.is_null(request.infer):
            body['infer'] = request.infer
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.metadata):
            body['metadata'] = request.metadata
        if not DaraCore.is_null(request.run_id):
            body['runId'] = request.run_id
        if not DaraCore.is_null(request.timestamp):
            body['timestamp'] = request.timestamp
        if not DaraCore.is_null(request.user_id):
            body['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddMemoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_memories_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.AddMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddMemoriesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.async_mode):
            body['asyncMode'] = request.async_mode
        if not DaraCore.is_null(request.custom_instructions):
            body['customInstructions'] = request.custom_instructions
        if not DaraCore.is_null(request.infer):
            body['infer'] = request.infer
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.metadata):
            body['metadata'] = request.metadata
        if not DaraCore.is_null(request.run_id):
            body['runId'] = request.run_id
        if not DaraCore.is_null(request.timestamp):
            body['timestamp'] = request.timestamp
        if not DaraCore.is_null(request.user_id):
            body['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddMemoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_memories(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.AddMemoriesRequest,
    ) -> main_models.AddMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_memories_with_options(workspace, memory_store_name, request, headers, runtime)

    async def add_memories_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.AddMemoriesRequest,
    ) -> main_models.AddMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_memories_with_options_async(workspace, memory_store_name, request, headers, runtime)

    def change_resource_group_with_options(
        self,
        request: main_models.ChangeResourceGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ChangeResourceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            body['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['resourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/resourcegroup',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeResourceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def change_resource_group_with_options_async(
        self,
        request: main_models.ChangeResourceGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ChangeResourceGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            body['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['resourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/resourcegroup',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeResourceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def change_resource_group(
        self,
        request: main_models.ChangeResourceGroupRequest,
    ) -> main_models.ChangeResourceGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.change_resource_group_with_options(request, headers, runtime)

    async def change_resource_group_async(
        self,
        request: main_models.ChangeResourceGroupRequest,
    ) -> main_models.ChangeResourceGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.change_resource_group_with_options_async(request, headers, runtime)

    def count_alert_histories_by_fields_with_options(
        self,
        tmp_req: main_models.CountAlertHistoriesByFieldsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CountAlertHistoriesByFieldsResponse:
        tmp_req.validate()
        request = main_models.CountAlertHistoriesByFieldsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.field_list):
            request.field_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.field_list, 'fieldList', 'json')
        if not DaraCore.is_null(tmp_req.label_filter):
            request.label_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_filter, 'labelFilter', 'json')
        if not DaraCore.is_null(tmp_req.notification_filter):
            request.notification_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.notification_filter, 'notificationFilter', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_rule_id):
            query['alertRuleId'] = request.alert_rule_id
        if not DaraCore.is_null(request.biz_source):
            query['bizSource'] = request.biz_source
        if not DaraCore.is_null(request.display_name_key_word):
            query['displayNameKeyWord'] = request.display_name_key_word
        if not DaraCore.is_null(request.field_list_shrink):
            query['fieldList'] = request.field_list_shrink
        if not DaraCore.is_null(request.instance_key):
            query['instanceKey'] = request.instance_key
        if not DaraCore.is_null(request.label_filter_shrink):
            query['labelFilter'] = request.label_filter_shrink
        if not DaraCore.is_null(request.latest_level):
            query['latestLevel'] = request.latest_level
        if not DaraCore.is_null(request.max_level):
            query['maxLevel'] = request.max_level
        if not DaraCore.is_null(request.notification_filter_shrink):
            query['notificationFilter'] = request.notification_filter_shrink
        if not DaraCore.is_null(request.observe_resource_global_scope):
            query['observeResourceGlobalScope'] = request.observe_resource_global_scope
        if not DaraCore.is_null(request.observe_resource_instance_id):
            query['observeResourceInstanceId'] = request.observe_resource_instance_id
        if not DaraCore.is_null(request.observe_resource_type):
            query['observeResourceType'] = request.observe_resource_type
        if not DaraCore.is_null(request.start_time_from):
            query['startTimeFrom'] = request.start_time_from
        if not DaraCore.is_null(request.start_time_to):
            query['startTimeTo'] = request.start_time_to
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CountAlertHistoriesByFields',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertHistories/countByFields',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CountAlertHistoriesByFieldsResponse(),
            self.call_api(params, req, runtime)
        )

    async def count_alert_histories_by_fields_with_options_async(
        self,
        tmp_req: main_models.CountAlertHistoriesByFieldsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CountAlertHistoriesByFieldsResponse:
        tmp_req.validate()
        request = main_models.CountAlertHistoriesByFieldsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.field_list):
            request.field_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.field_list, 'fieldList', 'json')
        if not DaraCore.is_null(tmp_req.label_filter):
            request.label_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_filter, 'labelFilter', 'json')
        if not DaraCore.is_null(tmp_req.notification_filter):
            request.notification_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.notification_filter, 'notificationFilter', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_rule_id):
            query['alertRuleId'] = request.alert_rule_id
        if not DaraCore.is_null(request.biz_source):
            query['bizSource'] = request.biz_source
        if not DaraCore.is_null(request.display_name_key_word):
            query['displayNameKeyWord'] = request.display_name_key_word
        if not DaraCore.is_null(request.field_list_shrink):
            query['fieldList'] = request.field_list_shrink
        if not DaraCore.is_null(request.instance_key):
            query['instanceKey'] = request.instance_key
        if not DaraCore.is_null(request.label_filter_shrink):
            query['labelFilter'] = request.label_filter_shrink
        if not DaraCore.is_null(request.latest_level):
            query['latestLevel'] = request.latest_level
        if not DaraCore.is_null(request.max_level):
            query['maxLevel'] = request.max_level
        if not DaraCore.is_null(request.notification_filter_shrink):
            query['notificationFilter'] = request.notification_filter_shrink
        if not DaraCore.is_null(request.observe_resource_global_scope):
            query['observeResourceGlobalScope'] = request.observe_resource_global_scope
        if not DaraCore.is_null(request.observe_resource_instance_id):
            query['observeResourceInstanceId'] = request.observe_resource_instance_id
        if not DaraCore.is_null(request.observe_resource_type):
            query['observeResourceType'] = request.observe_resource_type
        if not DaraCore.is_null(request.start_time_from):
            query['startTimeFrom'] = request.start_time_from
        if not DaraCore.is_null(request.start_time_to):
            query['startTimeTo'] = request.start_time_to
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CountAlertHistoriesByFields',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertHistories/countByFields',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CountAlertHistoriesByFieldsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def count_alert_histories_by_fields(
        self,
        request: main_models.CountAlertHistoriesByFieldsRequest,
    ) -> main_models.CountAlertHistoriesByFieldsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.count_alert_histories_by_fields_with_options(request, headers, runtime)

    async def count_alert_histories_by_fields_async(
        self,
        request: main_models.CountAlertHistoriesByFieldsRequest,
    ) -> main_models.CountAlertHistoriesByFieldsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.count_alert_histories_by_fields_with_options_async(request, headers, runtime)

    def create_addon_release_with_options(
        self,
        policy_id: str,
        request: main_models.CreateAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAddonReleaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.addon_name):
            body['addonName'] = request.addon_name
        if not DaraCore.is_null(request.aliyun_lang):
            body['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.api_version):
            body['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.entity_rules):
            body['entityRules'] = request.entity_rules
        if not DaraCore.is_null(request.env_type):
            body['envType'] = request.env_type
        if not DaraCore.is_null(request.parent_addon_release_id):
            body['parentAddonReleaseId'] = request.parent_addon_release_id
        if not DaraCore.is_null(request.release_name):
            body['releaseName'] = request.release_name
        if not DaraCore.is_null(request.values):
            body['values'] = request.values
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAddonReleaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_addon_release_with_options_async(
        self,
        policy_id: str,
        request: main_models.CreateAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAddonReleaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.addon_name):
            body['addonName'] = request.addon_name
        if not DaraCore.is_null(request.aliyun_lang):
            body['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.api_version):
            body['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.entity_rules):
            body['entityRules'] = request.entity_rules
        if not DaraCore.is_null(request.env_type):
            body['envType'] = request.env_type
        if not DaraCore.is_null(request.parent_addon_release_id):
            body['parentAddonReleaseId'] = request.parent_addon_release_id
        if not DaraCore.is_null(request.release_name):
            body['releaseName'] = request.release_name
        if not DaraCore.is_null(request.values):
            body['values'] = request.values
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAddonReleaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_addon_release(
        self,
        policy_id: str,
        request: main_models.CreateAddonReleaseRequest,
    ) -> main_models.CreateAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_addon_release_with_options(policy_id, request, headers, runtime)

    async def create_addon_release_async(
        self,
        policy_id: str,
        request: main_models.CreateAddonReleaseRequest,
    ) -> main_models.CreateAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_addon_release_with_options_async(policy_id, request, headers, runtime)

    def create_agg_task_group_with_options(
        self,
        instance_id: str,
        request: main_models.CreateAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAggTaskGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.override_if_exists):
            query['overrideIfExists'] = request.override_if_exists
        body = {}
        if not DaraCore.is_null(request.agg_task_group_config):
            body['aggTaskGroupConfig'] = request.agg_task_group_config
        if not DaraCore.is_null(request.agg_task_group_config_type):
            body['aggTaskGroupConfigType'] = request.agg_task_group_config_type
        if not DaraCore.is_null(request.agg_task_group_name):
            body['aggTaskGroupName'] = request.agg_task_group_name
        if not DaraCore.is_null(request.cron_expr):
            body['cronExpr'] = request.cron_expr
        if not DaraCore.is_null(request.delay):
            body['delay'] = request.delay
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.max_retries):
            body['maxRetries'] = request.max_retries
        if not DaraCore.is_null(request.max_run_time_in_seconds):
            body['maxRunTimeInSeconds'] = request.max_run_time_in_seconds
        if not DaraCore.is_null(request.precheck_string):
            body['precheckString'] = request.precheck_string
        if not DaraCore.is_null(request.schedule_mode):
            body['scheduleMode'] = request.schedule_mode
        if not DaraCore.is_null(request.schedule_time_expr):
            body['scheduleTimeExpr'] = request.schedule_time_expr
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.target_prometheus_id):
            body['targetPrometheusId'] = request.target_prometheus_id
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAggTaskGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_agg_task_group_with_options_async(
        self,
        instance_id: str,
        request: main_models.CreateAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAggTaskGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.override_if_exists):
            query['overrideIfExists'] = request.override_if_exists
        body = {}
        if not DaraCore.is_null(request.agg_task_group_config):
            body['aggTaskGroupConfig'] = request.agg_task_group_config
        if not DaraCore.is_null(request.agg_task_group_config_type):
            body['aggTaskGroupConfigType'] = request.agg_task_group_config_type
        if not DaraCore.is_null(request.agg_task_group_name):
            body['aggTaskGroupName'] = request.agg_task_group_name
        if not DaraCore.is_null(request.cron_expr):
            body['cronExpr'] = request.cron_expr
        if not DaraCore.is_null(request.delay):
            body['delay'] = request.delay
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.max_retries):
            body['maxRetries'] = request.max_retries
        if not DaraCore.is_null(request.max_run_time_in_seconds):
            body['maxRunTimeInSeconds'] = request.max_run_time_in_seconds
        if not DaraCore.is_null(request.precheck_string):
            body['precheckString'] = request.precheck_string
        if not DaraCore.is_null(request.schedule_mode):
            body['scheduleMode'] = request.schedule_mode
        if not DaraCore.is_null(request.schedule_time_expr):
            body['scheduleTimeExpr'] = request.schedule_time_expr
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.target_prometheus_id):
            body['targetPrometheusId'] = request.target_prometheus_id
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAggTaskGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_agg_task_group(
        self,
        instance_id: str,
        request: main_models.CreateAggTaskGroupRequest,
    ) -> main_models.CreateAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_agg_task_group_with_options(instance_id, request, headers, runtime)

    async def create_agg_task_group_async(
        self,
        instance_id: str,
        request: main_models.CreateAggTaskGroupRequest,
    ) -> main_models.CreateAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_agg_task_group_with_options_async(instance_id, request, headers, runtime)

    def create_alert_action_with_options(
        self,
        request: main_models.CreateAlertActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertActionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_action_id):
            body['alertActionId'] = request.alert_action_id
        if not DaraCore.is_null(request.alert_action_name):
            body['alertActionName'] = request.alert_action_name
        if not DaraCore.is_null(request.eb_param):
            body['ebParam'] = request.eb_param
        if not DaraCore.is_null(request.ess_param):
            body['essParam'] = request.ess_param
        if not DaraCore.is_null(request.fc_3param):
            body['fc3Param'] = request.fc_3param
        if not DaraCore.is_null(request.fc_param):
            body['fcParam'] = request.fc_param
        if not DaraCore.is_null(request.mns_param):
            body['mnsParam'] = request.mns_param
        if not DaraCore.is_null(request.pager_duty_param):
            body['pagerDutyParam'] = request.pager_duty_param
        if not DaraCore.is_null(request.sls_param):
            body['slsParam'] = request.sls_param
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.webhook_param):
            body['webhookParam'] = request.webhook_param
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertAction',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertAction',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertActionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_alert_action_with_options_async(
        self,
        request: main_models.CreateAlertActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertActionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_action_id):
            body['alertActionId'] = request.alert_action_id
        if not DaraCore.is_null(request.alert_action_name):
            body['alertActionName'] = request.alert_action_name
        if not DaraCore.is_null(request.eb_param):
            body['ebParam'] = request.eb_param
        if not DaraCore.is_null(request.ess_param):
            body['essParam'] = request.ess_param
        if not DaraCore.is_null(request.fc_3param):
            body['fc3Param'] = request.fc_3param
        if not DaraCore.is_null(request.fc_param):
            body['fcParam'] = request.fc_param
        if not DaraCore.is_null(request.mns_param):
            body['mnsParam'] = request.mns_param
        if not DaraCore.is_null(request.pager_duty_param):
            body['pagerDutyParam'] = request.pager_duty_param
        if not DaraCore.is_null(request.sls_param):
            body['slsParam'] = request.sls_param
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.webhook_param):
            body['webhookParam'] = request.webhook_param
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertAction',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertAction',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertActionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_alert_action(
        self,
        request: main_models.CreateAlertActionRequest,
    ) -> main_models.CreateAlertActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_alert_action_with_options(request, headers, runtime)

    async def create_alert_action_async(
        self,
        request: main_models.CreateAlertActionRequest,
    ) -> main_models.CreateAlertActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_alert_action_with_options_async(request, headers, runtime)

    def create_alert_event_integration_policy_with_options(
        self,
        request: main_models.CreateAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertEventIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_alert_event_integration_policy_with_options_async(
        self,
        request: main_models.CreateAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertEventIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_alert_event_integration_policy(
        self,
        request: main_models.CreateAlertEventIntegrationPolicyRequest,
    ) -> main_models.CreateAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_alert_event_integration_policy_with_options(request, headers, runtime)

    async def create_alert_event_integration_policy_async(
        self,
        request: main_models.CreateAlertEventIntegrationPolicyRequest,
    ) -> main_models.CreateAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_alert_event_integration_policy_with_options_async(request, headers, runtime)

    def create_alert_notify_template_with_options(
        self,
        request: main_models.CreateAlertNotifyTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertNotifyTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_notify_template_id):
            body['alertNotifyTemplateId'] = request.alert_notify_template_id
        if not DaraCore.is_null(request.alert_notify_template_name):
            body['alertNotifyTemplateName'] = request.alert_notify_template_name
        if not DaraCore.is_null(request.program_lang):
            body['programLang'] = request.program_lang
        if not DaraCore.is_null(request.templates):
            body['templates'] = request.templates
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertNotifyTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertNotifyTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_alert_notify_template_with_options_async(
        self,
        request: main_models.CreateAlertNotifyTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertNotifyTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_notify_template_id):
            body['alertNotifyTemplateId'] = request.alert_notify_template_id
        if not DaraCore.is_null(request.alert_notify_template_name):
            body['alertNotifyTemplateName'] = request.alert_notify_template_name
        if not DaraCore.is_null(request.program_lang):
            body['programLang'] = request.program_lang
        if not DaraCore.is_null(request.templates):
            body['templates'] = request.templates
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertNotifyTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertNotifyTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_alert_notify_template(
        self,
        request: main_models.CreateAlertNotifyTemplateRequest,
    ) -> main_models.CreateAlertNotifyTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_alert_notify_template_with_options(request, headers, runtime)

    async def create_alert_notify_template_async(
        self,
        request: main_models.CreateAlertNotifyTemplateRequest,
    ) -> main_models.CreateAlertNotifyTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_alert_notify_template_with_options_async(request, headers, runtime)

    def create_alert_robot_with_options(
        self,
        request: main_models.CreateAlertRobotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertRobotResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.robot_id):
            body['robotId'] = request.robot_id
        if not DaraCore.is_null(request.robot_sign_key):
            body['robotSignKey'] = request.robot_sign_key
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertRobot',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robot',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertRobotResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_alert_robot_with_options_async(
        self,
        request: main_models.CreateAlertRobotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertRobotResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.robot_id):
            body['robotId'] = request.robot_id
        if not DaraCore.is_null(request.robot_sign_key):
            body['robotSignKey'] = request.robot_sign_key
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertRobot',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robot',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertRobotResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_alert_robot(
        self,
        request: main_models.CreateAlertRobotRequest,
    ) -> main_models.CreateAlertRobotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_alert_robot_with_options(request, headers, runtime)

    async def create_alert_robot_async(
        self,
        request: main_models.CreateAlertRobotRequest,
    ) -> main_models.CreateAlertRobotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_alert_robot_with_options_async(request, headers, runtime)

    def create_alert_webhook_with_options(
        self,
        request: main_models.CreateAlertWebhookRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertWebhookResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content_type):
            body['contentType'] = request.content_type
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        if not DaraCore.is_null(request.webhook_id):
            body['webhookId'] = request.webhook_id
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertWebhook',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhook',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertWebhookResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_alert_webhook_with_options_async(
        self,
        request: main_models.CreateAlertWebhookRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAlertWebhookResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content_type):
            body['contentType'] = request.content_type
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        if not DaraCore.is_null(request.webhook_id):
            body['webhookId'] = request.webhook_id
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAlertWebhook',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhook',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAlertWebhookResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_alert_webhook(
        self,
        request: main_models.CreateAlertWebhookRequest,
    ) -> main_models.CreateAlertWebhookResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_alert_webhook_with_options(request, headers, runtime)

    async def create_alert_webhook_async(
        self,
        request: main_models.CreateAlertWebhookRequest,
    ) -> main_models.CreateAlertWebhookResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_alert_webhook_with_options_async(request, headers, runtime)

    def create_biz_trace_with_options(
        self,
        request: main_models.CreateBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateBizTraceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.advanced_config):
            body['advancedConfig'] = request.advanced_config
        if not DaraCore.is_null(request.biz_trace_code):
            body['bizTraceCode'] = request.biz_trace_code
        if not DaraCore.is_null(request.biz_trace_name):
            body['bizTraceName'] = request.biz_trace_name
        if not DaraCore.is_null(request.rule_config):
            body['ruleConfig'] = request.rule_config
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateBizTraceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_biz_trace_with_options_async(
        self,
        request: main_models.CreateBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateBizTraceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.advanced_config):
            body['advancedConfig'] = request.advanced_config
        if not DaraCore.is_null(request.biz_trace_code):
            body['bizTraceCode'] = request.biz_trace_code
        if not DaraCore.is_null(request.biz_trace_name):
            body['bizTraceName'] = request.biz_trace_name
        if not DaraCore.is_null(request.rule_config):
            body['ruleConfig'] = request.rule_config
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateBizTraceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_biz_trace(
        self,
        request: main_models.CreateBizTraceRequest,
    ) -> main_models.CreateBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_biz_trace_with_options(request, headers, runtime)

    async def create_biz_trace_async(
        self,
        request: main_models.CreateBizTraceRequest,
    ) -> main_models.CreateBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_biz_trace_with_options_async(request, headers, runtime)

    def create_chat_with_sse(
        self,
        request: main_models.CreateChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> Generator[main_models.CreateChatResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.thread_id):
            body['threadId'] = request.thread_id
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateChat',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/chat',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi(params, req, runtime)
        for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.CreateChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def create_chat_with_sse_async(
        self,
        request: main_models.CreateChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.CreateChatResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.thread_id):
            body['threadId'] = request.thread_id
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateChat',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/chat',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi_async(params, req, runtime)
        async for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.CreateChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def create_chat_with_options(
        self,
        request: main_models.CreateChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.thread_id):
            body['threadId'] = request.thread_id
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateChat',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/chat',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateChatResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_chat_with_options_async(
        self,
        request: main_models.CreateChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.thread_id):
            body['threadId'] = request.thread_id
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateChat',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/chat',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateChatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_chat(
        self,
        request: main_models.CreateChatRequest,
    ) -> main_models.CreateChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_chat_with_options(request, headers, runtime)

    async def create_chat_async(
        self,
        request: main_models.CreateChatRequest,
    ) -> main_models.CreateChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_chat_with_options_async(request, headers, runtime)

    def create_cloud_resource_with_options(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateCloudResourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CreateCloudResource',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCloudResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_cloud_resource_with_options_async(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateCloudResourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CreateCloudResource',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCloudResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_cloud_resource(self) -> main_models.CreateCloudResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_cloud_resource_with_options(headers, runtime)

    async def create_cloud_resource_async(self) -> main_models.CreateCloudResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_cloud_resource_with_options_async(headers, runtime)

    def create_contact_with_options(
        self,
        request: main_models.CreateContactRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContactResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_id):
            body['contactId'] = request.contact_id
        if not DaraCore.is_null(request.email):
            body['email'] = request.email
        if not DaraCore.is_null(request.im_user_ids):
            body['imUserIds'] = request.im_user_ids
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.phone):
            body['phone'] = request.phone
        if not DaraCore.is_null(request.phone_code):
            body['phoneCode'] = request.phone_code
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContact',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContactResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_contact_with_options_async(
        self,
        request: main_models.CreateContactRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContactResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_id):
            body['contactId'] = request.contact_id
        if not DaraCore.is_null(request.email):
            body['email'] = request.email
        if not DaraCore.is_null(request.im_user_ids):
            body['imUserIds'] = request.im_user_ids
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.phone):
            body['phone'] = request.phone
        if not DaraCore.is_null(request.phone_code):
            body['phoneCode'] = request.phone_code
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContact',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContactResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_contact(
        self,
        request: main_models.CreateContactRequest,
    ) -> main_models.CreateContactResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_contact_with_options(request, headers, runtime)

    async def create_contact_async(
        self,
        request: main_models.CreateContactRequest,
    ) -> main_models.CreateContactResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_contact_with_options_async(request, headers, runtime)

    def create_contact_group_with_options(
        self,
        request: main_models.CreateContactGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContactGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_group_id):
            body['contactGroupId'] = request.contact_group_id
        if not DaraCore.is_null(request.contacts):
            body['contacts'] = request.contacts
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContactGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroup',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContactGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_contact_group_with_options_async(
        self,
        request: main_models.CreateContactGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContactGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_group_id):
            body['contactGroupId'] = request.contact_group_id
        if not DaraCore.is_null(request.contacts):
            body['contacts'] = request.contacts
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContactGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroup',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContactGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_contact_group(
        self,
        request: main_models.CreateContactGroupRequest,
    ) -> main_models.CreateContactGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_contact_group_with_options(request, headers, runtime)

    async def create_contact_group_async(
        self,
        request: main_models.CreateContactGroupRequest,
    ) -> main_models.CreateContactGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_contact_group_with_options_async(request, headers, runtime)

    def create_context_store_with_options(
        self,
        workspace: str,
        request: main_models.CreateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_store_name):
            body['contextStoreName'] = request.context_store_name
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.dataset):
            body['dataset'] = request.dataset
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_store_with_options_async(
        self,
        workspace: str,
        request: main_models.CreateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_store_name):
            body['contextStoreName'] = request.context_store_name
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.dataset):
            body['dataset'] = request.dataset
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_store(
        self,
        workspace: str,
        request: main_models.CreateContextStoreRequest,
    ) -> main_models.CreateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_context_store_with_options(workspace, request, headers, runtime)

    async def create_context_store_async(
        self,
        workspace: str,
        request: main_models.CreateContextStoreRequest,
    ) -> main_models.CreateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_context_store_with_options_async(workspace, request, headers, runtime)

    def create_context_store_apikey_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStoreAPIKey',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextStoreAPIKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_store_apikey_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStoreAPIKey',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextStoreAPIKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_store_apikey(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_context_store_apikey_with_options(workspace, context_store_name, request, headers, runtime)

    async def create_context_store_apikey_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_context_store_apikey_with_options_async(workspace, context_store_name, request, headers, runtime)

    def create_data_pipeline_with_options(
        self,
        workspace: str,
        request: main_models.CreateDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDataPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.outputs):
            body['outputs'] = request.outputs
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.processors):
            body['processors'] = request.processors
        if not DaraCore.is_null(request.sinks):
            body['sinks'] = request.sinks
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDataPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_data_pipeline_with_options_async(
        self,
        workspace: str,
        request: main_models.CreateDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDataPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.outputs):
            body['outputs'] = request.outputs
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.processors):
            body['processors'] = request.processors
        if not DaraCore.is_null(request.sinks):
            body['sinks'] = request.sinks
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDataPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_data_pipeline(
        self,
        workspace: str,
        request: main_models.CreateDataPipelineRequest,
    ) -> main_models.CreateDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_data_pipeline_with_options(workspace, request, headers, runtime)

    async def create_data_pipeline_async(
        self,
        workspace: str,
        request: main_models.CreateDataPipelineRequest,
    ) -> main_models.CreateDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_data_pipeline_with_options_async(workspace, request, headers, runtime)

    def create_dataset_with_options(
        self,
        workspace: str,
        request: main_models.CreateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDatasetResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dataset_name):
            body['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.schema):
            body['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDatasetResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_dataset_with_options_async(
        self,
        workspace: str,
        request: main_models.CreateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDatasetResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dataset_name):
            body['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.schema):
            body['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDatasetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_dataset(
        self,
        workspace: str,
        request: main_models.CreateDatasetRequest,
    ) -> main_models.CreateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_dataset_with_options(workspace, request, headers, runtime)

    async def create_dataset_async(
        self,
        workspace: str,
        request: main_models.CreateDatasetRequest,
    ) -> main_models.CreateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_dataset_with_options_async(workspace, request, headers, runtime)

    def create_delivery_task_with_options(
        self,
        request: main_models.CreateDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDeliveryTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_source_id):
            body['dataSourceId'] = request.data_source_id
        if not DaraCore.is_null(request.external_labels):
            body['externalLabels'] = request.external_labels
        if not DaraCore.is_null(request.label_filters):
            body['labelFilters'] = request.label_filters
        if not DaraCore.is_null(request.label_filters_type):
            body['labelFiltersType'] = request.label_filters_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.sink_list):
            body['sinkList'] = request.sink_list
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.task_description):
            body['taskDescription'] = request.task_description
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-tasks',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDeliveryTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_delivery_task_with_options_async(
        self,
        request: main_models.CreateDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDeliveryTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_source_id):
            body['dataSourceId'] = request.data_source_id
        if not DaraCore.is_null(request.external_labels):
            body['externalLabels'] = request.external_labels
        if not DaraCore.is_null(request.label_filters):
            body['labelFilters'] = request.label_filters
        if not DaraCore.is_null(request.label_filters_type):
            body['labelFiltersType'] = request.label_filters_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.sink_list):
            body['sinkList'] = request.sink_list
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.task_description):
            body['taskDescription'] = request.task_description
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-tasks',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDeliveryTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_delivery_task(
        self,
        request: main_models.CreateDeliveryTaskRequest,
    ) -> main_models.CreateDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_delivery_task_with_options(request, headers, runtime)

    async def create_delivery_task_async(
        self,
        request: main_models.CreateDeliveryTaskRequest,
    ) -> main_models.CreateDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_delivery_task_with_options_async(request, headers, runtime)

    def create_digital_employee_skill_with_options(
        self,
        name: str,
        request: main_models.CreateDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDigitalEmployeeSkillResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        if not DaraCore.is_null(request.remark):
            body['remark'] = request.remark
        if not DaraCore.is_null(request.skill_name):
            body['skillName'] = request.skill_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDigitalEmployeeSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_digital_employee_skill_with_options_async(
        self,
        name: str,
        request: main_models.CreateDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDigitalEmployeeSkillResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        if not DaraCore.is_null(request.remark):
            body['remark'] = request.remark
        if not DaraCore.is_null(request.skill_name):
            body['skillName'] = request.skill_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDigitalEmployeeSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_digital_employee_skill(
        self,
        name: str,
        request: main_models.CreateDigitalEmployeeSkillRequest,
    ) -> main_models.CreateDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_digital_employee_skill_with_options(name, request, headers, runtime)

    async def create_digital_employee_skill_async(
        self,
        name: str,
        request: main_models.CreateDigitalEmployeeSkillRequest,
    ) -> main_models.CreateDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_digital_employee_skill_with_options_async(name, request, headers, runtime)

    def create_entity_store_with_options(
        self,
        workspace_name: str,
        request: main_models.CreateEntityStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEntityStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateEntityStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}/entitystore',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEntityStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_entity_store_with_options_async(
        self,
        workspace_name: str,
        request: main_models.CreateEntityStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEntityStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateEntityStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}/entitystore',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEntityStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_entity_store(
        self,
        workspace_name: str,
        request: main_models.CreateEntityStoreRequest,
    ) -> main_models.CreateEntityStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_entity_store_with_options(workspace_name, request, headers, runtime)

    async def create_entity_store_async(
        self,
        workspace_name: str,
        request: main_models.CreateEntityStoreRequest,
    ) -> main_models.CreateEntityStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_entity_store_with_options_async(workspace_name, request, headers, runtime)

    def create_integration_policy_with_options(
        self,
        request: main_models.CreateIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateIntegrationPolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.api_version):
            body['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.entity_group):
            body['entityGroup'] = request.entity_group
        if not DaraCore.is_null(request.policy_name):
            body['policyName'] = request.policy_name
        if not DaraCore.is_null(request.policy_type):
            body['policyType'] = request.policy_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_integration_policy_with_options_async(
        self,
        request: main_models.CreateIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateIntegrationPolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.api_version):
            body['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.entity_group):
            body['entityGroup'] = request.entity_group
        if not DaraCore.is_null(request.policy_name):
            body['policyName'] = request.policy_name
        if not DaraCore.is_null(request.policy_type):
            body['policyType'] = request.policy_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_integration_policy(
        self,
        request: main_models.CreateIntegrationPolicyRequest,
    ) -> main_models.CreateIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_integration_policy_with_options(request, headers, runtime)

    async def create_integration_policy_async(
        self,
        request: main_models.CreateIntegrationPolicyRequest,
    ) -> main_models.CreateIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_integration_policy_with_options_async(request, headers, runtime)

    def create_maintain_window_with_options(
        self,
        request: main_models.CreateMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMaintainWindowResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_maintain_window_with_options_async(
        self,
        request: main_models.CreateMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMaintainWindowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_maintain_window(
        self,
        request: main_models.CreateMaintainWindowRequest,
    ) -> main_models.CreateMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_maintain_window_with_options(request, headers, runtime)

    async def create_maintain_window_async(
        self,
        request: main_models.CreateMaintainWindowRequest,
    ) -> main_models.CreateMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_maintain_window_with_options_async(request, headers, runtime)

    def create_managed_collector_with_options(
        self,
        workspace: str,
        request: main_models.CreateManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateManagedCollectorResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.spec):
            body['spec'] = request.spec
        if not DaraCore.is_null(request.telemetry):
            body['telemetry'] = request.telemetry
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateManagedCollectorResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_managed_collector_with_options_async(
        self,
        workspace: str,
        request: main_models.CreateManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateManagedCollectorResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.spec):
            body['spec'] = request.spec
        if not DaraCore.is_null(request.telemetry):
            body['telemetry'] = request.telemetry
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateManagedCollectorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_managed_collector(
        self,
        workspace: str,
        request: main_models.CreateManagedCollectorRequest,
    ) -> main_models.CreateManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_managed_collector_with_options(workspace, request, headers, runtime)

    async def create_managed_collector_async(
        self,
        workspace: str,
        request: main_models.CreateManagedCollectorRequest,
    ) -> main_models.CreateManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_managed_collector_with_options_async(workspace, request, headers, runtime)

    def create_memory_store_with_options(
        self,
        workspace: str,
        request: main_models.CreateMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMemoryStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.custom_extraction_strategies):
            body['customExtractionStrategies'] = request.custom_extraction_strategies
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.extraction_strategies):
            body['extractionStrategies'] = request.extraction_strategies
        if not DaraCore.is_null(request.memory_store_name):
            body['memoryStoreName'] = request.memory_store_name
        if not DaraCore.is_null(request.short_term_ttl):
            body['shortTermTtl'] = request.short_term_ttl
        if not DaraCore.is_null(request.source_type):
            body['sourceType'] = request.source_type
        if not DaraCore.is_null(request.trace_source_config):
            body['traceSourceConfig'] = request.trace_source_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMemoryStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_memory_store_with_options_async(
        self,
        workspace: str,
        request: main_models.CreateMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMemoryStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.custom_extraction_strategies):
            body['customExtractionStrategies'] = request.custom_extraction_strategies
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.extraction_strategies):
            body['extractionStrategies'] = request.extraction_strategies
        if not DaraCore.is_null(request.memory_store_name):
            body['memoryStoreName'] = request.memory_store_name
        if not DaraCore.is_null(request.short_term_ttl):
            body['shortTermTtl'] = request.short_term_ttl
        if not DaraCore.is_null(request.source_type):
            body['sourceType'] = request.source_type
        if not DaraCore.is_null(request.trace_source_config):
            body['traceSourceConfig'] = request.trace_source_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMemoryStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_memory_store(
        self,
        workspace: str,
        request: main_models.CreateMemoryStoreRequest,
    ) -> main_models.CreateMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_memory_store_with_options(workspace, request, headers, runtime)

    async def create_memory_store_async(
        self,
        workspace: str,
        request: main_models.CreateMemoryStoreRequest,
    ) -> main_models.CreateMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_memory_store_with_options_async(workspace, request, headers, runtime)

    def create_notify_policy_with_options(
        self,
        request: main_models.CreateNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNotifyPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_notify_policy_with_options_async(
        self,
        request: main_models.CreateNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNotifyPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_notify_policy(
        self,
        request: main_models.CreateNotifyPolicyRequest,
    ) -> main_models.CreateNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_notify_policy_with_options(request, headers, runtime)

    async def create_notify_policy_async(
        self,
        request: main_models.CreateNotifyPolicyRequest,
    ) -> main_models.CreateNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_notify_policy_with_options_async(request, headers, runtime)

    def create_notify_strategy_with_options(
        self,
        request: main_models.CreateNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNotifyStrategyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_notify_strategy_with_options_async(
        self,
        request: main_models.CreateNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNotifyStrategyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_notify_strategy(
        self,
        request: main_models.CreateNotifyStrategyRequest,
    ) -> main_models.CreateNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_notify_strategy_with_options(request, headers, runtime)

    async def create_notify_strategy_async(
        self,
        request: main_models.CreateNotifyStrategyRequest,
    ) -> main_models.CreateNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_notify_strategy_with_options_async(request, headers, runtime)

    def create_oncall_schedule_with_options(
        self,
        request: main_models.CreateOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOncallScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        body = {}
        if not DaraCore.is_null(request.oncall_schedule_id):
            body['oncallScheduleId'] = request.oncall_schedule_id
        if not DaraCore.is_null(request.oncall_schedule_name):
            body['oncallScheduleName'] = request.oncall_schedule_name
        if not DaraCore.is_null(request.rotations):
            body['rotations'] = request.rotations
        if not DaraCore.is_null(request.shift_robot_id):
            body['shiftRobotId'] = request.shift_robot_id
        if not DaraCore.is_null(request.substitudes):
            body['substitudes'] = request.substitudes
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallschedule',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOncallScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_oncall_schedule_with_options_async(
        self,
        request: main_models.CreateOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOncallScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        body = {}
        if not DaraCore.is_null(request.oncall_schedule_id):
            body['oncallScheduleId'] = request.oncall_schedule_id
        if not DaraCore.is_null(request.oncall_schedule_name):
            body['oncallScheduleName'] = request.oncall_schedule_name
        if not DaraCore.is_null(request.rotations):
            body['rotations'] = request.rotations
        if not DaraCore.is_null(request.shift_robot_id):
            body['shiftRobotId'] = request.shift_robot_id
        if not DaraCore.is_null(request.substitudes):
            body['substitudes'] = request.substitudes
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallschedule',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOncallScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_oncall_schedule(
        self,
        request: main_models.CreateOncallScheduleRequest,
    ) -> main_models.CreateOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_oncall_schedule_with_options(request, headers, runtime)

    async def create_oncall_schedule_async(
        self,
        request: main_models.CreateOncallScheduleRequest,
    ) -> main_models.CreateOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_oncall_schedule_with_options_async(request, headers, runtime)

    def create_pipeline_with_options(
        self,
        workspace: str,
        request: main_models.CreatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.execute_policy):
            body['executePolicy'] = request.execute_policy
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.sink):
            body['sink'] = request.sink
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_pipeline_with_options_async(
        self,
        workspace: str,
        request: main_models.CreatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.execute_policy):
            body['executePolicy'] = request.execute_policy
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.sink):
            body['sink'] = request.sink
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_pipeline(
        self,
        workspace: str,
        request: main_models.CreatePipelineRequest,
    ) -> main_models.CreatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_pipeline_with_options(workspace, request, headers, runtime)

    async def create_pipeline_async(
        self,
        workspace: str,
        request: main_models.CreatePipelineRequest,
    ) -> main_models.CreatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_pipeline_with_options_async(workspace, request, headers, runtime)

    def create_prometheus_instance_with_options(
        self,
        request: main_models.CreatePrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePrometheusInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.archive_duration):
            body['archiveDuration'] = request.archive_duration
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.auth_free_write_policy):
            body['authFreeWritePolicy'] = request.auth_free_write_policy
        if not DaraCore.is_null(request.dryrun):
            body['dryrun'] = request.dryrun
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_free_write):
            body['enableAuthFreeWrite'] = request.enable_auth_free_write
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.prometheus_instance_name):
            body['prometheusInstanceName'] = request.prometheus_instance_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.storage_duration):
            body['storageDuration'] = request.storage_duration
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePrometheusInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_prometheus_instance_with_options_async(
        self,
        request: main_models.CreatePrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePrometheusInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.archive_duration):
            body['archiveDuration'] = request.archive_duration
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.auth_free_write_policy):
            body['authFreeWritePolicy'] = request.auth_free_write_policy
        if not DaraCore.is_null(request.dryrun):
            body['dryrun'] = request.dryrun
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_free_write):
            body['enableAuthFreeWrite'] = request.enable_auth_free_write
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.prometheus_instance_name):
            body['prometheusInstanceName'] = request.prometheus_instance_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.storage_duration):
            body['storageDuration'] = request.storage_duration
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePrometheusInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_prometheus_instance(
        self,
        request: main_models.CreatePrometheusInstanceRequest,
    ) -> main_models.CreatePrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_prometheus_instance_with_options(request, headers, runtime)

    async def create_prometheus_instance_async(
        self,
        request: main_models.CreatePrometheusInstanceRequest,
    ) -> main_models.CreatePrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_prometheus_instance_with_options_async(request, headers, runtime)

    def create_prometheus_view_with_options(
        self,
        request: main_models.CreatePrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePrometheusViewResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.prometheus_instances):
            body['prometheusInstances'] = request.prometheus_instances
        if not DaraCore.is_null(request.prometheus_view_name):
            body['prometheusViewName'] = request.prometheus_view_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePrometheusViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_prometheus_view_with_options_async(
        self,
        request: main_models.CreatePrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePrometheusViewResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.prometheus_instances):
            body['prometheusInstances'] = request.prometheus_instances
        if not DaraCore.is_null(request.prometheus_view_name):
            body['prometheusViewName'] = request.prometheus_view_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePrometheusViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_prometheus_view(
        self,
        request: main_models.CreatePrometheusViewRequest,
    ) -> main_models.CreatePrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_prometheus_view_with_options(request, headers, runtime)

    async def create_prometheus_view_async(
        self,
        request: main_models.CreatePrometheusViewRequest,
    ) -> main_models.CreatePrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_prometheus_view_with_options_async(request, headers, runtime)

    def create_prometheus_virtual_instance_with_options(
        self,
        request: main_models.CreatePrometheusVirtualInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePrometheusVirtualInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.namespace):
            body['namespace'] = request.namespace
        if not DaraCore.is_null(request.tenant_id):
            body['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePrometheusVirtualInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/virtual-instances',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePrometheusVirtualInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_prometheus_virtual_instance_with_options_async(
        self,
        request: main_models.CreatePrometheusVirtualInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePrometheusVirtualInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.namespace):
            body['namespace'] = request.namespace
        if not DaraCore.is_null(request.tenant_id):
            body['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePrometheusVirtualInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/virtual-instances',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePrometheusVirtualInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_prometheus_virtual_instance(
        self,
        request: main_models.CreatePrometheusVirtualInstanceRequest,
    ) -> main_models.CreatePrometheusVirtualInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_prometheus_virtual_instance_with_options(request, headers, runtime)

    async def create_prometheus_virtual_instance_async(
        self,
        request: main_models.CreatePrometheusVirtualInstanceRequest,
    ) -> main_models.CreatePrometheusVirtualInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_prometheus_virtual_instance_with_options_async(request, headers, runtime)

    def create_service_with_options(
        self,
        workspace: str,
        request: main_models.CreateServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.pid):
            body['pid'] = request.pid
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.service_name):
            body['serviceName'] = request.service_name
        if not DaraCore.is_null(request.service_status):
            body['serviceStatus'] = request.service_status
        if not DaraCore.is_null(request.service_type):
            body['serviceType'] = request.service_type
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_service_with_options_async(
        self,
        workspace: str,
        request: main_models.CreateServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.pid):
            body['pid'] = request.pid
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.service_name):
            body['serviceName'] = request.service_name
        if not DaraCore.is_null(request.service_status):
            body['serviceStatus'] = request.service_status
        if not DaraCore.is_null(request.service_type):
            body['serviceType'] = request.service_type
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_service(
        self,
        workspace: str,
        request: main_models.CreateServiceRequest,
    ) -> main_models.CreateServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_service_with_options(workspace, request, headers, runtime)

    async def create_service_async(
        self,
        workspace: str,
        request: main_models.CreateServiceRequest,
    ) -> main_models.CreateServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_service_with_options_async(workspace, request, headers, runtime)

    def create_service_observability_with_options(
        self,
        workspace: str,
        type: str,
        request: main_models.CreateServiceObservabilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceObservabilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateServiceObservability',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-observability/{DaraURL.percent_encode(type)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceObservabilityResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_service_observability_with_options_async(
        self,
        workspace: str,
        type: str,
        request: main_models.CreateServiceObservabilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceObservabilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateServiceObservability',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-observability/{DaraURL.percent_encode(type)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceObservabilityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_service_observability(
        self,
        workspace: str,
        type: str,
        request: main_models.CreateServiceObservabilityRequest,
    ) -> main_models.CreateServiceObservabilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_service_observability_with_options(workspace, type, request, headers, runtime)

    async def create_service_observability_async(
        self,
        workspace: str,
        type: str,
        request: main_models.CreateServiceObservabilityRequest,
    ) -> main_models.CreateServiceObservabilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_service_observability_with_options_async(workspace, type, request, headers, runtime)

    def create_service_record_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceRecordResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.record_content):
            body['recordContent'] = request.record_content
        if not DaraCore.is_null(request.record_type):
            body['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceRecordResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_service_record_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceRecordResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.record_content):
            body['recordContent'] = request.record_content
        if not DaraCore.is_null(request.record_type):
            body['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceRecordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_service_record(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceRecordRequest,
    ) -> main_models.CreateServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_service_record_with_options(workspace, service_id, request, headers, runtime)

    async def create_service_record_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceRecordRequest,
    ) -> main_models.CreateServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_service_record_with_options_async(workspace, service_id, request, headers, runtime)

    def create_service_task_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.ip):
            body['ip'] = request.ip
        if not DaraCore.is_null(request.task_config):
            body['taskConfig'] = request.task_config
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/task',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_service_task_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateServiceTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.ip):
            body['ip'] = request.ip
        if not DaraCore.is_null(request.task_config):
            body['taskConfig'] = request.task_config
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/task',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateServiceTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_service_task(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceTaskRequest,
    ) -> main_models.CreateServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_service_task_with_options(workspace, service_id, request, headers, runtime)

    async def create_service_task_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.CreateServiceTaskRequest,
    ) -> main_models.CreateServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_service_task_with_options_async(workspace, service_id, request, headers, runtime)

    def create_subscription_with_options(
        self,
        request: main_models.CreateSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_subscription_with_options_async(
        self,
        request: main_models.CreateSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_subscription(
        self,
        request: main_models.CreateSubscriptionRequest,
    ) -> main_models.CreateSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_subscription_with_options(request, headers, runtime)

    async def create_subscription_async(
        self,
        request: main_models.CreateSubscriptionRequest,
    ) -> main_models.CreateSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_subscription_with_options_async(request, headers, runtime)

    def create_ticket_with_options(
        self,
        request: main_models.CreateTicketRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTicketResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_expiration_time):
            query['accessTokenExpirationTime'] = request.access_token_expiration_time
        if not DaraCore.is_null(request.expiration_time):
            query['expirationTime'] = request.expiration_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateTicket',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tickets',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTicketResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_ticket_with_options_async(
        self,
        request: main_models.CreateTicketRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTicketResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token_expiration_time):
            query['accessTokenExpirationTime'] = request.access_token_expiration_time
        if not DaraCore.is_null(request.expiration_time):
            query['expirationTime'] = request.expiration_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateTicket',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tickets',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTicketResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_ticket(
        self,
        request: main_models.CreateTicketRequest,
    ) -> main_models.CreateTicketResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_ticket_with_options(request, headers, runtime)

    async def create_ticket_async(
        self,
        request: main_models.CreateTicketRequest,
    ) -> main_models.CreateTicketResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_ticket_with_options_async(request, headers, runtime)

    def create_transformer_with_options(
        self,
        request: main_models.CreateTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTransformerResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_transformer_with_options_async(
        self,
        request: main_models.CreateTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTransformerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_transformer(
        self,
        request: main_models.CreateTransformerRequest,
    ) -> main_models.CreateTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_transformer_with_options(request, headers, runtime)

    async def create_transformer_async(
        self,
        request: main_models.CreateTransformerRequest,
    ) -> main_models.CreateTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_transformer_with_options_async(request, headers, runtime)

    def create_umodel_with_options(
        self,
        workspace: str,
        request: main_models.CreateUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateUmodelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateUmodelResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_umodel_with_options_async(
        self,
        workspace: str,
        request: main_models.CreateUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateUmodelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateUmodelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_umodel(
        self,
        workspace: str,
        request: main_models.CreateUmodelRequest,
    ) -> main_models.CreateUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_umodel_with_options(workspace, request, headers, runtime)

    async def create_umodel_async(
        self,
        workspace: str,
        request: main_models.CreateUmodelRequest,
    ) -> main_models.CreateUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_umodel_with_options_async(workspace, request, headers, runtime)

    def delete_addon_release_with_options(
        self,
        policy_id: str,
        request: main_models.DeleteAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAddonReleaseResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.force):
            query['force'] = request.force
        if not DaraCore.is_null(request.release_name):
            query['releaseName'] = request.release_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAddonReleaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_addon_release_with_options_async(
        self,
        policy_id: str,
        request: main_models.DeleteAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAddonReleaseResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.force):
            query['force'] = request.force
        if not DaraCore.is_null(request.release_name):
            query['releaseName'] = request.release_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAddonReleaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_addon_release(
        self,
        policy_id: str,
        request: main_models.DeleteAddonReleaseRequest,
    ) -> main_models.DeleteAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_addon_release_with_options(policy_id, request, headers, runtime)

    async def delete_addon_release_async(
        self,
        policy_id: str,
        request: main_models.DeleteAddonReleaseRequest,
    ) -> main_models.DeleteAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_addon_release_with_options_async(policy_id, request, headers, runtime)

    def delete_agg_task_group_with_options(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.DeleteAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAggTaskGroupResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAggTaskGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_agg_task_group_with_options_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.DeleteAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAggTaskGroupResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAggTaskGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_agg_task_group(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.DeleteAggTaskGroupRequest,
    ) -> main_models.DeleteAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_agg_task_group_with_options(instance_id, group_id, request, headers, runtime)

    async def delete_agg_task_group_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.DeleteAggTaskGroupRequest,
    ) -> main_models.DeleteAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_agg_task_group_with_options_async(instance_id, group_id, request, headers, runtime)

    def delete_alert_actions_with_options(
        self,
        tmp_req: main_models.DeleteAlertActionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertActionsResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertActionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_action_ids):
            request.alert_action_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_action_ids, 'alertActionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_action_ids_shrink):
            query['alertActionIds'] = request.alert_action_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertActions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertActions',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertActionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_alert_actions_with_options_async(
        self,
        tmp_req: main_models.DeleteAlertActionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertActionsResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertActionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_action_ids):
            request.alert_action_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_action_ids, 'alertActionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_action_ids_shrink):
            query['alertActionIds'] = request.alert_action_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertActions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertActions',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertActionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_alert_actions(
        self,
        request: main_models.DeleteAlertActionsRequest,
    ) -> main_models.DeleteAlertActionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_alert_actions_with_options(request, headers, runtime)

    async def delete_alert_actions_async(
        self,
        request: main_models.DeleteAlertActionsRequest,
    ) -> main_models.DeleteAlertActionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_alert_actions_with_options_async(request, headers, runtime)

    def delete_alert_event_integration_policy_with_options(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DeleteAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertEventIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_alert_event_integration_policy_with_options_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DeleteAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertEventIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_alert_event_integration_policy(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DeleteAlertEventIntegrationPolicyRequest,
    ) -> main_models.DeleteAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_alert_event_integration_policy_with_options(alert_event_integration_policy_id, request, headers, runtime)

    async def delete_alert_event_integration_policy_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DeleteAlertEventIntegrationPolicyRequest,
    ) -> main_models.DeleteAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_alert_event_integration_policy_with_options_async(alert_event_integration_policy_id, request, headers, runtime)

    def delete_alert_notify_templates_with_options(
        self,
        tmp_req: main_models.DeleteAlertNotifyTemplatesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertNotifyTemplatesResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertNotifyTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_notify_template_ids):
            request.alert_notify_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_notify_template_ids, 'alertNotifyTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_notify_template_ids_shrink):
            query['alertNotifyTemplateIds'] = request.alert_notify_template_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertNotifyTemplates',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplates',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertNotifyTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_alert_notify_templates_with_options_async(
        self,
        tmp_req: main_models.DeleteAlertNotifyTemplatesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertNotifyTemplatesResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertNotifyTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_notify_template_ids):
            request.alert_notify_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_notify_template_ids, 'alertNotifyTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_notify_template_ids_shrink):
            query['alertNotifyTemplateIds'] = request.alert_notify_template_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertNotifyTemplates',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplates',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertNotifyTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_alert_notify_templates(
        self,
        request: main_models.DeleteAlertNotifyTemplatesRequest,
    ) -> main_models.DeleteAlertNotifyTemplatesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_alert_notify_templates_with_options(request, headers, runtime)

    async def delete_alert_notify_templates_async(
        self,
        request: main_models.DeleteAlertNotifyTemplatesRequest,
    ) -> main_models.DeleteAlertNotifyTemplatesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_alert_notify_templates_with_options_async(request, headers, runtime)

    def delete_alert_robots_with_options(
        self,
        tmp_req: main_models.DeleteAlertRobotsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertRobotsResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertRobotsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.robot_ids):
            request.robot_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.robot_ids, 'robotIds', 'json')
        query = {}
        if not DaraCore.is_null(request.robot_ids_shrink):
            query['robotIds'] = request.robot_ids_shrink
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertRobots',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robots',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertRobotsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_alert_robots_with_options_async(
        self,
        tmp_req: main_models.DeleteAlertRobotsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertRobotsResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertRobotsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.robot_ids):
            request.robot_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.robot_ids, 'robotIds', 'json')
        query = {}
        if not DaraCore.is_null(request.robot_ids_shrink):
            query['robotIds'] = request.robot_ids_shrink
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertRobots',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robots',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertRobotsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_alert_robots(
        self,
        request: main_models.DeleteAlertRobotsRequest,
    ) -> main_models.DeleteAlertRobotsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_alert_robots_with_options(request, headers, runtime)

    async def delete_alert_robots_async(
        self,
        request: main_models.DeleteAlertRobotsRequest,
    ) -> main_models.DeleteAlertRobotsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_alert_robots_with_options_async(request, headers, runtime)

    def delete_alert_webhooks_with_options(
        self,
        tmp_req: main_models.DeleteAlertWebhooksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertWebhooksResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertWebhooksShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.webhook_ids):
            request.webhook_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.webhook_ids, 'webhookIds', 'json')
        query = {}
        if not DaraCore.is_null(request.webhook_ids_shrink):
            query['webhookIds'] = request.webhook_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertWebhooks',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhooks',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertWebhooksResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_alert_webhooks_with_options_async(
        self,
        tmp_req: main_models.DeleteAlertWebhooksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAlertWebhooksResponse:
        tmp_req.validate()
        request = main_models.DeleteAlertWebhooksShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.webhook_ids):
            request.webhook_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.webhook_ids, 'webhookIds', 'json')
        query = {}
        if not DaraCore.is_null(request.webhook_ids_shrink):
            query['webhookIds'] = request.webhook_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAlertWebhooks',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhooks',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAlertWebhooksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_alert_webhooks(
        self,
        request: main_models.DeleteAlertWebhooksRequest,
    ) -> main_models.DeleteAlertWebhooksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_alert_webhooks_with_options(request, headers, runtime)

    async def delete_alert_webhooks_async(
        self,
        request: main_models.DeleteAlertWebhooksRequest,
    ) -> main_models.DeleteAlertWebhooksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_alert_webhooks_with_options_async(request, headers, runtime)

    def delete_biz_trace_with_options(
        self,
        biz_trace_id: str,
        request: main_models.DeleteBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteBizTraceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace/{DaraURL.percent_encode(biz_trace_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteBizTraceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_biz_trace_with_options_async(
        self,
        biz_trace_id: str,
        request: main_models.DeleteBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteBizTraceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace/{DaraURL.percent_encode(biz_trace_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteBizTraceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_biz_trace(
        self,
        biz_trace_id: str,
        request: main_models.DeleteBizTraceRequest,
    ) -> main_models.DeleteBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_biz_trace_with_options(biz_trace_id, request, headers, runtime)

    async def delete_biz_trace_async(
        self,
        biz_trace_id: str,
        request: main_models.DeleteBizTraceRequest,
    ) -> main_models.DeleteBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_biz_trace_with_options_async(biz_trace_id, request, headers, runtime)

    def delete_cloud_resource_with_options(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCloudResourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteCloudResource',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCloudResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_cloud_resource_with_options_async(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCloudResourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteCloudResource',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCloudResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_cloud_resource(self) -> main_models.DeleteCloudResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_cloud_resource_with_options(headers, runtime)

    async def delete_cloud_resource_async(self) -> main_models.DeleteCloudResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_cloud_resource_with_options_async(headers, runtime)

    def delete_contact_groups_with_options(
        self,
        tmp_req: main_models.DeleteContactGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContactGroupsResponse:
        tmp_req.validate()
        request = main_models.DeleteContactGroupsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_group_ids):
            request.contact_group_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_group_ids, 'contactGroupIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_group_ids_shrink):
            query['contactGroupIds'] = request.contact_group_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContactGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroups',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContactGroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_contact_groups_with_options_async(
        self,
        tmp_req: main_models.DeleteContactGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContactGroupsResponse:
        tmp_req.validate()
        request = main_models.DeleteContactGroupsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_group_ids):
            request.contact_group_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_group_ids, 'contactGroupIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_group_ids_shrink):
            query['contactGroupIds'] = request.contact_group_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContactGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroups',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContactGroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_contact_groups(
        self,
        request: main_models.DeleteContactGroupsRequest,
    ) -> main_models.DeleteContactGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_contact_groups_with_options(request, headers, runtime)

    async def delete_contact_groups_async(
        self,
        request: main_models.DeleteContactGroupsRequest,
    ) -> main_models.DeleteContactGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_contact_groups_with_options_async(request, headers, runtime)

    def delete_contacts_with_options(
        self,
        tmp_req: main_models.DeleteContactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContactsResponse:
        tmp_req.validate()
        request = main_models.DeleteContactsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_ids):
            request.contact_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_ids, 'contactIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_ids_shrink):
            query['contactIds'] = request.contact_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contacts',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContactsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_contacts_with_options_async(
        self,
        tmp_req: main_models.DeleteContactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContactsResponse:
        tmp_req.validate()
        request = main_models.DeleteContactsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_ids):
            request.contact_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_ids, 'contactIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_ids_shrink):
            query['contactIds'] = request.contact_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contacts',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContactsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_contacts(
        self,
        request: main_models.DeleteContactsRequest,
    ) -> main_models.DeleteContactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_contacts_with_options(request, headers, runtime)

    async def delete_contacts_async(
        self,
        request: main_models.DeleteContactsRequest,
    ) -> main_models.DeleteContactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_contacts_with_options_async(request, headers, runtime)

    def delete_context_with_options(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.DeleteContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/{DaraURL.percent_encode(context_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.DeleteContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/{DaraURL.percent_encode(context_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.DeleteContextRequest,
    ) -> main_models.DeleteContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_context_with_options(workspace, context_store_name, context_id, request, headers, runtime)

    async def delete_context_async(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.DeleteContextRequest,
    ) -> main_models.DeleteContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_context_with_options_async(workspace, context_store_name, context_id, request, headers, runtime)

    def delete_context_store_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_store_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context_store(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
    ) -> main_models.DeleteContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_context_store_with_options(workspace, context_store_name, request, headers, runtime)

    async def delete_context_store_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
    ) -> main_models.DeleteContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_context_store_with_options_async(workspace, context_store_name, request, headers, runtime)

    def delete_context_store_apikey_with_options(
        self,
        workspace: str,
        context_store_name: str,
        name: str,
        request: main_models.DeleteContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextStoreAPIKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextStoreAPIKey',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextStoreAPIKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_store_apikey_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        name: str,
        request: main_models.DeleteContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextStoreAPIKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextStoreAPIKey',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextStoreAPIKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context_store_apikey(
        self,
        workspace: str,
        context_store_name: str,
        name: str,
        request: main_models.DeleteContextStoreAPIKeyRequest,
    ) -> main_models.DeleteContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_context_store_apikey_with_options(workspace, context_store_name, name, request, headers, runtime)

    async def delete_context_store_apikey_async(
        self,
        workspace: str,
        context_store_name: str,
        name: str,
        request: main_models.DeleteContextStoreAPIKeyRequest,
    ) -> main_models.DeleteContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_context_store_apikey_with_options_async(workspace, context_store_name, name, request, headers, runtime)

    def delete_contexts_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.context_ids):
            query['contextIds'] = request.context_ids
        if not DaraCore.is_null(request.filter):
            query['filter'] = request.filter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContexts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_contexts_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.context_ids):
            query['contextIds'] = request.context_ids
        if not DaraCore.is_null(request.filter):
            query['filter'] = request.filter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContexts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_contexts(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextsRequest,
    ) -> main_models.DeleteContextsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_contexts_with_options(workspace, context_store_name, request, headers, runtime)

    async def delete_contexts_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.DeleteContextsRequest,
    ) -> main_models.DeleteContextsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_contexts_with_options_async(workspace, context_store_name, request, headers, runtime)

    def delete_data_pipeline_with_options(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeleteDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDataPipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDataPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_data_pipeline_with_options_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeleteDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDataPipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDataPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_data_pipeline(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeleteDataPipelineRequest,
    ) -> main_models.DeleteDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_data_pipeline_with_options(workspace, pipeline_name, request, headers, runtime)

    async def delete_data_pipeline_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeleteDataPipelineRequest,
    ) -> main_models.DeleteDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_data_pipeline_with_options_async(workspace, pipeline_name, request, headers, runtime)

    def delete_dataset_with_options(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.DeleteDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDatasetResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDatasetResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_dataset_with_options_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.DeleteDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDatasetResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDatasetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_dataset(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.DeleteDatasetRequest,
    ) -> main_models.DeleteDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_dataset_with_options(workspace, dataset_name, request, headers, runtime)

    async def delete_dataset_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.DeleteDatasetRequest,
    ) -> main_models.DeleteDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_dataset_with_options_async(workspace, dataset_name, request, headers, runtime)

    def delete_delivery_task_with_options(
        self,
        task_id: str,
        request: main_models.DeleteDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDeliveryTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-task/{DaraURL.percent_encode(task_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDeliveryTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_delivery_task_with_options_async(
        self,
        task_id: str,
        request: main_models.DeleteDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDeliveryTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-task/{DaraURL.percent_encode(task_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDeliveryTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_delivery_task(
        self,
        task_id: str,
        request: main_models.DeleteDeliveryTaskRequest,
    ) -> main_models.DeleteDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_delivery_task_with_options(task_id, request, headers, runtime)

    async def delete_delivery_task_async(
        self,
        task_id: str,
        request: main_models.DeleteDeliveryTaskRequest,
    ) -> main_models.DeleteDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_delivery_task_with_options_async(task_id, request, headers, runtime)

    def delete_digital_employee_with_options(
        self,
        name: str,
        request: main_models.DeleteDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDigitalEmployeeResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDigitalEmployee',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digital-employee/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDigitalEmployeeResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_digital_employee_with_options_async(
        self,
        name: str,
        request: main_models.DeleteDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDigitalEmployeeResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDigitalEmployee',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digital-employee/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDigitalEmployeeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_digital_employee(
        self,
        name: str,
        request: main_models.DeleteDigitalEmployeeRequest,
    ) -> main_models.DeleteDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_digital_employee_with_options(name, request, headers, runtime)

    async def delete_digital_employee_async(
        self,
        name: str,
        request: main_models.DeleteDigitalEmployeeRequest,
    ) -> main_models.DeleteDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_digital_employee_with_options_async(name, request, headers, runtime)

    def delete_digital_employee_skill_with_options(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDigitalEmployeeSkillResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDigitalEmployeeSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_digital_employee_skill_with_options_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDigitalEmployeeSkillResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDigitalEmployeeSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_digital_employee_skill(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteDigitalEmployeeSkillRequest,
    ) -> main_models.DeleteDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_digital_employee_skill_with_options(name, skill_name, request, headers, runtime)

    async def delete_digital_employee_skill_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteDigitalEmployeeSkillRequest,
    ) -> main_models.DeleteDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_digital_employee_skill_with_options_async(name, skill_name, request, headers, runtime)

    def delete_entity_portrait_with_options(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        dimension: str,
        doc_slug: str,
        request: main_models.DeleteEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEntityPortraitResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/{DaraURL.percent_encode(dimension)}/{DaraURL.percent_encode(doc_slug)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEntityPortraitResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_entity_portrait_with_options_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        dimension: str,
        doc_slug: str,
        request: main_models.DeleteEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEntityPortraitResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/{DaraURL.percent_encode(dimension)}/{DaraURL.percent_encode(doc_slug)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEntityPortraitResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_entity_portrait(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        dimension: str,
        doc_slug: str,
        request: main_models.DeleteEntityPortraitRequest,
    ) -> main_models.DeleteEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_entity_portrait_with_options(workspace, entity_type, entity_id, dimension, doc_slug, request, headers, runtime)

    async def delete_entity_portrait_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        dimension: str,
        doc_slug: str,
        request: main_models.DeleteEntityPortraitRequest,
    ) -> main_models.DeleteEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_entity_portrait_with_options_async(workspace, entity_type, entity_id, dimension, doc_slug, request, headers, runtime)

    def delete_entity_store_with_options(
        self,
        workspace_name: str,
        request: main_models.DeleteEntityStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEntityStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEntityStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}/entitystore',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEntityStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_entity_store_with_options_async(
        self,
        workspace_name: str,
        request: main_models.DeleteEntityStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEntityStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEntityStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}/entitystore',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEntityStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_entity_store(
        self,
        workspace_name: str,
        request: main_models.DeleteEntityStoreRequest,
    ) -> main_models.DeleteEntityStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_entity_store_with_options(workspace_name, request, headers, runtime)

    async def delete_entity_store_async(
        self,
        workspace_name: str,
        request: main_models.DeleteEntityStoreRequest,
    ) -> main_models.DeleteEntityStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_entity_store_with_options_async(workspace_name, request, headers, runtime)

    def delete_integration_policy_with_options(
        self,
        policy_id: str,
        request: main_models.DeleteIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['force'] = request.force
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_integration_policy_with_options_async(
        self,
        policy_id: str,
        request: main_models.DeleteIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['force'] = request.force
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_integration_policy(
        self,
        policy_id: str,
        request: main_models.DeleteIntegrationPolicyRequest,
    ) -> main_models.DeleteIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_integration_policy_with_options(policy_id, request, headers, runtime)

    async def delete_integration_policy_async(
        self,
        policy_id: str,
        request: main_models.DeleteIntegrationPolicyRequest,
    ) -> main_models.DeleteIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_integration_policy_with_options_async(policy_id, request, headers, runtime)

    def delete_maintain_window_with_options(
        self,
        maintain_window_id: str,
        request: main_models.DeleteMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMaintainWindowResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_maintain_window_with_options_async(
        self,
        maintain_window_id: str,
        request: main_models.DeleteMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMaintainWindowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_maintain_window(
        self,
        maintain_window_id: str,
        request: main_models.DeleteMaintainWindowRequest,
    ) -> main_models.DeleteMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_maintain_window_with_options(maintain_window_id, request, headers, runtime)

    async def delete_maintain_window_async(
        self,
        maintain_window_id: str,
        request: main_models.DeleteMaintainWindowRequest,
    ) -> main_models.DeleteMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_maintain_window_with_options_async(maintain_window_id, request, headers, runtime)

    def delete_managed_collector_with_options(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.DeleteManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteManagedCollectorResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/{DaraURL.percent_encode(collector_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteManagedCollectorResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_managed_collector_with_options_async(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.DeleteManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteManagedCollectorResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/{DaraURL.percent_encode(collector_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteManagedCollectorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_managed_collector(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.DeleteManagedCollectorRequest,
    ) -> main_models.DeleteManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_managed_collector_with_options(workspace, collector_id, request, headers, runtime)

    async def delete_managed_collector_async(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.DeleteManagedCollectorRequest,
    ) -> main_models.DeleteManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_managed_collector_with_options_async(workspace, collector_id, request, headers, runtime)

    def delete_memories_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMemoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            query['appId'] = request.app_id
        if not DaraCore.is_null(request.run_id):
            query['runId'] = request.run_id
        if not DaraCore.is_null(request.user_id):
            query['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMemoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_memories_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMemoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            query['appId'] = request.app_id
        if not DaraCore.is_null(request.run_id):
            query['runId'] = request.run_id
        if not DaraCore.is_null(request.user_id):
            query['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMemoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_memories(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoriesRequest,
    ) -> main_models.DeleteMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_memories_with_options(workspace, memory_store_name, request, headers, runtime)

    async def delete_memories_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoriesRequest,
    ) -> main_models.DeleteMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_memories_with_options_async(workspace, memory_store_name, request, headers, runtime)

    def delete_memory_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.DeleteMemoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMemoryResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMemory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMemoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_memory_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.DeleteMemoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMemoryResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMemory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMemoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_memory(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.DeleteMemoryRequest,
    ) -> main_models.DeleteMemoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_memory_with_options(workspace, memory_store_name, memory_id, request, headers, runtime)

    async def delete_memory_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.DeleteMemoryRequest,
    ) -> main_models.DeleteMemoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_memory_with_options_async(workspace, memory_store_name, memory_id, request, headers, runtime)

    def delete_memory_store_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMemoryStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMemoryStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_memory_store_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMemoryStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMemoryStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_memory_store(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoryStoreRequest,
    ) -> main_models.DeleteMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_memory_store_with_options(workspace, memory_store_name, request, headers, runtime)

    async def delete_memory_store_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.DeleteMemoryStoreRequest,
    ) -> main_models.DeleteMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_memory_store_with_options_async(workspace, memory_store_name, request, headers, runtime)

    def delete_notify_policy_with_options(
        self,
        request: main_models.DeleteNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.uuid):
            query['uuid'] = request.uuid
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNotifyPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_notify_policy_with_options_async(
        self,
        request: main_models.DeleteNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.uuid):
            query['uuid'] = request.uuid
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNotifyPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_notify_policy(
        self,
        request: main_models.DeleteNotifyPolicyRequest,
    ) -> main_models.DeleteNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_notify_policy_with_options(request, headers, runtime)

    async def delete_notify_policy_async(
        self,
        request: main_models.DeleteNotifyPolicyRequest,
    ) -> main_models.DeleteNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_notify_policy_with_options_async(request, headers, runtime)

    def delete_oncall_schedules_with_options(
        self,
        tmp_req: main_models.DeleteOncallSchedulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOncallSchedulesResponse:
        tmp_req.validate()
        request = main_models.DeleteOncallSchedulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.oncall_schedule_ids):
            request.oncall_schedule_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.oncall_schedule_ids, 'oncallScheduleIds', 'json')
        query = {}
        if not DaraCore.is_null(request.oncall_schedule_ids_shrink):
            query['oncallScheduleIds'] = request.oncall_schedule_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOncallSchedules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOncallSchedulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_oncall_schedules_with_options_async(
        self,
        tmp_req: main_models.DeleteOncallSchedulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOncallSchedulesResponse:
        tmp_req.validate()
        request = main_models.DeleteOncallSchedulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.oncall_schedule_ids):
            request.oncall_schedule_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.oncall_schedule_ids, 'oncallScheduleIds', 'json')
        query = {}
        if not DaraCore.is_null(request.oncall_schedule_ids_shrink):
            query['oncallScheduleIds'] = request.oncall_schedule_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOncallSchedules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOncallSchedulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_oncall_schedules(
        self,
        request: main_models.DeleteOncallSchedulesRequest,
    ) -> main_models.DeleteOncallSchedulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_oncall_schedules_with_options(request, headers, runtime)

    async def delete_oncall_schedules_async(
        self,
        request: main_models.DeleteOncallSchedulesRequest,
    ) -> main_models.DeleteOncallSchedulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_oncall_schedules_with_options_async(request, headers, runtime)

    def delete_pipeline_with_options(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeletePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_pipeline_with_options_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeletePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_pipeline(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeletePipelineRequest,
    ) -> main_models.DeletePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_pipeline_with_options(workspace, pipeline_name, request, headers, runtime)

    async def delete_pipeline_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.DeletePipelineRequest,
    ) -> main_models.DeletePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_pipeline_with_options_async(workspace, pipeline_name, request, headers, runtime)

    def delete_prometheus_instance_with_options(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePrometheusInstanceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePrometheusInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_prometheus_instance_with_options_async(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePrometheusInstanceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePrometheusInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_prometheus_instance(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusInstanceRequest,
    ) -> main_models.DeletePrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_prometheus_instance_with_options(prometheus_instance_id, request, headers, runtime)

    async def delete_prometheus_instance_async(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusInstanceRequest,
    ) -> main_models.DeletePrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_prometheus_instance_with_options_async(prometheus_instance_id, request, headers, runtime)

    def delete_prometheus_view_with_options(
        self,
        prometheus_view_id: str,
        request: main_models.DeletePrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePrometheusViewResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views/{DaraURL.percent_encode(prometheus_view_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePrometheusViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_prometheus_view_with_options_async(
        self,
        prometheus_view_id: str,
        request: main_models.DeletePrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePrometheusViewResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views/{DaraURL.percent_encode(prometheus_view_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePrometheusViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_prometheus_view(
        self,
        prometheus_view_id: str,
        request: main_models.DeletePrometheusViewRequest,
    ) -> main_models.DeletePrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_prometheus_view_with_options(prometheus_view_id, request, headers, runtime)

    async def delete_prometheus_view_async(
        self,
        prometheus_view_id: str,
        request: main_models.DeletePrometheusViewRequest,
    ) -> main_models.DeletePrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_prometheus_view_with_options_async(prometheus_view_id, request, headers, runtime)

    def delete_prometheus_virtual_instance_with_options(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusVirtualInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePrometheusVirtualInstanceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePrometheusVirtualInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/virtual-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePrometheusVirtualInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_prometheus_virtual_instance_with_options_async(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusVirtualInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePrometheusVirtualInstanceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePrometheusVirtualInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/virtual-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePrometheusVirtualInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_prometheus_virtual_instance(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusVirtualInstanceRequest,
    ) -> main_models.DeletePrometheusVirtualInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_prometheus_virtual_instance_with_options(prometheus_instance_id, request, headers, runtime)

    async def delete_prometheus_virtual_instance_async(
        self,
        prometheus_instance_id: str,
        request: main_models.DeletePrometheusVirtualInstanceRequest,
    ) -> main_models.DeletePrometheusVirtualInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_prometheus_virtual_instance_with_options_async(prometheus_instance_id, request, headers, runtime)

    def delete_rum_symbol_files_with_options(
        self,
        request: main_models.DeleteRumSymbolFilesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRumSymbolFilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.file_paths):
            body['filePaths'] = request.file_paths
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteRumSymbolFiles',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolFiles/delete',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRumSymbolFilesResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_rum_symbol_files_with_options_async(
        self,
        request: main_models.DeleteRumSymbolFilesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRumSymbolFilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.file_paths):
            body['filePaths'] = request.file_paths
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteRumSymbolFiles',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolFiles/delete',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRumSymbolFilesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_rum_symbol_files(
        self,
        request: main_models.DeleteRumSymbolFilesRequest,
    ) -> main_models.DeleteRumSymbolFilesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_rum_symbol_files_with_options(request, headers, runtime)

    async def delete_rum_symbol_files_async(
        self,
        request: main_models.DeleteRumSymbolFilesRequest,
    ) -> main_models.DeleteRumSymbolFilesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_rum_symbol_files_with_options_async(request, headers, runtime)

    def delete_service_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_service_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_service(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRequest,
    ) -> main_models.DeleteServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_service_with_options(workspace, service_id, request, headers, runtime)

    async def delete_service_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRequest,
    ) -> main_models.DeleteServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_service_with_options_async(workspace, service_id, request, headers, runtime)

    def delete_service_record_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteServiceRecordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.record_type):
            query['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteServiceRecordResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_service_record_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteServiceRecordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.record_type):
            query['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteServiceRecordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_service_record(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRecordRequest,
    ) -> main_models.DeleteServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_service_record_with_options(workspace, service_id, request, headers, runtime)

    async def delete_service_record_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.DeleteServiceRecordRequest,
    ) -> main_models.DeleteServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_service_record_with_options_async(workspace, service_id, request, headers, runtime)

    def delete_service_task_with_options(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.DeleteServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteServiceTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/task/{DaraURL.percent_encode(task_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteServiceTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_service_task_with_options_async(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.DeleteServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteServiceTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/task/{DaraURL.percent_encode(task_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteServiceTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_service_task(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.DeleteServiceTaskRequest,
    ) -> main_models.DeleteServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_service_task_with_options(workspace, service_id, task_id, request, headers, runtime)

    async def delete_service_task_async(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.DeleteServiceTaskRequest,
    ) -> main_models.DeleteServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_service_task_with_options_async(workspace, service_id, task_id, request, headers, runtime)

    def delete_subscription_with_options(
        self,
        subscription_id: str,
        request: main_models.DeleteSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_subscription_with_options_async(
        self,
        subscription_id: str,
        request: main_models.DeleteSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_subscription(
        self,
        subscription_id: str,
        request: main_models.DeleteSubscriptionRequest,
    ) -> main_models.DeleteSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_subscription_with_options(subscription_id, request, headers, runtime)

    async def delete_subscription_async(
        self,
        subscription_id: str,
        request: main_models.DeleteSubscriptionRequest,
    ) -> main_models.DeleteSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_subscription_with_options_async(subscription_id, request, headers, runtime)

    def delete_thread_with_options(
        self,
        name: str,
        thread_id: str,
        request: main_models.DeleteThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteThreadResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteThread',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteThreadResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_thread_with_options_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.DeleteThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteThreadResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteThread',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteThreadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_thread(
        self,
        name: str,
        thread_id: str,
        request: main_models.DeleteThreadRequest,
    ) -> main_models.DeleteThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_thread_with_options(name, thread_id, request, headers, runtime)

    async def delete_thread_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.DeleteThreadRequest,
    ) -> main_models.DeleteThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_thread_with_options_async(name, thread_id, request, headers, runtime)

    def delete_transformer_with_options(
        self,
        transformer_id: str,
        request: main_models.DeleteTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTransformerResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_transformer_with_options_async(
        self,
        transformer_id: str,
        request: main_models.DeleteTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTransformerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_transformer(
        self,
        transformer_id: str,
        request: main_models.DeleteTransformerRequest,
    ) -> main_models.DeleteTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_transformer_with_options(transformer_id, request, headers, runtime)

    async def delete_transformer_async(
        self,
        transformer_id: str,
        request: main_models.DeleteTransformerRequest,
    ) -> main_models.DeleteTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_transformer_with_options_async(transformer_id, request, headers, runtime)

    def delete_umodel_with_options(
        self,
        workspace: str,
        request: main_models.DeleteUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteUmodelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteUmodelResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_umodel_with_options_async(
        self,
        workspace: str,
        request: main_models.DeleteUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteUmodelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteUmodelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_umodel(
        self,
        workspace: str,
        request: main_models.DeleteUmodelRequest,
    ) -> main_models.DeleteUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_umodel_with_options(workspace, request, headers, runtime)

    async def delete_umodel_async(
        self,
        workspace: str,
        request: main_models.DeleteUmodelRequest,
    ) -> main_models.DeleteUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_umodel_with_options_async(workspace, request, headers, runtime)

    def delete_umodel_common_schema_ref_with_options(
        self,
        workspace: str,
        request: main_models.DeleteUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteUmodelCommonSchemaRefResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteUmodelCommonSchemaRef',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/common-schema-ref',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteUmodelCommonSchemaRefResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_umodel_common_schema_ref_with_options_async(
        self,
        workspace: str,
        request: main_models.DeleteUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteUmodelCommonSchemaRefResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteUmodelCommonSchemaRef',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/common-schema-ref',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteUmodelCommonSchemaRefResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_umodel_common_schema_ref(
        self,
        workspace: str,
        request: main_models.DeleteUmodelCommonSchemaRefRequest,
    ) -> main_models.DeleteUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_umodel_common_schema_ref_with_options(workspace, request, headers, runtime)

    async def delete_umodel_common_schema_ref_async(
        self,
        workspace: str,
        request: main_models.DeleteUmodelCommonSchemaRefRequest,
    ) -> main_models.DeleteUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_umodel_common_schema_ref_with_options_async(workspace, request, headers, runtime)

    def delete_umodel_data_with_options(
        self,
        workspace: str,
        request: main_models.DeleteUmodelDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteUmodelDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['domain'] = request.domain
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.kind):
            query['kind'] = request.kind
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteUmodelData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/data',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteUmodelDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_umodel_data_with_options_async(
        self,
        workspace: str,
        request: main_models.DeleteUmodelDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteUmodelDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.domain):
            query['domain'] = request.domain
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.kind):
            query['kind'] = request.kind
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteUmodelData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/data',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteUmodelDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_umodel_data(
        self,
        workspace: str,
        request: main_models.DeleteUmodelDataRequest,
    ) -> main_models.DeleteUmodelDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_umodel_data_with_options(workspace, request, headers, runtime)

    async def delete_umodel_data_async(
        self,
        workspace: str,
        request: main_models.DeleteUmodelDataRequest,
    ) -> main_models.DeleteUmodelDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_umodel_data_with_options_async(workspace, request, headers, runtime)

    def delete_workspace_with_options(
        self,
        workspace_name: str,
        request: main_models.DeleteWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkspaceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkspace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_workspace_with_options_async(
        self,
        workspace_name: str,
        request: main_models.DeleteWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkspaceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkspace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_workspace(
        self,
        workspace_name: str,
        request: main_models.DeleteWorkspaceRequest,
    ) -> main_models.DeleteWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_workspace_with_options(workspace_name, request, headers, runtime)

    async def delete_workspace_async(
        self,
        workspace_name: str,
        request: main_models.DeleteWorkspaceRequest,
    ) -> main_models.DeleteWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_workspace_with_options_async(workspace_name, request, headers, runtime)

    def describe_metric_data_for_alert_preview_with_options(
        self,
        request: main_models.DescribeMetricDataForAlertPreviewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMetricDataForAlertPreviewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.comparator):
            query['comparator'] = request.comparator
        if not DaraCore.is_null(request.condition_config):
            query['conditionConfig'] = request.condition_config
        if not DaraCore.is_null(request.datasource):
            query['datasource'] = request.datasource
        if not DaraCore.is_null(request.datasource_config):
            query['datasourceConfig'] = request.datasource_config
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.forecast_horizon_secs):
            query['forecastHorizonSecs'] = request.forecast_horizon_secs
        if not DaraCore.is_null(request.limit):
            query['limit'] = request.limit
        if not DaraCore.is_null(request.preview_action):
            query['previewAction'] = request.preview_action
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.query_config):
            query['queryConfig'] = request.query_config
        if not DaraCore.is_null(request.query_index):
            query['queryIndex'] = request.query_index
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.threshold):
            query['threshold'] = request.threshold
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMetricDataForAlertPreview',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/metric/preview/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMetricDataForAlertPreviewResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_metric_data_for_alert_preview_with_options_async(
        self,
        request: main_models.DescribeMetricDataForAlertPreviewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMetricDataForAlertPreviewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.comparator):
            query['comparator'] = request.comparator
        if not DaraCore.is_null(request.condition_config):
            query['conditionConfig'] = request.condition_config
        if not DaraCore.is_null(request.datasource):
            query['datasource'] = request.datasource
        if not DaraCore.is_null(request.datasource_config):
            query['datasourceConfig'] = request.datasource_config
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.forecast_horizon_secs):
            query['forecastHorizonSecs'] = request.forecast_horizon_secs
        if not DaraCore.is_null(request.limit):
            query['limit'] = request.limit
        if not DaraCore.is_null(request.preview_action):
            query['previewAction'] = request.preview_action
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.query_config):
            query['queryConfig'] = request.query_config
        if not DaraCore.is_null(request.query_index):
            query['queryIndex'] = request.query_index
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.threshold):
            query['threshold'] = request.threshold
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMetricDataForAlertPreview',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/metric/preview/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMetricDataForAlertPreviewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_metric_data_for_alert_preview(
        self,
        request: main_models.DescribeMetricDataForAlertPreviewRequest,
    ) -> main_models.DescribeMetricDataForAlertPreviewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_metric_data_for_alert_preview_with_options(request, headers, runtime)

    async def describe_metric_data_for_alert_preview_async(
        self,
        request: main_models.DescribeMetricDataForAlertPreviewRequest,
    ) -> main_models.DescribeMetricDataForAlertPreviewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_metric_data_for_alert_preview_with_options_async(request, headers, runtime)

    def describe_metric_meta_list_with_options(
        self,
        tmp_req: main_models.DescribeMetricMetaListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMetricMetaListResponse:
        tmp_req.validate()
        request = main_models.DescribeMetricMetaListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.labels):
            request.labels_shrink = Utils.array_to_string_with_specified_style(tmp_req.labels, 'labels', 'json')
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.category):
            query['category'] = request.category
        if not DaraCore.is_null(request.keywords):
            query['keywords'] = request.keywords
        if not DaraCore.is_null(request.labels_shrink):
            query['labels'] = request.labels_shrink
        if not DaraCore.is_null(request.meta_format):
            query['metaFormat'] = request.meta_format
        if not DaraCore.is_null(request.metric_name):
            query['metricName'] = request.metric_name
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMetricMetaList',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/describe-metric-meta-list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMetricMetaListResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_metric_meta_list_with_options_async(
        self,
        tmp_req: main_models.DescribeMetricMetaListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMetricMetaListResponse:
        tmp_req.validate()
        request = main_models.DescribeMetricMetaListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.labels):
            request.labels_shrink = Utils.array_to_string_with_specified_style(tmp_req.labels, 'labels', 'json')
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.category):
            query['category'] = request.category
        if not DaraCore.is_null(request.keywords):
            query['keywords'] = request.keywords
        if not DaraCore.is_null(request.labels_shrink):
            query['labels'] = request.labels_shrink
        if not DaraCore.is_null(request.meta_format):
            query['metaFormat'] = request.meta_format
        if not DaraCore.is_null(request.metric_name):
            query['metricName'] = request.metric_name
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMetricMetaList',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/describe-metric-meta-list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMetricMetaListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_metric_meta_list(
        self,
        request: main_models.DescribeMetricMetaListRequest,
    ) -> main_models.DescribeMetricMetaListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_metric_meta_list_with_options(request, headers, runtime)

    async def describe_metric_meta_list_async(
        self,
        request: main_models.DescribeMetricMetaListRequest,
    ) -> main_models.DescribeMetricMetaListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_metric_meta_list_with_options_async(request, headers, runtime)

    def describe_regions_with_options(
        self,
        request: main_models.DescribeRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.language):
            query['language'] = request.language
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/regions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_regions_with_options_async(
        self,
        request: main_models.DescribeRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.language):
            query['language'] = request.language
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/regions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_regions(
        self,
        request: main_models.DescribeRegionsRequest,
    ) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_regions_with_options(request, headers, runtime)

    async def describe_regions_async(
        self,
        request: main_models.DescribeRegionsRequest,
    ) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_regions_with_options_async(request, headers, runtime)

    def disable_alert_event_integration_policy_with_options(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DisableAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableAlertEventIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_alert_event_integration_policy_with_options_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DisableAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableAlertEventIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_alert_event_integration_policy(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DisableAlertEventIntegrationPolicyRequest,
    ) -> main_models.DisableAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_alert_event_integration_policy_with_options(alert_event_integration_policy_id, request, headers, runtime)

    async def disable_alert_event_integration_policy_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.DisableAlertEventIntegrationPolicyRequest,
    ) -> main_models.DisableAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_alert_event_integration_policy_with_options_async(alert_event_integration_policy_id, request, headers, runtime)

    def disable_maintain_window_with_options(
        self,
        maintain_window_id: str,
        request: main_models.DisableMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableMaintainWindowResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_maintain_window_with_options_async(
        self,
        maintain_window_id: str,
        request: main_models.DisableMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableMaintainWindowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_maintain_window(
        self,
        maintain_window_id: str,
        request: main_models.DisableMaintainWindowRequest,
    ) -> main_models.DisableMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_maintain_window_with_options(maintain_window_id, request, headers, runtime)

    async def disable_maintain_window_async(
        self,
        maintain_window_id: str,
        request: main_models.DisableMaintainWindowRequest,
    ) -> main_models.DisableMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_maintain_window_with_options_async(maintain_window_id, request, headers, runtime)

    def disable_notify_policy_with_options(
        self,
        uuid: str,
        request: main_models.DisableNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/{DaraURL.percent_encode(uuid)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableNotifyPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_notify_policy_with_options_async(
        self,
        uuid: str,
        request: main_models.DisableNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/{DaraURL.percent_encode(uuid)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableNotifyPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_notify_policy(
        self,
        uuid: str,
        request: main_models.DisableNotifyPolicyRequest,
    ) -> main_models.DisableNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_notify_policy_with_options(uuid, request, headers, runtime)

    async def disable_notify_policy_async(
        self,
        uuid: str,
        request: main_models.DisableNotifyPolicyRequest,
    ) -> main_models.DisableNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_notify_policy_with_options_async(uuid, request, headers, runtime)

    def disable_notify_strategy_with_options(
        self,
        notify_strategy_id: str,
        request: main_models.DisableNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableNotifyStrategyResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_notify_strategy_with_options_async(
        self,
        notify_strategy_id: str,
        request: main_models.DisableNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableNotifyStrategyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_notify_strategy(
        self,
        notify_strategy_id: str,
        request: main_models.DisableNotifyStrategyRequest,
    ) -> main_models.DisableNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_notify_strategy_with_options(notify_strategy_id, request, headers, runtime)

    async def disable_notify_strategy_async(
        self,
        notify_strategy_id: str,
        request: main_models.DisableNotifyStrategyRequest,
    ) -> main_models.DisableNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_notify_strategy_with_options_async(notify_strategy_id, request, headers, runtime)

    def disable_subscription_with_options(
        self,
        subscription_id: str,
        request: main_models.DisableSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_subscription_with_options_async(
        self,
        subscription_id: str,
        request: main_models.DisableSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_subscription(
        self,
        subscription_id: str,
        request: main_models.DisableSubscriptionRequest,
    ) -> main_models.DisableSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_subscription_with_options(subscription_id, request, headers, runtime)

    async def disable_subscription_async(
        self,
        subscription_id: str,
        request: main_models.DisableSubscriptionRequest,
    ) -> main_models.DisableSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_subscription_with_options_async(subscription_id, request, headers, runtime)

    def disable_transformer_with_options(
        self,
        transformer_id: str,
        request: main_models.DisableTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableTransformerResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_transformer_with_options_async(
        self,
        transformer_id: str,
        request: main_models.DisableTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}/disable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableTransformerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_transformer(
        self,
        transformer_id: str,
        request: main_models.DisableTransformerRequest,
    ) -> main_models.DisableTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_transformer_with_options(transformer_id, request, headers, runtime)

    async def disable_transformer_async(
        self,
        transformer_id: str,
        request: main_models.DisableTransformerRequest,
    ) -> main_models.DisableTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_transformer_with_options_async(transformer_id, request, headers, runtime)

    def enable_alert_event_integration_policy_with_options(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.EnableAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableAlertEventIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_alert_event_integration_policy_with_options_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.EnableAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableAlertEventIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_alert_event_integration_policy(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.EnableAlertEventIntegrationPolicyRequest,
    ) -> main_models.EnableAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_alert_event_integration_policy_with_options(alert_event_integration_policy_id, request, headers, runtime)

    async def enable_alert_event_integration_policy_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.EnableAlertEventIntegrationPolicyRequest,
    ) -> main_models.EnableAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_alert_event_integration_policy_with_options_async(alert_event_integration_policy_id, request, headers, runtime)

    def enable_maintain_window_with_options(
        self,
        maintain_window_id: str,
        request: main_models.EnableMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableMaintainWindowResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_maintain_window_with_options_async(
        self,
        maintain_window_id: str,
        request: main_models.EnableMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableMaintainWindowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_maintain_window(
        self,
        maintain_window_id: str,
        request: main_models.EnableMaintainWindowRequest,
    ) -> main_models.EnableMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_maintain_window_with_options(maintain_window_id, request, headers, runtime)

    async def enable_maintain_window_async(
        self,
        maintain_window_id: str,
        request: main_models.EnableMaintainWindowRequest,
    ) -> main_models.EnableMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_maintain_window_with_options_async(maintain_window_id, request, headers, runtime)

    def enable_notify_policy_with_options(
        self,
        uuid: str,
        request: main_models.EnableNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/{DaraURL.percent_encode(uuid)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableNotifyPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_notify_policy_with_options_async(
        self,
        uuid: str,
        request: main_models.EnableNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/{DaraURL.percent_encode(uuid)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableNotifyPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_notify_policy(
        self,
        uuid: str,
        request: main_models.EnableNotifyPolicyRequest,
    ) -> main_models.EnableNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_notify_policy_with_options(uuid, request, headers, runtime)

    async def enable_notify_policy_async(
        self,
        uuid: str,
        request: main_models.EnableNotifyPolicyRequest,
    ) -> main_models.EnableNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_notify_policy_with_options_async(uuid, request, headers, runtime)

    def enable_notify_strategy_with_options(
        self,
        notify_strategy_id: str,
        request: main_models.EnableNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableNotifyStrategyResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_notify_strategy_with_options_async(
        self,
        notify_strategy_id: str,
        request: main_models.EnableNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableNotifyStrategyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_notify_strategy(
        self,
        notify_strategy_id: str,
        request: main_models.EnableNotifyStrategyRequest,
    ) -> main_models.EnableNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_notify_strategy_with_options(notify_strategy_id, request, headers, runtime)

    async def enable_notify_strategy_async(
        self,
        notify_strategy_id: str,
        request: main_models.EnableNotifyStrategyRequest,
    ) -> main_models.EnableNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_notify_strategy_with_options_async(notify_strategy_id, request, headers, runtime)

    def enable_subscription_with_options(
        self,
        subscription_id: str,
        request: main_models.EnableSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_subscription_with_options_async(
        self,
        subscription_id: str,
        request: main_models.EnableSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}/enable',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_subscription(
        self,
        subscription_id: str,
        request: main_models.EnableSubscriptionRequest,
    ) -> main_models.EnableSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_subscription_with_options(subscription_id, request, headers, runtime)

    async def enable_subscription_async(
        self,
        subscription_id: str,
        request: main_models.EnableSubscriptionRequest,
    ) -> main_models.EnableSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_subscription_with_options_async(subscription_id, request, headers, runtime)

    def ensure_shared_prometheus_instance_with_options(
        self,
        request: main_models.EnsureSharedPrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnsureSharedPrometheusInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        body = {}
        if not DaraCore.is_null(request.share_scope):
            body['shareScope'] = request.share_scope
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EnsureSharedPrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/shared-prometheus-instances',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnsureSharedPrometheusInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def ensure_shared_prometheus_instance_with_options_async(
        self,
        request: main_models.EnsureSharedPrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnsureSharedPrometheusInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        body = {}
        if not DaraCore.is_null(request.share_scope):
            body['shareScope'] = request.share_scope
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EnsureSharedPrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/shared-prometheus-instances',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnsureSharedPrometheusInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def ensure_shared_prometheus_instance(
        self,
        request: main_models.EnsureSharedPrometheusInstanceRequest,
    ) -> main_models.EnsureSharedPrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.ensure_shared_prometheus_instance_with_options(request, headers, runtime)

    async def ensure_shared_prometheus_instance_async(
        self,
        request: main_models.EnsureSharedPrometheusInstanceRequest,
    ) -> main_models.EnsureSharedPrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.ensure_shared_prometheus_instance_with_options_async(request, headers, runtime)

    def execute_query_with_options(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteQueryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteQuery',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteQueryResponse(),
            self.call_api(params, req, runtime)
        )

    async def execute_query_with_options_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteQueryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteQuery',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteQueryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def execute_query(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
    ) -> main_models.ExecuteQueryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.execute_query_with_options(workspace, dataset_name, request, headers, runtime)

    async def execute_query_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
    ) -> main_models.ExecuteQueryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.execute_query_with_options_async(workspace, dataset_name, request, headers, runtime)

    def get_addon_with_options(
        self,
        addon_name: str,
        request: main_models.GetAddonRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAddon',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons/{DaraURL.percent_encode(addon_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_addon_with_options_async(
        self,
        addon_name: str,
        request: main_models.GetAddonRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAddon',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons/{DaraURL.percent_encode(addon_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_addon(
        self,
        addon_name: str,
        request: main_models.GetAddonRequest,
    ) -> main_models.GetAddonResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_addon_with_options(addon_name, request, headers, runtime)

    async def get_addon_async(
        self,
        addon_name: str,
        request: main_models.GetAddonRequest,
    ) -> main_models.GetAddonResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_addon_with_options_async(addon_name, request, headers, runtime)

    def get_addon_code_template_with_options(
        self,
        addon_name: str,
        request: main_models.GetAddonCodeTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonCodeTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.environment_type):
            query['environmentType'] = request.environment_type
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAddonCodeTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons/{DaraURL.percent_encode(addon_name)}/alert-code-template',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonCodeTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_addon_code_template_with_options_async(
        self,
        addon_name: str,
        request: main_models.GetAddonCodeTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonCodeTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.environment_type):
            query['environmentType'] = request.environment_type
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAddonCodeTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons/{DaraURL.percent_encode(addon_name)}/alert-code-template',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonCodeTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_addon_code_template(
        self,
        addon_name: str,
        request: main_models.GetAddonCodeTemplateRequest,
    ) -> main_models.GetAddonCodeTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_addon_code_template_with_options(addon_name, request, headers, runtime)

    async def get_addon_code_template_async(
        self,
        addon_name: str,
        request: main_models.GetAddonCodeTemplateRequest,
    ) -> main_models.GetAddonCodeTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_addon_code_template_with_options_async(addon_name, request, headers, runtime)

    def get_addon_release_with_options(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.GetAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonReleaseResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases/{DaraURL.percent_encode(release_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonReleaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_addon_release_with_options_async(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.GetAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonReleaseResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases/{DaraURL.percent_encode(release_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonReleaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_addon_release(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.GetAddonReleaseRequest,
    ) -> main_models.GetAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_addon_release_with_options(release_name, policy_id, request, headers, runtime)

    async def get_addon_release_async(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.GetAddonReleaseRequest,
    ) -> main_models.GetAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_addon_release_with_options_async(release_name, policy_id, request, headers, runtime)

    def get_addon_schema_with_options(
        self,
        addon_name: str,
        request: main_models.GetAddonSchemaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonSchemaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.api_version):
            query['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.environment_type):
            query['environmentType'] = request.environment_type
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAddonSchema',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons/{DaraURL.percent_encode(addon_name)}/schema',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonSchemaResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_addon_schema_with_options_async(
        self,
        addon_name: str,
        request: main_models.GetAddonSchemaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAddonSchemaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.api_version):
            query['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.environment_type):
            query['environmentType'] = request.environment_type
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAddonSchema',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons/{DaraURL.percent_encode(addon_name)}/schema',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAddonSchemaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_addon_schema(
        self,
        addon_name: str,
        request: main_models.GetAddonSchemaRequest,
    ) -> main_models.GetAddonSchemaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_addon_schema_with_options(addon_name, request, headers, runtime)

    async def get_addon_schema_async(
        self,
        addon_name: str,
        request: main_models.GetAddonSchemaRequest,
    ) -> main_models.GetAddonSchemaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_addon_schema_with_options_async(addon_name, request, headers, runtime)

    def get_agg_task_group_with_options(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.GetAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAggTaskGroupResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAggTaskGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agg_task_group_with_options_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.GetAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAggTaskGroupResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAggTaskGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agg_task_group(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.GetAggTaskGroupRequest,
    ) -> main_models.GetAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_agg_task_group_with_options(instance_id, group_id, request, headers, runtime)

    async def get_agg_task_group_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.GetAggTaskGroupRequest,
    ) -> main_models.GetAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_agg_task_group_with_options_async(instance_id, group_id, request, headers, runtime)

    def get_alert_action_with_options(
        self,
        alert_action_id: str,
        request: main_models.GetAlertActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAlertActionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAlertAction',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertAction/{DaraURL.percent_encode(alert_action_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAlertActionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_alert_action_with_options_async(
        self,
        alert_action_id: str,
        request: main_models.GetAlertActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAlertActionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAlertAction',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertAction/{DaraURL.percent_encode(alert_action_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAlertActionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_alert_action(
        self,
        alert_action_id: str,
        request: main_models.GetAlertActionRequest,
    ) -> main_models.GetAlertActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_alert_action_with_options(alert_action_id, request, headers, runtime)

    async def get_alert_action_async(
        self,
        alert_action_id: str,
        request: main_models.GetAlertActionRequest,
    ) -> main_models.GetAlertActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_alert_action_with_options_async(alert_action_id, request, headers, runtime)

    def get_alert_event_integration_policy_with_options(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.GetAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAlertEventIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_alert_event_integration_policy_with_options_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.GetAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAlertEventIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_alert_event_integration_policy(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.GetAlertEventIntegrationPolicyRequest,
    ) -> main_models.GetAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_alert_event_integration_policy_with_options(alert_event_integration_policy_id, request, headers, runtime)

    async def get_alert_event_integration_policy_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.GetAlertEventIntegrationPolicyRequest,
    ) -> main_models.GetAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_alert_event_integration_policy_with_options_async(alert_event_integration_policy_id, request, headers, runtime)

    def get_biz_trace_with_options(
        self,
        biz_trace_id: str,
        request: main_models.GetBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetBizTraceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace/{DaraURL.percent_encode(biz_trace_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBizTraceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_biz_trace_with_options_async(
        self,
        biz_trace_id: str,
        request: main_models.GetBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetBizTraceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace/{DaraURL.percent_encode(biz_trace_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBizTraceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_biz_trace(
        self,
        biz_trace_id: str,
        request: main_models.GetBizTraceRequest,
    ) -> main_models.GetBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_biz_trace_with_options(biz_trace_id, request, headers, runtime)

    async def get_biz_trace_async(
        self,
        biz_trace_id: str,
        request: main_models.GetBizTraceRequest,
    ) -> main_models.GetBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_biz_trace_with_options_async(biz_trace_id, request, headers, runtime)

    def get_cloud_resource_with_options(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCloudResourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCloudResource',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCloudResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_cloud_resource_with_options_async(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCloudResourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCloudResource',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCloudResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_cloud_resource(self) -> main_models.GetCloudResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_cloud_resource_with_options(headers, runtime)

    async def get_cloud_resource_async(self) -> main_models.GetCloudResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_cloud_resource_with_options_async(headers, runtime)

    def get_cloud_resource_data_with_options(
        self,
        request: main_models.GetCloudResourceDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCloudResourceDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCloudResourceData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource/data',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCloudResourceDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_cloud_resource_data_with_options_async(
        self,
        request: main_models.GetCloudResourceDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCloudResourceDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCloudResourceData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cloudresource/data',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCloudResourceDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_cloud_resource_data(
        self,
        request: main_models.GetCloudResourceDataRequest,
    ) -> main_models.GetCloudResourceDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_cloud_resource_data_with_options(request, headers, runtime)

    async def get_cloud_resource_data_async(
        self,
        request: main_models.GetCloudResourceDataRequest,
    ) -> main_models.GetCloudResourceDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_cloud_resource_data_with_options_async(request, headers, runtime)

    def get_cms_service_with_options(
        self,
        request: main_models.GetCmsServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCmsServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product):
            query['product'] = request.product
        if not DaraCore.is_null(request.service):
            query['service'] = request.service
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCmsService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cmsservice',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCmsServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_cms_service_with_options_async(
        self,
        request: main_models.GetCmsServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCmsServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product):
            query['product'] = request.product
        if not DaraCore.is_null(request.service):
            query['service'] = request.service
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCmsService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cmsservice',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCmsServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_cms_service(
        self,
        request: main_models.GetCmsServiceRequest,
    ) -> main_models.GetCmsServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_cms_service_with_options(request, headers, runtime)

    async def get_cms_service_async(
        self,
        request: main_models.GetCmsServiceRequest,
    ) -> main_models.GetCmsServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_cms_service_with_options_async(request, headers, runtime)

    def get_context_with_options(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.GetContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetContextResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.formatted):
            query['formatted'] = request.formatted
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/{DaraURL.percent_encode(context_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.GetContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetContextResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.formatted):
            query['formatted'] = request.formatted
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/{DaraURL.percent_encode(context_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.GetContextRequest,
    ) -> main_models.GetContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_context_with_options(workspace, context_store_name, context_id, request, headers, runtime)

    async def get_context_async(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.GetContextRequest,
    ) -> main_models.GetContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_context_with_options_async(workspace, context_store_name, context_id, request, headers, runtime)

    def get_context_store_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.GetContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetContextStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_store_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.GetContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetContextStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_store(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.GetContextStoreRequest,
    ) -> main_models.GetContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_context_store_with_options(workspace, context_store_name, request, headers, runtime)

    async def get_context_store_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.GetContextStoreRequest,
    ) -> main_models.GetContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_context_store_with_options_async(workspace, context_store_name, request, headers, runtime)

    def get_data_pipeline_with_options(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDataPipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDataPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_data_pipeline_with_options_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDataPipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDataPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_data_pipeline(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetDataPipelineRequest,
    ) -> main_models.GetDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_data_pipeline_with_options(workspace, pipeline_name, request, headers, runtime)

    async def get_data_pipeline_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetDataPipelineRequest,
    ) -> main_models.GetDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_data_pipeline_with_options_async(workspace, pipeline_name, request, headers, runtime)

    def get_dataset_with_options(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDatasetResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDatasetResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_dataset_with_options_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDatasetResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDatasetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_dataset(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
    ) -> main_models.GetDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_dataset_with_options(workspace, dataset_name, request, headers, runtime)

    async def get_dataset_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
    ) -> main_models.GetDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_dataset_with_options_async(workspace, dataset_name, request, headers, runtime)

    def get_delivery_task_with_options(
        self,
        task_id: str,
        request: main_models.GetDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDeliveryTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-task/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDeliveryTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_delivery_task_with_options_async(
        self,
        task_id: str,
        request: main_models.GetDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDeliveryTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-task/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDeliveryTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_delivery_task(
        self,
        task_id: str,
        request: main_models.GetDeliveryTaskRequest,
    ) -> main_models.GetDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_delivery_task_with_options(task_id, request, headers, runtime)

    async def get_delivery_task_async(
        self,
        task_id: str,
        request: main_models.GetDeliveryTaskRequest,
    ) -> main_models.GetDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_delivery_task_with_options_async(task_id, request, headers, runtime)

    def get_digital_employee_skill_with_options(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_digital_employee_skill_with_options_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_digital_employee_skill(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetDigitalEmployeeSkillRequest,
    ) -> main_models.GetDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_digital_employee_skill_with_options(name, skill_name, request, headers, runtime)

    async def get_digital_employee_skill_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetDigitalEmployeeSkillRequest,
    ) -> main_models.GetDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_digital_employee_skill_with_options_async(name, skill_name, request, headers, runtime)

    def get_entity_portrait_with_options(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityPortraitResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dims):
            query['dims'] = request.dims
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityPortraitResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_entity_portrait_with_options_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityPortraitResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dims):
            query['dims'] = request.dims
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityPortraitResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_entity_portrait(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitRequest,
    ) -> main_models.GetEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_entity_portrait_with_options(workspace, entity_type, entity_id, request, headers, runtime)

    async def get_entity_portrait_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitRequest,
    ) -> main_models.GetEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_entity_portrait_with_options_async(workspace, entity_type, entity_id, request, headers, runtime)

    def get_entity_portrait_graph_with_options(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitGraphRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityPortraitGraphResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dimension):
            query['dimension'] = request.dimension
        if not DaraCore.is_null(request.fact_type):
            query['factType'] = request.fact_type
        if not DaraCore.is_null(request.limit):
            query['limit'] = request.limit
        if not DaraCore.is_null(request.q):
            query['q'] = request.q
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEntityPortraitGraph',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/graph',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityPortraitGraphResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_entity_portrait_graph_with_options_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitGraphRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityPortraitGraphResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dimension):
            query['dimension'] = request.dimension
        if not DaraCore.is_null(request.fact_type):
            query['factType'] = request.fact_type
        if not DaraCore.is_null(request.limit):
            query['limit'] = request.limit
        if not DaraCore.is_null(request.q):
            query['q'] = request.q
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEntityPortraitGraph',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/graph',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityPortraitGraphResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_entity_portrait_graph(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitGraphRequest,
    ) -> main_models.GetEntityPortraitGraphResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_entity_portrait_graph_with_options(workspace, entity_type, entity_id, request, headers, runtime)

    async def get_entity_portrait_graph_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitGraphRequest,
    ) -> main_models.GetEntityPortraitGraphResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_entity_portrait_graph_with_options_async(workspace, entity_type, entity_id, request, headers, runtime)

    def get_entity_portrait_status_with_options(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityPortraitStatusResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEntityPortraitStatus',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/status',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityPortraitStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_entity_portrait_status_with_options_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityPortraitStatusResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEntityPortraitStatus',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/status',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityPortraitStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_entity_portrait_status(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitStatusRequest,
    ) -> main_models.GetEntityPortraitStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_entity_portrait_status_with_options(workspace, entity_type, entity_id, request, headers, runtime)

    async def get_entity_portrait_status_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.GetEntityPortraitStatusRequest,
    ) -> main_models.GetEntityPortraitStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_entity_portrait_status_with_options_async(workspace, entity_type, entity_id, request, headers, runtime)

    def get_entity_store_with_options(
        self,
        workspace_name: str,
        request: main_models.GetEntityStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEntityStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}/entitystore',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_entity_store_with_options_async(
        self,
        workspace_name: str,
        request: main_models.GetEntityStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEntityStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}/entitystore',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_entity_store(
        self,
        workspace_name: str,
        request: main_models.GetEntityStoreRequest,
    ) -> main_models.GetEntityStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_entity_store_with_options(workspace_name, request, headers, runtime)

    async def get_entity_store_async(
        self,
        workspace_name: str,
        request: main_models.GetEntityStoreRequest,
    ) -> main_models.GetEntityStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_entity_store_with_options_async(workspace_name, request, headers, runtime)

    def get_entity_store_data_with_options(
        self,
        workspace: str,
        request: main_models.GetEntityStoreDataRequest,
        headers: main_models.GetEntityStoreDataHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityStoreDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.accept_encoding):
            real_headers['acceptEncoding'] = str(headers.accept_encoding)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetEntityStoreData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/entitiesAndRelations',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityStoreDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_entity_store_data_with_options_async(
        self,
        workspace: str,
        request: main_models.GetEntityStoreDataRequest,
        headers: main_models.GetEntityStoreDataHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.GetEntityStoreDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.accept_encoding):
            real_headers['acceptEncoding'] = str(headers.accept_encoding)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetEntityStoreData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/entitiesAndRelations',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEntityStoreDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_entity_store_data(
        self,
        workspace: str,
        request: main_models.GetEntityStoreDataRequest,
    ) -> main_models.GetEntityStoreDataResponse:
        runtime = RuntimeOptions()
        headers = main_models.GetEntityStoreDataHeaders()
        return self.get_entity_store_data_with_options(workspace, request, headers, runtime)

    async def get_entity_store_data_async(
        self,
        workspace: str,
        request: main_models.GetEntityStoreDataRequest,
    ) -> main_models.GetEntityStoreDataResponse:
        runtime = RuntimeOptions()
        headers = main_models.GetEntityStoreDataHeaders()
        return await self.get_entity_store_data_with_options_async(workspace, request, headers, runtime)

    def get_incident_with_options(
        self,
        uuid: str,
        request: main_models.GetIncidentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIncidentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIncident',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/incident/{DaraURL.percent_encode(uuid)}/get',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIncidentResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_incident_with_options_async(
        self,
        uuid: str,
        request: main_models.GetIncidentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIncidentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIncident',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/incident/{DaraURL.percent_encode(uuid)}/get',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIncidentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_incident(
        self,
        uuid: str,
        request: main_models.GetIncidentRequest,
    ) -> main_models.GetIncidentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_incident_with_options(uuid, request, headers, runtime)

    async def get_incident_async(
        self,
        uuid: str,
        request: main_models.GetIncidentRequest,
    ) -> main_models.GetIncidentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_incident_with_options_async(uuid, request, headers, runtime)

    def get_integration_policy_with_options(
        self,
        policy_id: str,
        request: main_models.GetIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIntegrationPolicyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_integration_policy_with_options_async(
        self,
        policy_id: str,
        request: main_models.GetIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIntegrationPolicyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_integration_policy(
        self,
        policy_id: str,
        request: main_models.GetIntegrationPolicyRequest,
    ) -> main_models.GetIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_integration_policy_with_options(policy_id, request, headers, runtime)

    async def get_integration_policy_async(
        self,
        policy_id: str,
        request: main_models.GetIntegrationPolicyRequest,
    ) -> main_models.GetIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_integration_policy_with_options_async(policy_id, request, headers, runtime)

    def get_integration_version_for_cswith_options(
        self,
        request: main_models.GetIntegrationVersionForCSRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIntegrationVersionForCSResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cluster_id):
            query['clusterId'] = request.cluster_id
        if not DaraCore.is_null(request.cluster_type):
            query['clusterType'] = request.cluster_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIntegrationVersionForCS',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-version/cs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIntegrationVersionForCSResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_integration_version_for_cswith_options_async(
        self,
        request: main_models.GetIntegrationVersionForCSRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIntegrationVersionForCSResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cluster_id):
            query['clusterId'] = request.cluster_id
        if not DaraCore.is_null(request.cluster_type):
            query['clusterType'] = request.cluster_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIntegrationVersionForCS',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-version/cs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIntegrationVersionForCSResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_integration_version_for_cs(
        self,
        request: main_models.GetIntegrationVersionForCSRequest,
    ) -> main_models.GetIntegrationVersionForCSResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_integration_version_for_cswith_options(request, headers, runtime)

    async def get_integration_version_for_cs_async(
        self,
        request: main_models.GetIntegrationVersionForCSRequest,
    ) -> main_models.GetIntegrationVersionForCSResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_integration_version_for_cswith_options_async(request, headers, runtime)

    def get_maintain_window_with_options(
        self,
        maintain_window_id: str,
        request: main_models.GetMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaintainWindowResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_maintain_window_with_options_async(
        self,
        maintain_window_id: str,
        request: main_models.GetMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaintainWindowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_maintain_window(
        self,
        maintain_window_id: str,
        request: main_models.GetMaintainWindowRequest,
    ) -> main_models.GetMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_maintain_window_with_options(maintain_window_id, request, headers, runtime)

    async def get_maintain_window_async(
        self,
        maintain_window_id: str,
        request: main_models.GetMaintainWindowRequest,
    ) -> main_models.GetMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_maintain_window_with_options_async(maintain_window_id, request, headers, runtime)

    def get_managed_collector_with_options(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.GetManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetManagedCollectorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.include_config):
            query['includeConfig'] = request.include_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/{DaraURL.percent_encode(collector_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetManagedCollectorResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_managed_collector_with_options_async(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.GetManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetManagedCollectorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.include_config):
            query['includeConfig'] = request.include_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/{DaraURL.percent_encode(collector_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetManagedCollectorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_managed_collector(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.GetManagedCollectorRequest,
    ) -> main_models.GetManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_managed_collector_with_options(workspace, collector_id, request, headers, runtime)

    async def get_managed_collector_async(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.GetManagedCollectorRequest,
    ) -> main_models.GetManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_managed_collector_with_options_async(workspace, collector_id, request, headers, runtime)

    def get_memories_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoriesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.filters):
            body['filters'] = request.filters
        if not DaraCore.is_null(request.page):
            body['page'] = request.page
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.run_id):
            body['runId'] = request.run_id
        if not DaraCore.is_null(request.user_id):
            body['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_memories_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoriesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.filters):
            body['filters'] = request.filters
        if not DaraCore.is_null(request.page):
            body['page'] = request.page
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.run_id):
            body['runId'] = request.run_id
        if not DaraCore.is_null(request.user_id):
            body['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_memories(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoriesRequest,
    ) -> main_models.GetMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_memories_with_options(workspace, memory_store_name, request, headers, runtime)

    async def get_memories_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoriesRequest,
    ) -> main_models.GetMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_memories_with_options_async(workspace, memory_store_name, request, headers, runtime)

    def get_memory_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoryResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMemory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_memory_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoryResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMemory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_memory(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryRequest,
    ) -> main_models.GetMemoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_memory_with_options(workspace, memory_store_name, memory_id, request, headers, runtime)

    async def get_memory_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryRequest,
    ) -> main_models.GetMemoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_memory_with_options_async(workspace, memory_store_name, memory_id, request, headers, runtime)

    def get_memory_history_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryHistoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoryHistoryResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMemoryHistory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}/history',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoryHistoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_memory_history_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryHistoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoryHistoryResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMemoryHistory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}/history',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoryHistoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_memory_history(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryHistoryRequest,
    ) -> main_models.GetMemoryHistoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_memory_history_with_options(workspace, memory_store_name, memory_id, request, headers, runtime)

    async def get_memory_history_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.GetMemoryHistoryRequest,
    ) -> main_models.GetMemoryHistoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_memory_history_with_options_async(workspace, memory_store_name, memory_id, request, headers, runtime)

    def get_memory_store_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoryStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoryStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_memory_store_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMemoryStoreResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMemoryStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_memory_store(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoryStoreRequest,
    ) -> main_models.GetMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_memory_store_with_options(workspace, memory_store_name, request, headers, runtime)

    async def get_memory_store_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.GetMemoryStoreRequest,
    ) -> main_models.GetMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_memory_store_with_options_async(workspace, memory_store_name, request, headers, runtime)

    def get_notify_policy_with_options(
        self,
        request: main_models.GetNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.uuid):
            query['uuid'] = request.uuid
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetNotifyPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_notify_policy_with_options_async(
        self,
        request: main_models.GetNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.uuid):
            query['uuid'] = request.uuid
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetNotifyPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_notify_policy(
        self,
        request: main_models.GetNotifyPolicyRequest,
    ) -> main_models.GetNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_notify_policy_with_options(request, headers, runtime)

    async def get_notify_policy_async(
        self,
        request: main_models.GetNotifyPolicyRequest,
    ) -> main_models.GetNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_notify_policy_with_options_async(request, headers, runtime)

    def get_notify_strategy_with_options(
        self,
        notify_strategy_id: str,
        request: main_models.GetNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetNotifyStrategyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_notify_strategy_with_options_async(
        self,
        notify_strategy_id: str,
        request: main_models.GetNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetNotifyStrategyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_notify_strategy(
        self,
        notify_strategy_id: str,
        request: main_models.GetNotifyStrategyRequest,
    ) -> main_models.GetNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_notify_strategy_with_options(notify_strategy_id, request, headers, runtime)

    async def get_notify_strategy_async(
        self,
        notify_strategy_id: str,
        request: main_models.GetNotifyStrategyRequest,
    ) -> main_models.GetNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_notify_strategy_with_options_async(notify_strategy_id, request, headers, runtime)

    def get_oncall_schedule_with_options(
        self,
        oncall_schedule_id: str,
        request: main_models.GetOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOncallScheduleResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOncallScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_oncall_schedule_with_options_async(
        self,
        oncall_schedule_id: str,
        request: main_models.GetOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOncallScheduleResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOncallScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_oncall_schedule(
        self,
        oncall_schedule_id: str,
        request: main_models.GetOncallScheduleRequest,
    ) -> main_models.GetOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_oncall_schedule_with_options(oncall_schedule_id, request, headers, runtime)

    async def get_oncall_schedule_async(
        self,
        oncall_schedule_id: str,
        request: main_models.GetOncallScheduleRequest,
    ) -> main_models.GetOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_oncall_schedule_with_options_async(oncall_schedule_id, request, headers, runtime)

    def get_pipeline_with_options(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_pipeline_with_options_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_pipeline(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetPipelineRequest,
    ) -> main_models.GetPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_pipeline_with_options(workspace, pipeline_name, request, headers, runtime)

    async def get_pipeline_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.GetPipelineRequest,
    ) -> main_models.GetPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_pipeline_with_options_async(workspace, pipeline_name, request, headers, runtime)

    def get_prometheus_instance_with_options(
        self,
        prometheus_instance_id: str,
        request: main_models.GetPrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPrometheusInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPrometheusInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_prometheus_instance_with_options_async(
        self,
        prometheus_instance_id: str,
        request: main_models.GetPrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPrometheusInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPrometheusInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_prometheus_instance(
        self,
        prometheus_instance_id: str,
        request: main_models.GetPrometheusInstanceRequest,
    ) -> main_models.GetPrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_prometheus_instance_with_options(prometheus_instance_id, request, headers, runtime)

    async def get_prometheus_instance_async(
        self,
        prometheus_instance_id: str,
        request: main_models.GetPrometheusInstanceRequest,
    ) -> main_models.GetPrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_prometheus_instance_with_options_async(prometheus_instance_id, request, headers, runtime)

    def get_prometheus_user_setting_with_options(
        self,
        request: main_models.GetPrometheusUserSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPrometheusUserSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPrometheusUserSetting',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-user-setting',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPrometheusUserSettingResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_prometheus_user_setting_with_options_async(
        self,
        request: main_models.GetPrometheusUserSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPrometheusUserSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPrometheusUserSetting',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-user-setting',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPrometheusUserSettingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_prometheus_user_setting(
        self,
        request: main_models.GetPrometheusUserSettingRequest,
    ) -> main_models.GetPrometheusUserSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_prometheus_user_setting_with_options(request, headers, runtime)

    async def get_prometheus_user_setting_async(
        self,
        request: main_models.GetPrometheusUserSettingRequest,
    ) -> main_models.GetPrometheusUserSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_prometheus_user_setting_with_options_async(request, headers, runtime)

    def get_prometheus_view_with_options(
        self,
        prometheus_view_id: str,
        request: main_models.GetPrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPrometheusViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views/{DaraURL.percent_encode(prometheus_view_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPrometheusViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_prometheus_view_with_options_async(
        self,
        prometheus_view_id: str,
        request: main_models.GetPrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPrometheusViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views/{DaraURL.percent_encode(prometheus_view_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPrometheusViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_prometheus_view(
        self,
        prometheus_view_id: str,
        request: main_models.GetPrometheusViewRequest,
    ) -> main_models.GetPrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_prometheus_view_with_options(prometheus_view_id, request, headers, runtime)

    async def get_prometheus_view_async(
        self,
        prometheus_view_id: str,
        request: main_models.GetPrometheusViewRequest,
    ) -> main_models.GetPrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_prometheus_view_with_options_async(prometheus_view_id, request, headers, runtime)

    def get_rum_symbol_file_params_with_options(
        self,
        request: main_models.GetRumSymbolFileParamsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRumSymbolFileParamsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.debug_id):
            body['debugId'] = request.debug_id
        if not DaraCore.is_null(request.file_kind):
            body['fileKind'] = request.file_kind
        if not DaraCore.is_null(request.file_name):
            body['fileName'] = request.file_name
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRumSymbolFileParams',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolFile/upload/policies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRumSymbolFileParamsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_rum_symbol_file_params_with_options_async(
        self,
        request: main_models.GetRumSymbolFileParamsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRumSymbolFileParamsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.debug_id):
            body['debugId'] = request.debug_id
        if not DaraCore.is_null(request.file_kind):
            body['fileKind'] = request.file_kind
        if not DaraCore.is_null(request.file_name):
            body['fileName'] = request.file_name
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRumSymbolFileParams',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolFile/upload/policies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRumSymbolFileParamsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_rum_symbol_file_params(
        self,
        request: main_models.GetRumSymbolFileParamsRequest,
    ) -> main_models.GetRumSymbolFileParamsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_rum_symbol_file_params_with_options(request, headers, runtime)

    async def get_rum_symbol_file_params_async(
        self,
        request: main_models.GetRumSymbolFileParamsRequest,
    ) -> main_models.GetRumSymbolFileParamsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_rum_symbol_file_params_with_options_async(request, headers, runtime)

    def get_rum_symbol_files_with_options(
        self,
        request: main_models.GetRumSymbolFilesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRumSymbolFilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.artifact_type):
            body['artifactType'] = request.artifact_type
        if not DaraCore.is_null(request.keywords):
            body['keywords'] = request.keywords
        if not DaraCore.is_null(request.next_token):
            body['nextToken'] = request.next_token
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.platform):
            body['platform'] = request.platform
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRumSymbolFiles',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolFiles/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRumSymbolFilesResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_rum_symbol_files_with_options_async(
        self,
        request: main_models.GetRumSymbolFilesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRumSymbolFilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.artifact_type):
            body['artifactType'] = request.artifact_type
        if not DaraCore.is_null(request.keywords):
            body['keywords'] = request.keywords
        if not DaraCore.is_null(request.next_token):
            body['nextToken'] = request.next_token
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.platform):
            body['platform'] = request.platform
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRumSymbolFiles',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolFiles/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRumSymbolFilesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_rum_symbol_files(
        self,
        request: main_models.GetRumSymbolFilesRequest,
    ) -> main_models.GetRumSymbolFilesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_rum_symbol_files_with_options(request, headers, runtime)

    async def get_rum_symbol_files_async(
        self,
        request: main_models.GetRumSymbolFilesRequest,
    ) -> main_models.GetRumSymbolFilesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_rum_symbol_files_with_options_async(request, headers, runtime)

    def get_rum_symbolic_stack_with_options(
        self,
        request: main_models.GetRumSymbolicStackRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRumSymbolicStackResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.file_info):
            body['fileInfo'] = request.file_info
        if not DaraCore.is_null(request.images):
            body['images'] = request.images
        if not DaraCore.is_null(request.pid):
            body['pid'] = request.pid
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.stack):
            body['stack'] = request.stack
        if not DaraCore.is_null(request.stack_type):
            body['stackType'] = request.stack_type
        if not DaraCore.is_null(request.thread_id):
            body['threadId'] = request.thread_id
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRumSymbolicStack',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolic',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRumSymbolicStackResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_rum_symbolic_stack_with_options_async(
        self,
        request: main_models.GetRumSymbolicStackRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRumSymbolicStackResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.file_info):
            body['fileInfo'] = request.file_info
        if not DaraCore.is_null(request.images):
            body['images'] = request.images
        if not DaraCore.is_null(request.pid):
            body['pid'] = request.pid
        if not DaraCore.is_null(request.service_id):
            body['serviceId'] = request.service_id
        if not DaraCore.is_null(request.stack):
            body['stack'] = request.stack
        if not DaraCore.is_null(request.stack_type):
            body['stackType'] = request.stack_type
        if not DaraCore.is_null(request.thread_id):
            body['threadId'] = request.thread_id
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRumSymbolicStack',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/rum/symbolic',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRumSymbolicStackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_rum_symbolic_stack(
        self,
        request: main_models.GetRumSymbolicStackRequest,
    ) -> main_models.GetRumSymbolicStackResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_rum_symbolic_stack_with_options(request, headers, runtime)

    async def get_rum_symbolic_stack_async(
        self,
        request: main_models.GetRumSymbolicStackRequest,
    ) -> main_models.GetRumSymbolicStackResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_rum_symbolic_stack_with_options_async(request, headers, runtime)

    def get_service_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRequest,
    ) -> main_models.GetServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_service_with_options(workspace, service_id, request, headers, runtime)

    async def get_service_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRequest,
    ) -> main_models.GetServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_service_with_options_async(workspace, service_id, request, headers, runtime)

    def get_service_dictionary_with_options(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceDictionaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceDictionaryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.meta_keys):
            body['metaKeys'] = request.meta_keys
        if not DaraCore.is_null(request.meta_type):
            body['metaType'] = request.meta_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceDictionary',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-dictionary/{DaraURL.percent_encode(type)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceDictionaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_dictionary_with_options_async(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceDictionaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceDictionaryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.meta_keys):
            body['metaKeys'] = request.meta_keys
        if not DaraCore.is_null(request.meta_type):
            body['metaType'] = request.meta_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceDictionary',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-dictionary/{DaraURL.percent_encode(type)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceDictionaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service_dictionary(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceDictionaryRequest,
    ) -> main_models.GetServiceDictionaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_service_dictionary_with_options(workspace, type, request, headers, runtime)

    async def get_service_dictionary_async(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceDictionaryRequest,
    ) -> main_models.GetServiceDictionaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_service_dictionary_with_options_async(workspace, type, request, headers, runtime)

    def get_service_observability_with_options(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceObservabilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceObservabilityResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetServiceObservability',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-observability/{DaraURL.percent_encode(type)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceObservabilityResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_observability_with_options_async(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceObservabilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceObservabilityResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetServiceObservability',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-observability/{DaraURL.percent_encode(type)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceObservabilityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service_observability(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceObservabilityRequest,
    ) -> main_models.GetServiceObservabilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_service_observability_with_options(workspace, type, request, headers, runtime)

    async def get_service_observability_async(
        self,
        workspace: str,
        type: str,
        request: main_models.GetServiceObservabilityRequest,
    ) -> main_models.GetServiceObservabilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_service_observability_with_options_async(workspace, type, request, headers, runtime)

    def get_service_record_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceRecordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.record_type):
            query['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceRecordResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_record_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceRecordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.record_type):
            query['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceRecordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service_record(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRecordRequest,
    ) -> main_models.GetServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_service_record_with_options(workspace, service_id, request, headers, runtime)

    async def get_service_record_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.GetServiceRecordRequest,
    ) -> main_models.GetServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_service_record_with_options_async(workspace, service_id, request, headers, runtime)

    def get_service_task_with_options(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.GetServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/task/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_task_with_options_async(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.GetServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/task/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service_task(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.GetServiceTaskRequest,
    ) -> main_models.GetServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_service_task_with_options(workspace, service_id, task_id, request, headers, runtime)

    async def get_service_task_async(
        self,
        workspace: str,
        service_id: str,
        task_id: str,
        request: main_models.GetServiceTaskRequest,
    ) -> main_models.GetServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_service_task_with_options_async(workspace, service_id, task_id, request, headers, runtime)

    def get_subscription_with_options(
        self,
        subscription_id: str,
        request: main_models.GetSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_subscription_with_options_async(
        self,
        subscription_id: str,
        request: main_models.GetSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_subscription(
        self,
        subscription_id: str,
        request: main_models.GetSubscriptionRequest,
    ) -> main_models.GetSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_subscription_with_options(subscription_id, request, headers, runtime)

    async def get_subscription_async(
        self,
        subscription_id: str,
        request: main_models.GetSubscriptionRequest,
    ) -> main_models.GetSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_subscription_with_options_async(subscription_id, request, headers, runtime)

    def get_thread_data_with_options(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetThreadDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetThreadData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}/data',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetThreadDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_thread_data_with_options_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetThreadDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetThreadData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}/data',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetThreadDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_thread_data(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadDataRequest,
    ) -> main_models.GetThreadDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_thread_data_with_options(name, thread_id, request, headers, runtime)

    async def get_thread_data_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadDataRequest,
    ) -> main_models.GetThreadDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_thread_data_with_options_async(name, thread_id, request, headers, runtime)

    def get_umodel_with_options(
        self,
        workspace: str,
        request: main_models.GetUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUmodelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUmodelResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_umodel_with_options_async(
        self,
        workspace: str,
        request: main_models.GetUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUmodelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUmodelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_umodel(
        self,
        workspace: str,
        request: main_models.GetUmodelRequest,
    ) -> main_models.GetUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_umodel_with_options(workspace, request, headers, runtime)

    async def get_umodel_async(
        self,
        workspace: str,
        request: main_models.GetUmodelRequest,
    ) -> main_models.GetUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_umodel_with_options_async(workspace, request, headers, runtime)

    def get_umodel_common_schema_ref_with_options(
        self,
        workspace: str,
        request: main_models.GetUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUmodelCommonSchemaRefResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUmodelCommonSchemaRef',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/common-schema-ref',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUmodelCommonSchemaRefResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_umodel_common_schema_ref_with_options_async(
        self,
        workspace: str,
        request: main_models.GetUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUmodelCommonSchemaRefResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUmodelCommonSchemaRef',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/common-schema-ref',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUmodelCommonSchemaRefResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_umodel_common_schema_ref(
        self,
        workspace: str,
        request: main_models.GetUmodelCommonSchemaRefRequest,
    ) -> main_models.GetUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_umodel_common_schema_ref_with_options(workspace, request, headers, runtime)

    async def get_umodel_common_schema_ref_async(
        self,
        workspace: str,
        request: main_models.GetUmodelCommonSchemaRefRequest,
    ) -> main_models.GetUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_umodel_common_schema_ref_with_options_async(workspace, request, headers, runtime)

    def get_umodel_data_with_options(
        self,
        workspace: str,
        request: main_models.GetUmodelDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUmodelDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.method):
            query['method'] = request.method
        body = {}
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUmodelData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/graph',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUmodelDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_umodel_data_with_options_async(
        self,
        workspace: str,
        request: main_models.GetUmodelDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUmodelDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.method):
            query['method'] = request.method
        body = {}
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUmodelData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/graph',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUmodelDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_umodel_data(
        self,
        workspace: str,
        request: main_models.GetUmodelDataRequest,
    ) -> main_models.GetUmodelDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_umodel_data_with_options(workspace, request, headers, runtime)

    async def get_umodel_data_async(
        self,
        workspace: str,
        request: main_models.GetUmodelDataRequest,
    ) -> main_models.GetUmodelDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_umodel_data_with_options_async(workspace, request, headers, runtime)

    def get_workspace_with_options(
        self,
        workspace_name: str,
        request: main_models.GetWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_workspace_with_options_async(
        self,
        workspace_name: str,
        request: main_models.GetWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_workspace(
        self,
        workspace_name: str,
        request: main_models.GetWorkspaceRequest,
    ) -> main_models.GetWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_workspace_with_options(workspace_name, request, headers, runtime)

    async def get_workspace_async(
        self,
        workspace_name: str,
        request: main_models.GetWorkspaceRequest,
    ) -> main_models.GetWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_workspace_with_options_async(workspace_name, request, headers, runtime)

    def list_addon_releases_with_options(
        self,
        policy_id: str,
        request: main_models.ListAddonReleasesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAddonReleasesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.parent_addon_release_id):
            query['parentAddonReleaseId'] = request.parent_addon_release_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAddonReleases',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAddonReleasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_addon_releases_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListAddonReleasesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAddonReleasesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.parent_addon_release_id):
            query['parentAddonReleaseId'] = request.parent_addon_release_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAddonReleases',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAddonReleasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_addon_releases(
        self,
        policy_id: str,
        request: main_models.ListAddonReleasesRequest,
    ) -> main_models.ListAddonReleasesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_addon_releases_with_options(policy_id, request, headers, runtime)

    async def list_addon_releases_async(
        self,
        policy_id: str,
        request: main_models.ListAddonReleasesRequest,
    ) -> main_models.ListAddonReleasesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_addon_releases_with_options_async(policy_id, request, headers, runtime)

    def list_addons_with_options(
        self,
        request: main_models.ListAddonsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAddonsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.api_version):
            query['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.category):
            query['category'] = request.category
        if not DaraCore.is_null(request.regexp):
            query['regexp'] = request.regexp
        if not DaraCore.is_null(request.search):
            query['search'] = request.search
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAddons',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAddonsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_addons_with_options_async(
        self,
        request: main_models.ListAddonsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAddonsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.api_version):
            query['apiVersion'] = request.api_version
        if not DaraCore.is_null(request.category):
            query['category'] = request.category
        if not DaraCore.is_null(request.regexp):
            query['regexp'] = request.regexp
        if not DaraCore.is_null(request.search):
            query['search'] = request.search
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAddons',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/addons',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAddonsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_addons(
        self,
        request: main_models.ListAddonsRequest,
    ) -> main_models.ListAddonsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_addons_with_options(request, headers, runtime)

    async def list_addons_async(
        self,
        request: main_models.ListAddonsRequest,
    ) -> main_models.ListAddonsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_addons_with_options_async(request, headers, runtime)

    def list_agg_task_groups_with_options(
        self,
        instance_id: str,
        tmp_req: main_models.ListAggTaskGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAggTaskGroupsResponse:
        tmp_req.validate()
        request = main_models.ListAggTaskGroupsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_agg_task_group_ids):
            query['filterAggTaskGroupIds'] = request.filter_agg_task_group_ids
        if not DaraCore.is_null(request.filter_agg_task_group_names):
            query['filterAggTaskGroupNames'] = request.filter_agg_task_group_names
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.target_prometheus_id):
            query['targetPrometheusId'] = request.target_prometheus_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAggTaskGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAggTaskGroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agg_task_groups_with_options_async(
        self,
        instance_id: str,
        tmp_req: main_models.ListAggTaskGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAggTaskGroupsResponse:
        tmp_req.validate()
        request = main_models.ListAggTaskGroupsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_agg_task_group_ids):
            query['filterAggTaskGroupIds'] = request.filter_agg_task_group_ids
        if not DaraCore.is_null(request.filter_agg_task_group_names):
            query['filterAggTaskGroupNames'] = request.filter_agg_task_group_names
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.target_prometheus_id):
            query['targetPrometheusId'] = request.target_prometheus_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAggTaskGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAggTaskGroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agg_task_groups(
        self,
        instance_id: str,
        request: main_models.ListAggTaskGroupsRequest,
    ) -> main_models.ListAggTaskGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_agg_task_groups_with_options(instance_id, request, headers, runtime)

    async def list_agg_task_groups_async(
        self,
        instance_id: str,
        request: main_models.ListAggTaskGroupsRequest,
    ) -> main_models.ListAggTaskGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_agg_task_groups_with_options_async(instance_id, request, headers, runtime)

    def list_alert_actions_with_options(
        self,
        tmp_req: main_models.ListAlertActionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertActionsResponse:
        tmp_req.validate()
        request = main_models.ListAlertActionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_action_ids):
            request.alert_action_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_action_ids, 'alertActionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_action_ids_shrink):
            query['alertActionIds'] = request.alert_action_ids_shrink
        if not DaraCore.is_null(request.alert_action_name):
            query['alertActionName'] = request.alert_action_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertActions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertActions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertActionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_actions_with_options_async(
        self,
        tmp_req: main_models.ListAlertActionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertActionsResponse:
        tmp_req.validate()
        request = main_models.ListAlertActionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_action_ids):
            request.alert_action_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_action_ids, 'alertActionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_action_ids_shrink):
            query['alertActionIds'] = request.alert_action_ids_shrink
        if not DaraCore.is_null(request.alert_action_name):
            query['alertActionName'] = request.alert_action_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertActions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertActions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertActionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_actions(
        self,
        request: main_models.ListAlertActionsRequest,
    ) -> main_models.ListAlertActionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_actions_with_options(request, headers, runtime)

    async def list_alert_actions_async(
        self,
        request: main_models.ListAlertActionsRequest,
    ) -> main_models.ListAlertActionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_actions_with_options_async(request, headers, runtime)

    def list_alert_event_integration_policies_with_options(
        self,
        request: main_models.ListAlertEventIntegrationPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertEventIntegrationPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.alert_event_integration_policy_id):
            query['alertEventIntegrationPolicyId'] = request.alert_event_integration_policy_id
        if not DaraCore.is_null(request.alert_event_integration_policy_name):
            query['alertEventIntegrationPolicyName'] = request.alert_event_integration_policy_name
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertEventIntegrationPolicies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertEventIntegrationPoliciesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_event_integration_policies_with_options_async(
        self,
        request: main_models.ListAlertEventIntegrationPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertEventIntegrationPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.alert_event_integration_policy_id):
            query['alertEventIntegrationPolicyId'] = request.alert_event_integration_policy_id
        if not DaraCore.is_null(request.alert_event_integration_policy_name):
            query['alertEventIntegrationPolicyName'] = request.alert_event_integration_policy_name
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertEventIntegrationPolicies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertEventIntegrationPoliciesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_event_integration_policies(
        self,
        request: main_models.ListAlertEventIntegrationPoliciesRequest,
    ) -> main_models.ListAlertEventIntegrationPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_event_integration_policies_with_options(request, headers, runtime)

    async def list_alert_event_integration_policies_async(
        self,
        request: main_models.ListAlertEventIntegrationPoliciesRequest,
    ) -> main_models.ListAlertEventIntegrationPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_event_integration_policies_with_options_async(request, headers, runtime)

    def list_alert_histories_with_options(
        self,
        tmp_req: main_models.ListAlertHistoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertHistoriesResponse:
        tmp_req.validate()
        request = main_models.ListAlertHistoriesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.label_filter):
            request.label_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_filter, 'labelFilter', 'json')
        if not DaraCore.is_null(tmp_req.notification_filter):
            request.notification_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.notification_filter, 'notificationFilter', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_history_id):
            query['alertHistoryId'] = request.alert_history_id
        if not DaraCore.is_null(request.alert_rule_id):
            query['alertRuleId'] = request.alert_rule_id
        if not DaraCore.is_null(request.biz_source):
            query['bizSource'] = request.biz_source
        if not DaraCore.is_null(request.cms_namespace):
            query['cmsNamespace'] = request.cms_namespace
        if not DaraCore.is_null(request.cms_product_category):
            query['cmsProductCategory'] = request.cms_product_category
        if not DaraCore.is_null(request.display_name_key_word):
            query['displayNameKeyWord'] = request.display_name_key_word
        if not DaraCore.is_null(request.instance_key):
            query['instanceKey'] = request.instance_key
        if not DaraCore.is_null(request.label_filter_shrink):
            query['labelFilter'] = request.label_filter_shrink
        if not DaraCore.is_null(request.latest_level):
            query['latestLevel'] = request.latest_level
        if not DaraCore.is_null(request.max_level):
            query['maxLevel'] = request.max_level
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.migration_status):
            query['migrationStatus'] = request.migration_status
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.notification_filter_shrink):
            query['notificationFilter'] = request.notification_filter_shrink
        if not DaraCore.is_null(request.observe_relation_type):
            query['observeRelationType'] = request.observe_relation_type
        if not DaraCore.is_null(request.observe_resource_domain):
            query['observeResourceDomain'] = request.observe_resource_domain
        if not DaraCore.is_null(request.observe_resource_global_scope):
            query['observeResourceGlobalScope'] = request.observe_resource_global_scope
        if not DaraCore.is_null(request.observe_resource_instance_id):
            query['observeResourceInstanceId'] = request.observe_resource_instance_id
        if not DaraCore.is_null(request.observe_resource_type):
            query['observeResourceType'] = request.observe_resource_type
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition_key):
            query['partitionKey'] = request.partition_key
        if not DaraCore.is_null(request.start_time_from):
            query['startTimeFrom'] = request.start_time_from
        if not DaraCore.is_null(request.start_time_to):
            query['startTimeTo'] = request.start_time_to
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertHistories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertHistories',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertHistoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_histories_with_options_async(
        self,
        tmp_req: main_models.ListAlertHistoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertHistoriesResponse:
        tmp_req.validate()
        request = main_models.ListAlertHistoriesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.label_filter):
            request.label_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_filter, 'labelFilter', 'json')
        if not DaraCore.is_null(tmp_req.notification_filter):
            request.notification_filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.notification_filter, 'notificationFilter', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_history_id):
            query['alertHistoryId'] = request.alert_history_id
        if not DaraCore.is_null(request.alert_rule_id):
            query['alertRuleId'] = request.alert_rule_id
        if not DaraCore.is_null(request.biz_source):
            query['bizSource'] = request.biz_source
        if not DaraCore.is_null(request.cms_namespace):
            query['cmsNamespace'] = request.cms_namespace
        if not DaraCore.is_null(request.cms_product_category):
            query['cmsProductCategory'] = request.cms_product_category
        if not DaraCore.is_null(request.display_name_key_word):
            query['displayNameKeyWord'] = request.display_name_key_word
        if not DaraCore.is_null(request.instance_key):
            query['instanceKey'] = request.instance_key
        if not DaraCore.is_null(request.label_filter_shrink):
            query['labelFilter'] = request.label_filter_shrink
        if not DaraCore.is_null(request.latest_level):
            query['latestLevel'] = request.latest_level
        if not DaraCore.is_null(request.max_level):
            query['maxLevel'] = request.max_level
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.migration_status):
            query['migrationStatus'] = request.migration_status
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.notification_filter_shrink):
            query['notificationFilter'] = request.notification_filter_shrink
        if not DaraCore.is_null(request.observe_relation_type):
            query['observeRelationType'] = request.observe_relation_type
        if not DaraCore.is_null(request.observe_resource_domain):
            query['observeResourceDomain'] = request.observe_resource_domain
        if not DaraCore.is_null(request.observe_resource_global_scope):
            query['observeResourceGlobalScope'] = request.observe_resource_global_scope
        if not DaraCore.is_null(request.observe_resource_instance_id):
            query['observeResourceInstanceId'] = request.observe_resource_instance_id
        if not DaraCore.is_null(request.observe_resource_type):
            query['observeResourceType'] = request.observe_resource_type
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition_key):
            query['partitionKey'] = request.partition_key
        if not DaraCore.is_null(request.start_time_from):
            query['startTimeFrom'] = request.start_time_from
        if not DaraCore.is_null(request.start_time_to):
            query['startTimeTo'] = request.start_time_to
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertHistories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertHistories',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertHistoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_histories(
        self,
        request: main_models.ListAlertHistoriesRequest,
    ) -> main_models.ListAlertHistoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_histories_with_options(request, headers, runtime)

    async def list_alert_histories_async(
        self,
        request: main_models.ListAlertHistoriesRequest,
    ) -> main_models.ListAlertHistoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_histories_with_options_async(request, headers, runtime)

    def list_alert_metric_groups_with_options(
        self,
        request: main_models.ListAlertMetricGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertMetricGroupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.alert_metric_group_id):
            query['alertMetricGroupId'] = request.alert_metric_group_id
        if not DaraCore.is_null(request.alert_metric_group_id_prefix):
            query['alertMetricGroupIdPrefix'] = request.alert_metric_group_id_prefix
        if not DaraCore.is_null(request.datasource_type):
            query['datasourceType'] = request.datasource_type
        if not DaraCore.is_null(request.include_details):
            query['includeDetails'] = request.include_details
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertMetricGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertMetricGroups',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertMetricGroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_metric_groups_with_options_async(
        self,
        request: main_models.ListAlertMetricGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertMetricGroupsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.alert_metric_group_id):
            query['alertMetricGroupId'] = request.alert_metric_group_id
        if not DaraCore.is_null(request.alert_metric_group_id_prefix):
            query['alertMetricGroupIdPrefix'] = request.alert_metric_group_id_prefix
        if not DaraCore.is_null(request.datasource_type):
            query['datasourceType'] = request.datasource_type
        if not DaraCore.is_null(request.include_details):
            query['includeDetails'] = request.include_details
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertMetricGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertMetricGroups',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertMetricGroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_metric_groups(
        self,
        request: main_models.ListAlertMetricGroupsRequest,
    ) -> main_models.ListAlertMetricGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_metric_groups_with_options(request, headers, runtime)

    async def list_alert_metric_groups_async(
        self,
        request: main_models.ListAlertMetricGroupsRequest,
    ) -> main_models.ListAlertMetricGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_metric_groups_with_options_async(request, headers, runtime)

    def list_alert_metrics_with_options(
        self,
        request: main_models.ListAlertMetricsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertMetricsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.alert_metric_id):
            query['alertMetricId'] = request.alert_metric_id
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        if not DaraCore.is_null(request.include_details):
            query['includeDetails'] = request.include_details
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertMetrics',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertMetrics',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertMetricsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_metrics_with_options_async(
        self,
        request: main_models.ListAlertMetricsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertMetricsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.alert_metric_id):
            query['alertMetricId'] = request.alert_metric_id
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        if not DaraCore.is_null(request.include_details):
            query['includeDetails'] = request.include_details
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertMetrics',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertMetrics',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertMetricsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_metrics(
        self,
        request: main_models.ListAlertMetricsRequest,
    ) -> main_models.ListAlertMetricsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_metrics_with_options(request, headers, runtime)

    async def list_alert_metrics_async(
        self,
        request: main_models.ListAlertMetricsRequest,
    ) -> main_models.ListAlertMetricsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_metrics_with_options_async(request, headers, runtime)

    def list_alert_notify_templates_with_options(
        self,
        tmp_req: main_models.ListAlertNotifyTemplatesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertNotifyTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListAlertNotifyTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_notify_template_ids):
            request.alert_notify_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_notify_template_ids, 'alertNotifyTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_notify_template_ids_shrink):
            query['alertNotifyTemplateIds'] = request.alert_notify_template_ids_shrink
        if not DaraCore.is_null(request.alert_notify_template_name):
            query['alertNotifyTemplateName'] = request.alert_notify_template_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.program_lang):
            query['programLang'] = request.program_lang
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertNotifyTemplates',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplate',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertNotifyTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_notify_templates_with_options_async(
        self,
        tmp_req: main_models.ListAlertNotifyTemplatesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertNotifyTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListAlertNotifyTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.alert_notify_template_ids):
            request.alert_notify_template_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.alert_notify_template_ids, 'alertNotifyTemplateIds', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_notify_template_ids_shrink):
            query['alertNotifyTemplateIds'] = request.alert_notify_template_ids_shrink
        if not DaraCore.is_null(request.alert_notify_template_name):
            query['alertNotifyTemplateName'] = request.alert_notify_template_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.program_lang):
            query['programLang'] = request.program_lang
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertNotifyTemplates',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplate',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertNotifyTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_notify_templates(
        self,
        request: main_models.ListAlertNotifyTemplatesRequest,
    ) -> main_models.ListAlertNotifyTemplatesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_notify_templates_with_options(request, headers, runtime)

    async def list_alert_notify_templates_async(
        self,
        request: main_models.ListAlertNotifyTemplatesRequest,
    ) -> main_models.ListAlertNotifyTemplatesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_notify_templates_with_options_async(request, headers, runtime)

    def list_alert_robots_with_options(
        self,
        tmp_req: main_models.ListAlertRobotsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertRobotsResponse:
        tmp_req.validate()
        request = main_models.ListAlertRobotsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.robot_ids):
            request.robot_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.robot_ids, 'robotIds', 'json')
        if not DaraCore.is_null(tmp_req.types):
            request.types_shrink = Utils.array_to_string_with_specified_style(tmp_req.types, 'types', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.robot_ids_shrink):
            query['robotIds'] = request.robot_ids_shrink
        if not DaraCore.is_null(request.types_shrink):
            query['types'] = request.types_shrink
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertRobots',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robots',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertRobotsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_robots_with_options_async(
        self,
        tmp_req: main_models.ListAlertRobotsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertRobotsResponse:
        tmp_req.validate()
        request = main_models.ListAlertRobotsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.robot_ids):
            request.robot_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.robot_ids, 'robotIds', 'json')
        if not DaraCore.is_null(tmp_req.types):
            request.types_shrink = Utils.array_to_string_with_specified_style(tmp_req.types, 'types', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.robot_ids_shrink):
            query['robotIds'] = request.robot_ids_shrink
        if not DaraCore.is_null(request.types_shrink):
            query['types'] = request.types_shrink
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertRobots',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robots',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertRobotsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_robots(
        self,
        request: main_models.ListAlertRobotsRequest,
    ) -> main_models.ListAlertRobotsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_robots_with_options(request, headers, runtime)

    async def list_alert_robots_async(
        self,
        request: main_models.ListAlertRobotsRequest,
    ) -> main_models.ListAlertRobotsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_robots_with_options_async(request, headers, runtime)

    def list_alert_webhooks_with_options(
        self,
        tmp_req: main_models.ListAlertWebhooksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertWebhooksResponse:
        tmp_req.validate()
        request = main_models.ListAlertWebhooksShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.webhook_ids):
            request.webhook_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.webhook_ids, 'webhookIds', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.webhook_ids_shrink):
            query['webhookIds'] = request.webhook_ids_shrink
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertWebhooks',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhooks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertWebhooksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_webhooks_with_options_async(
        self,
        tmp_req: main_models.ListAlertWebhooksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertWebhooksResponse:
        tmp_req.validate()
        request = main_models.ListAlertWebhooksShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.webhook_ids):
            request.webhook_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.webhook_ids, 'webhookIds', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.webhook_ids_shrink):
            query['webhookIds'] = request.webhook_ids_shrink
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertWebhooks',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhooks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertWebhooksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_webhooks(
        self,
        request: main_models.ListAlertWebhooksRequest,
    ) -> main_models.ListAlertWebhooksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_alert_webhooks_with_options(request, headers, runtime)

    async def list_alert_webhooks_async(
        self,
        request: main_models.ListAlertWebhooksRequest,
    ) -> main_models.ListAlertWebhooksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_alert_webhooks_with_options_async(request, headers, runtime)

    def list_artifacts_with_options(
        self,
        name: str,
        request: main_models.ListArtifactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListArtifactsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListArtifacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListArtifactsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_artifacts_with_options_async(
        self,
        name: str,
        request: main_models.ListArtifactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListArtifactsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListArtifacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListArtifactsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_artifacts(
        self,
        name: str,
        request: main_models.ListArtifactsRequest,
    ) -> main_models.ListArtifactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_artifacts_with_options(name, request, headers, runtime)

    async def list_artifacts_async(
        self,
        name: str,
        request: main_models.ListArtifactsRequest,
    ) -> main_models.ListArtifactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_artifacts_with_options_async(name, request, headers, runtime)

    def list_biz_traces_with_options(
        self,
        request: main_models.ListBizTracesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListBizTracesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListBizTraces',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTraces',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBizTracesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_biz_traces_with_options_async(
        self,
        request: main_models.ListBizTracesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListBizTracesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListBizTraces',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTraces',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListBizTracesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_biz_traces(
        self,
        request: main_models.ListBizTracesRequest,
    ) -> main_models.ListBizTracesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_biz_traces_with_options(request, headers, runtime)

    async def list_biz_traces_async(
        self,
        request: main_models.ListBizTracesRequest,
    ) -> main_models.ListBizTracesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_biz_traces_with_options_async(request, headers, runtime)

    def list_contact_groups_with_options(
        self,
        tmp_req: main_models.ListContactGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContactGroupsResponse:
        tmp_req.validate()
        request = main_models.ListContactGroupsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_group_ids):
            request.contact_group_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_group_ids, 'contactGroupIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_group_ids_shrink):
            query['contactGroupIds'] = request.contact_group_ids_shrink
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContactGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroups',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContactGroupsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_contact_groups_with_options_async(
        self,
        tmp_req: main_models.ListContactGroupsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContactGroupsResponse:
        tmp_req.validate()
        request = main_models.ListContactGroupsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_group_ids):
            request.contact_group_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_group_ids, 'contactGroupIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_group_ids_shrink):
            query['contactGroupIds'] = request.contact_group_ids_shrink
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContactGroups',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroups',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContactGroupsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_contact_groups(
        self,
        request: main_models.ListContactGroupsRequest,
    ) -> main_models.ListContactGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_contact_groups_with_options(request, headers, runtime)

    async def list_contact_groups_async(
        self,
        request: main_models.ListContactGroupsRequest,
    ) -> main_models.ListContactGroupsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_contact_groups_with_options_async(request, headers, runtime)

    def list_contacts_with_options(
        self,
        tmp_req: main_models.ListContactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContactsResponse:
        tmp_req.validate()
        request = main_models.ListContactsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_ids):
            request.contact_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_ids, 'contactIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_ids_shrink):
            query['contactIds'] = request.contact_ids_shrink
        if not DaraCore.is_null(request.email):
            query['email'] = request.email
        if not DaraCore.is_null(request.group_id):
            query['groupId'] = request.group_id
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.phone):
            query['phone'] = request.phone
        if not DaraCore.is_null(request.query_ungrouped_contacts):
            query['queryUngroupedContacts'] = request.query_ungrouped_contacts
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContactsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_contacts_with_options_async(
        self,
        tmp_req: main_models.ListContactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContactsResponse:
        tmp_req.validate()
        request = main_models.ListContactsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.contact_ids):
            request.contact_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.contact_ids, 'contactIds', 'json')
        query = {}
        if not DaraCore.is_null(request.contact_ids_shrink):
            query['contactIds'] = request.contact_ids_shrink
        if not DaraCore.is_null(request.email):
            query['email'] = request.email
        if not DaraCore.is_null(request.group_id):
            query['groupId'] = request.group_id
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.phone):
            query['phone'] = request.phone
        if not DaraCore.is_null(request.query_ungrouped_contacts):
            query['queryUngroupedContacts'] = request.query_ungrouped_contacts
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContactsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_contacts(
        self,
        request: main_models.ListContactsRequest,
    ) -> main_models.ListContactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_contacts_with_options(request, headers, runtime)

    async def list_contacts_async(
        self,
        request: main_models.ListContactsRequest,
    ) -> main_models.ListContactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_contacts_with_options_async(request, headers, runtime)

    def list_context_store_apikeys_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.ListContextStoreAPIKeysRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContextStoreAPIKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextStoreAPIKeys',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextStoreAPIKeysResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_store_apikeys_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.ListContextStoreAPIKeysRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContextStoreAPIKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextStoreAPIKeys',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextStoreAPIKeysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_store_apikeys(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.ListContextStoreAPIKeysRequest,
    ) -> main_models.ListContextStoreAPIKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_context_store_apikeys_with_options(workspace, context_store_name, request, headers, runtime)

    async def list_context_store_apikeys_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.ListContextStoreAPIKeysRequest,
    ) -> main_models.ListContextStoreAPIKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_context_store_apikeys_with_options_async(workspace, context_store_name, request, headers, runtime)

    def list_context_stores_with_options(
        self,
        workspace: str,
        request: main_models.ListContextStoresRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContextStoresResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.context_store_name):
            query['contextStoreName'] = request.context_store_name
        if not DaraCore.is_null(request.context_type):
            query['contextType'] = request.context_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextStores',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextStoresResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_stores_with_options_async(
        self,
        workspace: str,
        request: main_models.ListContextStoresRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListContextStoresResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.context_store_name):
            query['contextStoreName'] = request.context_store_name
        if not DaraCore.is_null(request.context_type):
            query['contextType'] = request.context_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextStores',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextStoresResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_stores(
        self,
        workspace: str,
        request: main_models.ListContextStoresRequest,
    ) -> main_models.ListContextStoresResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_context_stores_with_options(workspace, request, headers, runtime)

    async def list_context_stores_async(
        self,
        workspace: str,
        request: main_models.ListContextStoresRequest,
    ) -> main_models.ListContextStoresResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_context_stores_with_options_async(workspace, request, headers, runtime)

    def list_data_pipelines_with_options(
        self,
        workspace: str,
        request: main_models.ListDataPipelinesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDataPipelinesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDataPipelines',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDataPipelinesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_data_pipelines_with_options_async(
        self,
        workspace: str,
        request: main_models.ListDataPipelinesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDataPipelinesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDataPipelines',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDataPipelinesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_data_pipelines(
        self,
        workspace: str,
        request: main_models.ListDataPipelinesRequest,
    ) -> main_models.ListDataPipelinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_data_pipelines_with_options(workspace, request, headers, runtime)

    async def list_data_pipelines_async(
        self,
        workspace: str,
        request: main_models.ListDataPipelinesRequest,
    ) -> main_models.ListDataPipelinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_data_pipelines_with_options_async(workspace, request, headers, runtime)

    def list_datasets_with_options(
        self,
        workspace: str,
        request: main_models.ListDatasetsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDatasetsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dataset_name):
            query['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDatasets',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDatasetsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_datasets_with_options_async(
        self,
        workspace: str,
        request: main_models.ListDatasetsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDatasetsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dataset_name):
            query['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDatasets',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDatasetsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_datasets(
        self,
        workspace: str,
        request: main_models.ListDatasetsRequest,
    ) -> main_models.ListDatasetsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_datasets_with_options(workspace, request, headers, runtime)

    async def list_datasets_async(
        self,
        workspace: str,
        request: main_models.ListDatasetsRequest,
    ) -> main_models.ListDatasetsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_datasets_with_options_async(workspace, request, headers, runtime)

    def list_delivery_tasks_with_options(
        self,
        tmp_req: main_models.ListDeliveryTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDeliveryTasksResponse:
        tmp_req.validate()
        request = main_models.ListDeliveryTasksShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.key_words):
            query['keyWords'] = request.key_words
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDeliveryTasks',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDeliveryTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_delivery_tasks_with_options_async(
        self,
        tmp_req: main_models.ListDeliveryTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDeliveryTasksResponse:
        tmp_req.validate()
        request = main_models.ListDeliveryTasksShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.key_words):
            query['keyWords'] = request.key_words
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDeliveryTasks',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDeliveryTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_delivery_tasks(
        self,
        request: main_models.ListDeliveryTasksRequest,
    ) -> main_models.ListDeliveryTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_delivery_tasks_with_options(request, headers, runtime)

    async def list_delivery_tasks_async(
        self,
        request: main_models.ListDeliveryTasksRequest,
    ) -> main_models.ListDeliveryTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_delivery_tasks_with_options_async(request, headers, runtime)

    def list_digital_employee_skill_versions_with_options(
        self,
        name: str,
        skill_name: str,
        request: main_models.ListDigitalEmployeeSkillVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDigitalEmployeeSkillVersionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListDigitalEmployeeSkillVersions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}/versions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDigitalEmployeeSkillVersionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_digital_employee_skill_versions_with_options_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.ListDigitalEmployeeSkillVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDigitalEmployeeSkillVersionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListDigitalEmployeeSkillVersions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}/versions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDigitalEmployeeSkillVersionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_digital_employee_skill_versions(
        self,
        name: str,
        skill_name: str,
        request: main_models.ListDigitalEmployeeSkillVersionsRequest,
    ) -> main_models.ListDigitalEmployeeSkillVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_digital_employee_skill_versions_with_options(name, skill_name, request, headers, runtime)

    async def list_digital_employee_skill_versions_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.ListDigitalEmployeeSkillVersionsRequest,
    ) -> main_models.ListDigitalEmployeeSkillVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_digital_employee_skill_versions_with_options_async(name, skill_name, request, headers, runtime)

    def list_digital_employee_skills_with_options(
        self,
        name: str,
        request: main_models.ListDigitalEmployeeSkillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDigitalEmployeeSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.skill_name):
            query['skillName'] = request.skill_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDigitalEmployeeSkills',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skills',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDigitalEmployeeSkillsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_digital_employee_skills_with_options_async(
        self,
        name: str,
        request: main_models.ListDigitalEmployeeSkillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDigitalEmployeeSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.skill_name):
            query['skillName'] = request.skill_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDigitalEmployeeSkills',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skills',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDigitalEmployeeSkillsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_digital_employee_skills(
        self,
        name: str,
        request: main_models.ListDigitalEmployeeSkillsRequest,
    ) -> main_models.ListDigitalEmployeeSkillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_digital_employee_skills_with_options(name, request, headers, runtime)

    async def list_digital_employee_skills_async(
        self,
        name: str,
        request: main_models.ListDigitalEmployeeSkillsRequest,
    ) -> main_models.ListDigitalEmployeeSkillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_digital_employee_skills_with_options_async(name, request, headers, runtime)

    def list_event_label_cache_keys_with_options(
        self,
        request: main_models.ListEventLabelCacheKeysRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEventLabelCacheKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key):
            query['key'] = request.key
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEventLabelCacheKeys',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/label/keys',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEventLabelCacheKeysResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_event_label_cache_keys_with_options_async(
        self,
        request: main_models.ListEventLabelCacheKeysRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEventLabelCacheKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key):
            query['key'] = request.key
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEventLabelCacheKeys',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/label/keys',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEventLabelCacheKeysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_event_label_cache_keys(
        self,
        request: main_models.ListEventLabelCacheKeysRequest,
    ) -> main_models.ListEventLabelCacheKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_event_label_cache_keys_with_options(request, headers, runtime)

    async def list_event_label_cache_keys_async(
        self,
        request: main_models.ListEventLabelCacheKeysRequest,
    ) -> main_models.ListEventLabelCacheKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_event_label_cache_keys_with_options_async(request, headers, runtime)

    def list_event_label_cache_values_with_options(
        self,
        request: main_models.ListEventLabelCacheValuesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEventLabelCacheValuesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key):
            query['key'] = request.key
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.value):
            query['value'] = request.value
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEventLabelCacheValues',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/label/values',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEventLabelCacheValuesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_event_label_cache_values_with_options_async(
        self,
        request: main_models.ListEventLabelCacheValuesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEventLabelCacheValuesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key):
            query['key'] = request.key
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.value):
            query['value'] = request.value
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEventLabelCacheValues',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/label/values',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEventLabelCacheValuesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_event_label_cache_values(
        self,
        request: main_models.ListEventLabelCacheValuesRequest,
    ) -> main_models.ListEventLabelCacheValuesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_event_label_cache_values_with_options(request, headers, runtime)

    async def list_event_label_cache_values_async(
        self,
        request: main_models.ListEventLabelCacheValuesRequest,
    ) -> main_models.ListEventLabelCacheValuesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_event_label_cache_values_with_options_async(request, headers, runtime)

    def list_incidents_with_options(
        self,
        request: main_models.ListIncidentsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.array_index):
            query['arrayIndex'] = request.array_index
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.operator):
            query['operator'] = request.operator
        if not DaraCore.is_null(request.owner):
            query['owner'] = request.owner
        if not DaraCore.is_null(request.participant):
            query['participant'] = request.participant
        if not DaraCore.is_null(request.plan_id):
            query['planId'] = request.plan_id
        if not DaraCore.is_null(request.related_incident_uuid):
            query['relatedIncidentUuid'] = request.related_incident_uuid
        if not DaraCore.is_null(request.resource_domain):
            query['resourceDomain'] = request.resource_domain
        if not DaraCore.is_null(request.resource_entity_id):
            query['resourceEntityId'] = request.resource_entity_id
        if not DaraCore.is_null(request.resource_entity_type):
            query['resourceEntityType'] = request.resource_entity_type
        if not DaraCore.is_null(request.resource_props):
            query['resourceProps'] = request.resource_props
        if not DaraCore.is_null(request.resource_tags):
            query['resourceTags'] = request.resource_tags
        if not DaraCore.is_null(request.root_cause_category):
            query['rootCauseCategory'] = request.root_cause_category
        if not DaraCore.is_null(request.severity):
            query['severity'] = request.severity
        if not DaraCore.is_null(request.solution):
            query['solution'] = request.solution
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.state):
            query['state'] = request.state
        if not DaraCore.is_null(request.tags):
            query['tags'] = request.tags
        if not DaraCore.is_null(request.text_index):
            query['textIndex'] = request.text_index
        if not DaraCore.is_null(request.title):
            query['title'] = request.title
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidents',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/incident',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_incidents_with_options_async(
        self,
        request: main_models.ListIncidentsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.array_index):
            query['arrayIndex'] = request.array_index
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.operator):
            query['operator'] = request.operator
        if not DaraCore.is_null(request.owner):
            query['owner'] = request.owner
        if not DaraCore.is_null(request.participant):
            query['participant'] = request.participant
        if not DaraCore.is_null(request.plan_id):
            query['planId'] = request.plan_id
        if not DaraCore.is_null(request.related_incident_uuid):
            query['relatedIncidentUuid'] = request.related_incident_uuid
        if not DaraCore.is_null(request.resource_domain):
            query['resourceDomain'] = request.resource_domain
        if not DaraCore.is_null(request.resource_entity_id):
            query['resourceEntityId'] = request.resource_entity_id
        if not DaraCore.is_null(request.resource_entity_type):
            query['resourceEntityType'] = request.resource_entity_type
        if not DaraCore.is_null(request.resource_props):
            query['resourceProps'] = request.resource_props
        if not DaraCore.is_null(request.resource_tags):
            query['resourceTags'] = request.resource_tags
        if not DaraCore.is_null(request.root_cause_category):
            query['rootCauseCategory'] = request.root_cause_category
        if not DaraCore.is_null(request.severity):
            query['severity'] = request.severity
        if not DaraCore.is_null(request.solution):
            query['solution'] = request.solution
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.state):
            query['state'] = request.state
        if not DaraCore.is_null(request.tags):
            query['tags'] = request.tags
        if not DaraCore.is_null(request.text_index):
            query['textIndex'] = request.text_index
        if not DaraCore.is_null(request.title):
            query['title'] = request.title
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidents',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/incident',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_incidents(
        self,
        request: main_models.ListIncidentsRequest,
    ) -> main_models.ListIncidentsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_incidents_with_options(request, headers, runtime)

    async def list_incidents_async(
        self,
        request: main_models.ListIncidentsRequest,
    ) -> main_models.ListIncidentsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_incidents_with_options_async(request, headers, runtime)

    def list_integration_policies_with_options(
        self,
        tmp_req: main_models.ListIntegrationPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPoliciesResponse:
        tmp_req.validate()
        request = main_models.ListIntegrationPoliciesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.bind_resource_id):
            query['bindResourceId'] = request.bind_resource_id
        if not DaraCore.is_null(request.entity_group_ids):
            query['entityGroupIds'] = request.entity_group_ids
        if not DaraCore.is_null(request.filter_region_ids):
            query['filterRegionIds'] = request.filter_region_ids
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.policy_id):
            query['policyId'] = request.policy_id
        if not DaraCore.is_null(request.policy_name):
            query['policyName'] = request.policy_name
        if not DaraCore.is_null(request.policy_type):
            query['policyType'] = request.policy_type
        if not DaraCore.is_null(request.prometheus_instance_id):
            query['prometheusInstanceId'] = request.prometheus_instance_id
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPoliciesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policies_with_options_async(
        self,
        tmp_req: main_models.ListIntegrationPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPoliciesResponse:
        tmp_req.validate()
        request = main_models.ListIntegrationPoliciesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.bind_resource_id):
            query['bindResourceId'] = request.bind_resource_id
        if not DaraCore.is_null(request.entity_group_ids):
            query['entityGroupIds'] = request.entity_group_ids
        if not DaraCore.is_null(request.filter_region_ids):
            query['filterRegionIds'] = request.filter_region_ids
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.policy_id):
            query['policyId'] = request.policy_id
        if not DaraCore.is_null(request.policy_name):
            query['policyName'] = request.policy_name
        if not DaraCore.is_null(request.policy_type):
            query['policyType'] = request.policy_type
        if not DaraCore.is_null(request.prometheus_instance_id):
            query['prometheusInstanceId'] = request.prometheus_instance_id
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPoliciesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policies(
        self,
        request: main_models.ListIntegrationPoliciesRequest,
    ) -> main_models.ListIntegrationPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policies_with_options(request, headers, runtime)

    async def list_integration_policies_async(
        self,
        request: main_models.ListIntegrationPoliciesRequest,
    ) -> main_models.ListIntegrationPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policies_with_options_async(request, headers, runtime)

    def list_integration_policy_addons_with_options(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyAddonsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyAddonsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyAddons',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addons',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyAddonsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_addons_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyAddonsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyAddonsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyAddons',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addons',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyAddonsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_addons(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyAddonsRequest,
    ) -> main_models.ListIntegrationPolicyAddonsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_addons_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_addons_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyAddonsRequest,
    ) -> main_models.ListIntegrationPolicyAddonsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_addons_with_options_async(policy_id, request, headers, runtime)

    def list_integration_policy_collectors_with_options(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCollectorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyCollectorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_type):
            query['collectorType'] = request.collector_type
        if not DaraCore.is_null(request.language):
            query['language'] = request.language
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyCollectors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/collectors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyCollectorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_collectors_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCollectorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyCollectorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_type):
            query['collectorType'] = request.collector_type
        if not DaraCore.is_null(request.language):
            query['language'] = request.language
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyCollectors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/collectors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyCollectorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_collectors(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCollectorsRequest,
    ) -> main_models.ListIntegrationPolicyCollectorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_collectors_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_collectors_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCollectorsRequest,
    ) -> main_models.ListIntegrationPolicyCollectorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_collectors_with_options_async(policy_id, request, headers, runtime)

    def list_integration_policy_custom_scrape_job_rules_with_options(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCustomScrapeJobRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyCustomScrapeJobRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_release_name):
            query['collectorReleaseName'] = request.collector_release_name
        if not DaraCore.is_null(request.encrypt_yaml):
            query['encryptYaml'] = request.encrypt_yaml
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyCustomScrapeJobRules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/custom-scrape-job-rules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyCustomScrapeJobRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_custom_scrape_job_rules_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCustomScrapeJobRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyCustomScrapeJobRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_release_name):
            query['collectorReleaseName'] = request.collector_release_name
        if not DaraCore.is_null(request.encrypt_yaml):
            query['encryptYaml'] = request.encrypt_yaml
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyCustomScrapeJobRules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/custom-scrape-job-rules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyCustomScrapeJobRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_custom_scrape_job_rules(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCustomScrapeJobRulesRequest,
    ) -> main_models.ListIntegrationPolicyCustomScrapeJobRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_custom_scrape_job_rules_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_custom_scrape_job_rules_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyCustomScrapeJobRulesRequest,
    ) -> main_models.ListIntegrationPolicyCustomScrapeJobRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_custom_scrape_job_rules_with_options_async(policy_id, request, headers, runtime)

    def list_integration_policy_dashboards_with_options(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyDashboardsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyDashboardsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.language):
            query['language'] = request.language
        if not DaraCore.is_null(request.scene):
            query['scene'] = request.scene
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyDashboards',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/dashboards',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyDashboardsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_dashboards_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyDashboardsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyDashboardsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.language):
            query['language'] = request.language
        if not DaraCore.is_null(request.scene):
            query['scene'] = request.scene
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyDashboards',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/dashboards',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyDashboardsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_dashboards(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyDashboardsRequest,
    ) -> main_models.ListIntegrationPolicyDashboardsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_dashboards_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_dashboards_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyDashboardsRequest,
    ) -> main_models.ListIntegrationPolicyDashboardsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_dashboards_with_options_async(policy_id, request, headers, runtime)

    def list_integration_policy_pod_monitors_with_options(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyPodMonitorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyPodMonitorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_release_name):
            query['collectorReleaseName'] = request.collector_release_name
        if not DaraCore.is_null(request.encrypt_yaml):
            query['encryptYaml'] = request.encrypt_yaml
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyPodMonitors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/pod-monitors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyPodMonitorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_pod_monitors_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyPodMonitorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyPodMonitorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_release_name):
            query['collectorReleaseName'] = request.collector_release_name
        if not DaraCore.is_null(request.encrypt_yaml):
            query['encryptYaml'] = request.encrypt_yaml
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyPodMonitors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/pod-monitors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyPodMonitorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_pod_monitors(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyPodMonitorsRequest,
    ) -> main_models.ListIntegrationPolicyPodMonitorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_pod_monitors_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_pod_monitors_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyPodMonitorsRequest,
    ) -> main_models.ListIntegrationPolicyPodMonitorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_pod_monitors_with_options_async(policy_id, request, headers, runtime)

    def list_integration_policy_resources_with_options(
        self,
        policy_id: str,
        tmp_req: main_models.ListIntegrationPolicyResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyResourcesResponse:
        tmp_req.validate()
        request = main_models.ListIntegrationPolicyResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.label_selectors):
            request.label_selectors_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_selectors, 'labelSelectors', 'json')
        query = {}
        if not DaraCore.is_null(request.kind):
            query['kind'] = request.kind
        if not DaraCore.is_null(request.label_selectors_shrink):
            query['labelSelectors'] = request.label_selectors_shrink
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/resources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_resources_with_options_async(
        self,
        policy_id: str,
        tmp_req: main_models.ListIntegrationPolicyResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyResourcesResponse:
        tmp_req.validate()
        request = main_models.ListIntegrationPolicyResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.label_selectors):
            request.label_selectors_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_selectors, 'labelSelectors', 'json')
        query = {}
        if not DaraCore.is_null(request.kind):
            query['kind'] = request.kind
        if not DaraCore.is_null(request.label_selectors_shrink):
            query['labelSelectors'] = request.label_selectors_shrink
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/resources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_resources(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyResourcesRequest,
    ) -> main_models.ListIntegrationPolicyResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_resources_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_resources_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyResourcesRequest,
    ) -> main_models.ListIntegrationPolicyResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_resources_with_options_async(policy_id, request, headers, runtime)

    def list_integration_policy_service_monitors_with_options(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyServiceMonitorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyServiceMonitorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_release_name):
            query['collectorReleaseName'] = request.collector_release_name
        if not DaraCore.is_null(request.encrypt_yaml):
            query['encryptYaml'] = request.encrypt_yaml
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyServiceMonitors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/service-monitors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyServiceMonitorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_service_monitors_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyServiceMonitorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyServiceMonitorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.collector_release_name):
            query['collectorReleaseName'] = request.collector_release_name
        if not DaraCore.is_null(request.encrypt_yaml):
            query['encryptYaml'] = request.encrypt_yaml
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyServiceMonitors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/service-monitors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyServiceMonitorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_service_monitors(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyServiceMonitorsRequest,
    ) -> main_models.ListIntegrationPolicyServiceMonitorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_service_monitors_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_service_monitors_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyServiceMonitorsRequest,
    ) -> main_models.ListIntegrationPolicyServiceMonitorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_service_monitors_with_options_async(policy_id, request, headers, runtime)

    def list_integration_policy_storage_requirements_with_options(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyStorageRequirementsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyStorageRequirementsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.storage_type):
            query['storageType'] = request.storage_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyStorageRequirements',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/storage-requirements',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyStorageRequirementsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_integration_policy_storage_requirements_with_options_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyStorageRequirementsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListIntegrationPolicyStorageRequirementsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.addon_name):
            query['addonName'] = request.addon_name
        if not DaraCore.is_null(request.addon_release_name):
            query['addonReleaseName'] = request.addon_release_name
        if not DaraCore.is_null(request.storage_type):
            query['storageType'] = request.storage_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIntegrationPolicyStorageRequirements',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/storage-requirements',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIntegrationPolicyStorageRequirementsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_integration_policy_storage_requirements(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyStorageRequirementsRequest,
    ) -> main_models.ListIntegrationPolicyStorageRequirementsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_integration_policy_storage_requirements_with_options(policy_id, request, headers, runtime)

    async def list_integration_policy_storage_requirements_async(
        self,
        policy_id: str,
        request: main_models.ListIntegrationPolicyStorageRequirementsRequest,
    ) -> main_models.ListIntegrationPolicyStorageRequirementsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_integration_policy_storage_requirements_with_options_async(policy_id, request, headers, runtime)

    def list_maintain_windows_with_options(
        self,
        request: main_models.ListMaintainWindowsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMaintainWindowsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.maintain_window_id):
            query['maintainWindowId'] = request.maintain_window_id
        if not DaraCore.is_null(request.maintain_window_name):
            query['maintainWindowName'] = request.maintain_window_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMaintainWindows',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMaintainWindowsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_maintain_windows_with_options_async(
        self,
        request: main_models.ListMaintainWindowsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMaintainWindowsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.maintain_window_id):
            query['maintainWindowId'] = request.maintain_window_id
        if not DaraCore.is_null(request.maintain_window_name):
            query['maintainWindowName'] = request.maintain_window_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMaintainWindows',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMaintainWindowsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_maintain_windows(
        self,
        request: main_models.ListMaintainWindowsRequest,
    ) -> main_models.ListMaintainWindowsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_maintain_windows_with_options(request, headers, runtime)

    async def list_maintain_windows_async(
        self,
        request: main_models.ListMaintainWindowsRequest,
    ) -> main_models.ListMaintainWindowsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_maintain_windows_with_options_async(request, headers, runtime)

    def list_managed_collector_runtime_versions_with_options(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorRuntimeVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListManagedCollectorRuntimeVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListManagedCollectorRuntimeVersions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/runtime/versions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListManagedCollectorRuntimeVersionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_managed_collector_runtime_versions_with_options_async(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorRuntimeVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListManagedCollectorRuntimeVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListManagedCollectorRuntimeVersions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/runtime/versions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListManagedCollectorRuntimeVersionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_managed_collector_runtime_versions(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorRuntimeVersionsRequest,
    ) -> main_models.ListManagedCollectorRuntimeVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_managed_collector_runtime_versions_with_options(workspace, request, headers, runtime)

    async def list_managed_collector_runtime_versions_async(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorRuntimeVersionsRequest,
    ) -> main_models.ListManagedCollectorRuntimeVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_managed_collector_runtime_versions_with_options_async(workspace, request, headers, runtime)

    def list_managed_collectors_with_options(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListManagedCollectorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.vpc_id):
            query['vpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListManagedCollectors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListManagedCollectorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_managed_collectors_with_options_async(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListManagedCollectorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.vpc_id):
            query['vpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListManagedCollectors',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListManagedCollectorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_managed_collectors(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorsRequest,
    ) -> main_models.ListManagedCollectorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_managed_collectors_with_options(workspace, request, headers, runtime)

    async def list_managed_collectors_async(
        self,
        workspace: str,
        request: main_models.ListManagedCollectorsRequest,
    ) -> main_models.ListManagedCollectorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_managed_collectors_with_options_async(workspace, request, headers, runtime)

    def list_memory_stores_with_options(
        self,
        workspace: str,
        request: main_models.ListMemoryStoresRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMemoryStoresResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.memory_store_name):
            query['memoryStoreName'] = request.memory_store_name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMemoryStores',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMemoryStoresResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_memory_stores_with_options_async(
        self,
        workspace: str,
        request: main_models.ListMemoryStoresRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMemoryStoresResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.memory_store_name):
            query['memoryStoreName'] = request.memory_store_name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMemoryStores',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMemoryStoresResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_memory_stores(
        self,
        workspace: str,
        request: main_models.ListMemoryStoresRequest,
    ) -> main_models.ListMemoryStoresResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_memory_stores_with_options(workspace, request, headers, runtime)

    async def list_memory_stores_async(
        self,
        workspace: str,
        request: main_models.ListMemoryStoresRequest,
    ) -> main_models.ListMemoryStoresResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_memory_stores_with_options_async(workspace, request, headers, runtime)

    def list_notify_policies_with_options(
        self,
        request: main_models.ListNotifyPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListNotifyPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.order_desc):
            query['orderDesc'] = request.order_desc
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListNotifyPolicies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNotifyPoliciesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_notify_policies_with_options_async(
        self,
        request: main_models.ListNotifyPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListNotifyPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.order_desc):
            query['orderDesc'] = request.order_desc
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListNotifyPolicies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNotifyPoliciesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_notify_policies(
        self,
        request: main_models.ListNotifyPoliciesRequest,
    ) -> main_models.ListNotifyPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_notify_policies_with_options(request, headers, runtime)

    async def list_notify_policies_async(
        self,
        request: main_models.ListNotifyPoliciesRequest,
    ) -> main_models.ListNotifyPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_notify_policies_with_options_async(request, headers, runtime)

    def list_oncall_contacts_with_options(
        self,
        oncall_schedule_id: str,
        request: main_models.ListOncallContactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOncallContactsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.timestamp):
            query['timestamp'] = request.timestamp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOncallContacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}/contacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOncallContactsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_oncall_contacts_with_options_async(
        self,
        oncall_schedule_id: str,
        request: main_models.ListOncallContactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOncallContactsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.timestamp):
            query['timestamp'] = request.timestamp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOncallContacts',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}/contacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOncallContactsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_oncall_contacts(
        self,
        oncall_schedule_id: str,
        request: main_models.ListOncallContactsRequest,
    ) -> main_models.ListOncallContactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_oncall_contacts_with_options(oncall_schedule_id, request, headers, runtime)

    async def list_oncall_contacts_async(
        self,
        oncall_schedule_id: str,
        request: main_models.ListOncallContactsRequest,
    ) -> main_models.ListOncallContactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_oncall_contacts_with_options_async(oncall_schedule_id, request, headers, runtime)

    def list_oncall_schedules_with_options(
        self,
        tmp_req: main_models.ListOncallSchedulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOncallSchedulesResponse:
        tmp_req.validate()
        request = main_models.ListOncallSchedulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.oncall_schedule_ids):
            request.oncall_schedule_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.oncall_schedule_ids, 'oncallScheduleIds', 'json')
        query = {}
        if not DaraCore.is_null(request.oncall_schedule_ids_shrink):
            query['oncallScheduleIds'] = request.oncall_schedule_ids_shrink
        if not DaraCore.is_null(request.oncall_schedule_name):
            query['oncallScheduleName'] = request.oncall_schedule_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOncallSchedules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOncallSchedulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_oncall_schedules_with_options_async(
        self,
        tmp_req: main_models.ListOncallSchedulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOncallSchedulesResponse:
        tmp_req.validate()
        request = main_models.ListOncallSchedulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.oncall_schedule_ids):
            request.oncall_schedule_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.oncall_schedule_ids, 'oncallScheduleIds', 'json')
        query = {}
        if not DaraCore.is_null(request.oncall_schedule_ids_shrink):
            query['oncallScheduleIds'] = request.oncall_schedule_ids_shrink
        if not DaraCore.is_null(request.oncall_schedule_name):
            query['oncallScheduleName'] = request.oncall_schedule_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOncallSchedules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOncallSchedulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_oncall_schedules(
        self,
        request: main_models.ListOncallSchedulesRequest,
    ) -> main_models.ListOncallSchedulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_oncall_schedules_with_options(request, headers, runtime)

    async def list_oncall_schedules_async(
        self,
        request: main_models.ListOncallSchedulesRequest,
    ) -> main_models.ListOncallSchedulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_oncall_schedules_with_options_async(request, headers, runtime)

    def list_pipelines_with_options(
        self,
        workspace: str,
        request: main_models.ListPipelinesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPipelinesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.pipeline_name):
            query['pipelineName'] = request.pipeline_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPipelines',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPipelinesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_pipelines_with_options_async(
        self,
        workspace: str,
        request: main_models.ListPipelinesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPipelinesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.pipeline_name):
            query['pipelineName'] = request.pipeline_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPipelines',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPipelinesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_pipelines(
        self,
        workspace: str,
        request: main_models.ListPipelinesRequest,
    ) -> main_models.ListPipelinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_pipelines_with_options(workspace, request, headers, runtime)

    async def list_pipelines_async(
        self,
        workspace: str,
        request: main_models.ListPipelinesRequest,
    ) -> main_models.ListPipelinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_pipelines_with_options_async(workspace, request, headers, runtime)

    def list_prometheus_dashboards_with_options(
        self,
        prometheus_instance_id: str,
        request: main_models.ListPrometheusDashboardsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusDashboardsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusDashboards',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}/dashboards',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusDashboardsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_prometheus_dashboards_with_options_async(
        self,
        prometheus_instance_id: str,
        request: main_models.ListPrometheusDashboardsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusDashboardsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliyun_lang):
            query['aliyunLang'] = request.aliyun_lang
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusDashboards',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}/dashboards',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusDashboardsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_prometheus_dashboards(
        self,
        prometheus_instance_id: str,
        request: main_models.ListPrometheusDashboardsRequest,
    ) -> main_models.ListPrometheusDashboardsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_prometheus_dashboards_with_options(prometheus_instance_id, request, headers, runtime)

    async def list_prometheus_dashboards_async(
        self,
        prometheus_instance_id: str,
        request: main_models.ListPrometheusDashboardsRequest,
    ) -> main_models.ListPrometheusDashboardsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_prometheus_dashboards_with_options_async(prometheus_instance_id, request, headers, runtime)

    def list_prometheus_instances_with_options(
        self,
        tmp_req: main_models.ListPrometheusInstancesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusInstancesResponse:
        tmp_req.validate()
        request = main_models.ListPrometheusInstancesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_region_ids):
            query['filterRegionIds'] = request.filter_region_ids
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.prometheus_instance_ids):
            query['prometheusInstanceIds'] = request.prometheus_instance_ids
        if not DaraCore.is_null(request.prometheus_instance_name):
            query['prometheusInstanceName'] = request.prometheus_instance_name
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusInstances',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_prometheus_instances_with_options_async(
        self,
        tmp_req: main_models.ListPrometheusInstancesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusInstancesResponse:
        tmp_req.validate()
        request = main_models.ListPrometheusInstancesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_region_ids):
            query['filterRegionIds'] = request.filter_region_ids
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.prometheus_instance_ids):
            query['prometheusInstanceIds'] = request.prometheus_instance_ids
        if not DaraCore.is_null(request.prometheus_instance_name):
            query['prometheusInstanceName'] = request.prometheus_instance_name
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusInstances',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_prometheus_instances(
        self,
        request: main_models.ListPrometheusInstancesRequest,
    ) -> main_models.ListPrometheusInstancesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_prometheus_instances_with_options(request, headers, runtime)

    async def list_prometheus_instances_async(
        self,
        request: main_models.ListPrometheusInstancesRequest,
    ) -> main_models.ListPrometheusInstancesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_prometheus_instances_with_options_async(request, headers, runtime)

    def list_prometheus_views_with_options(
        self,
        tmp_req: main_models.ListPrometheusViewsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusViewsResponse:
        tmp_req.validate()
        request = main_models.ListPrometheusViewsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_region_ids):
            query['filterRegionIds'] = request.filter_region_ids
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.prometheus_view_ids):
            query['prometheusViewIds'] = request.prometheus_view_ids
        if not DaraCore.is_null(request.prometheus_view_name):
            query['prometheusViewName'] = request.prometheus_view_name
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusViews',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusViewsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_prometheus_views_with_options_async(
        self,
        tmp_req: main_models.ListPrometheusViewsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusViewsResponse:
        tmp_req.validate()
        request = main_models.ListPrometheusViewsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_region_ids):
            query['filterRegionIds'] = request.filter_region_ids
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.prometheus_view_ids):
            query['prometheusViewIds'] = request.prometheus_view_ids
        if not DaraCore.is_null(request.prometheus_view_name):
            query['prometheusViewName'] = request.prometheus_view_name
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusViews',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusViewsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_prometheus_views(
        self,
        request: main_models.ListPrometheusViewsRequest,
    ) -> main_models.ListPrometheusViewsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_prometheus_views_with_options(request, headers, runtime)

    async def list_prometheus_views_async(
        self,
        request: main_models.ListPrometheusViewsRequest,
    ) -> main_models.ListPrometheusViewsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_prometheus_views_with_options_async(request, headers, runtime)

    def list_prometheus_virtual_instances_with_options(
        self,
        request: main_models.ListPrometheusVirtualInstancesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusVirtualInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusVirtualInstances',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/virtual-instances',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusVirtualInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_prometheus_virtual_instances_with_options_async(
        self,
        request: main_models.ListPrometheusVirtualInstancesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPrometheusVirtualInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.namespace):
            query['namespace'] = request.namespace
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPrometheusVirtualInstances',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/virtual-instances',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPrometheusVirtualInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_prometheus_virtual_instances(
        self,
        request: main_models.ListPrometheusVirtualInstancesRequest,
    ) -> main_models.ListPrometheusVirtualInstancesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_prometheus_virtual_instances_with_options(request, headers, runtime)

    async def list_prometheus_virtual_instances_async(
        self,
        request: main_models.ListPrometheusVirtualInstancesRequest,
    ) -> main_models.ListPrometheusVirtualInstancesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_prometheus_virtual_instances_with_options_async(request, headers, runtime)

    def list_service_records_with_options(
        self,
        workspace: str,
        request: main_models.ListServiceRecordsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.record_type):
            query['recordType'] = request.record_type
        if not DaraCore.is_null(request.search):
            query['search'] = request.search
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceRecords',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-records',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_service_records_with_options_async(
        self,
        workspace: str,
        request: main_models.ListServiceRecordsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.record_type):
            query['recordType'] = request.record_type
        if not DaraCore.is_null(request.search):
            query['search'] = request.search
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceRecords',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service-records',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_service_records(
        self,
        workspace: str,
        request: main_models.ListServiceRecordsRequest,
    ) -> main_models.ListServiceRecordsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_service_records_with_options(workspace, request, headers, runtime)

    async def list_service_records_async(
        self,
        workspace: str,
        request: main_models.ListServiceRecordsRequest,
    ) -> main_models.ListServiceRecordsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_service_records_with_options_async(workspace, request, headers, runtime)

    def list_service_task_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.ListServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.search_condition):
            query['searchCondition'] = request.search_condition
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_service_task_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.ListServiceTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.search_condition):
            query['searchCondition'] = request.search_condition
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/serviceTask/{DaraURL.percent_encode(workspace)}/{DaraURL.percent_encode(service_id)}/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_service_task(
        self,
        workspace: str,
        service_id: str,
        request: main_models.ListServiceTaskRequest,
    ) -> main_models.ListServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_service_task_with_options(workspace, service_id, request, headers, runtime)

    async def list_service_task_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.ListServiceTaskRequest,
    ) -> main_models.ListServiceTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_service_task_with_options_async(workspace, service_id, request, headers, runtime)

    def list_services_with_options(
        self,
        workspace: str,
        tmp_req: main_models.ListServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListServicesResponse:
        tmp_req.validate()
        request = main_models.ListServicesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.service_name):
            query['serviceName'] = request.service_name
        if not DaraCore.is_null(request.service_type):
            query['serviceType'] = request.service_type
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServices',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/services',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServicesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_services_with_options_async(
        self,
        workspace: str,
        tmp_req: main_models.ListServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListServicesResponse:
        tmp_req.validate()
        request = main_models.ListServicesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.service_name):
            query['serviceName'] = request.service_name
        if not DaraCore.is_null(request.service_type):
            query['serviceType'] = request.service_type
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServices',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/services',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServicesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_services(
        self,
        workspace: str,
        request: main_models.ListServicesRequest,
    ) -> main_models.ListServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_services_with_options(workspace, request, headers, runtime)

    async def list_services_async(
        self,
        workspace: str,
        request: main_models.ListServicesRequest,
    ) -> main_models.ListServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_services_with_options_async(workspace, request, headers, runtime)

    def list_subscription_and_notify_strategies_with_options(
        self,
        request: main_models.ListSubscriptionAndNotifyStrategiesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSubscriptionAndNotifyStrategiesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.order_desc):
            query['orderDesc'] = request.order_desc
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSubscriptionAndNotifyStrategies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/strategy/subscription-and-notify/listV2',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSubscriptionAndNotifyStrategiesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_subscription_and_notify_strategies_with_options_async(
        self,
        request: main_models.ListSubscriptionAndNotifyStrategiesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSubscriptionAndNotifyStrategiesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.order_desc):
            query['orderDesc'] = request.order_desc
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSubscriptionAndNotifyStrategies',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/strategy/subscription-and-notify/listV2',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSubscriptionAndNotifyStrategiesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_subscription_and_notify_strategies(
        self,
        request: main_models.ListSubscriptionAndNotifyStrategiesRequest,
    ) -> main_models.ListSubscriptionAndNotifyStrategiesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_subscription_and_notify_strategies_with_options(request, headers, runtime)

    async def list_subscription_and_notify_strategies_async(
        self,
        request: main_models.ListSubscriptionAndNotifyStrategiesRequest,
    ) -> main_models.ListSubscriptionAndNotifyStrategiesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_subscription_and_notify_strategies_with_options_async(request, headers, runtime)

    def list_subscriptions_with_options(
        self,
        request: main_models.ListSubscriptionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSubscriptionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_uuid):
            query['agentUuid'] = request.agent_uuid
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.notify_strategy_uuid):
            query['notifyStrategyUuid'] = request.notify_strategy_uuid
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.subscription_id):
            query['subscriptionId'] = request.subscription_id
        if not DaraCore.is_null(request.subscription_name):
            query['subscriptionName'] = request.subscription_name
        if not DaraCore.is_null(request.subscription_type):
            query['subscriptionType'] = request.subscription_type
        if not DaraCore.is_null(request.unbound):
            query['unbound'] = request.unbound
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSubscriptions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSubscriptionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_subscriptions_with_options_async(
        self,
        request: main_models.ListSubscriptionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSubscriptionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_uuid):
            query['agentUuid'] = request.agent_uuid
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.notify_strategy_uuid):
            query['notifyStrategyUuid'] = request.notify_strategy_uuid
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.subscription_id):
            query['subscriptionId'] = request.subscription_id
        if not DaraCore.is_null(request.subscription_name):
            query['subscriptionName'] = request.subscription_name
        if not DaraCore.is_null(request.subscription_type):
            query['subscriptionType'] = request.subscription_type
        if not DaraCore.is_null(request.unbound):
            query['unbound'] = request.unbound
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSubscriptions',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSubscriptionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_subscriptions(
        self,
        request: main_models.ListSubscriptionsRequest,
    ) -> main_models.ListSubscriptionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_subscriptions_with_options(request, headers, runtime)

    async def list_subscriptions_async(
        self,
        request: main_models.ListSubscriptionsRequest,
    ) -> main_models.ListSubscriptionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_subscriptions_with_options_async(request, headers, runtime)

    def list_tag_resources_with_options(
        self,
        tmp_req: main_models.ListTagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        tmp_req.validate()
        request = main_models.ListTagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tag_resources_with_options_async(
        self,
        tmp_req: main_models.ListTagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        tmp_req.validate()
        request = main_models.ListTagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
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
        headers = {}
        return self.list_tag_resources_with_options(request, headers, runtime)

    async def list_tag_resources_async(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_tag_resources_with_options_async(request, headers, runtime)

    def list_transformers_with_options(
        self,
        request: main_models.ListTransformersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTransformersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.transformer_id):
            query['transformerId'] = request.transformer_id
        if not DaraCore.is_null(request.transformer_name):
            query['transformerName'] = request.transformer_name
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTransformers',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTransformersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_transformers_with_options_async(
        self,
        request: main_models.ListTransformersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTransformersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.direction):
            query['direction'] = request.direction
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by):
            query['orderBy'] = request.order_by
        if not DaraCore.is_null(request.transformer_id):
            query['transformerId'] = request.transformer_id
        if not DaraCore.is_null(request.transformer_name):
            query['transformerName'] = request.transformer_name
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTransformers',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTransformersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_transformers(
        self,
        request: main_models.ListTransformersRequest,
    ) -> main_models.ListTransformersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_transformers_with_options(request, headers, runtime)

    async def list_transformers_async(
        self,
        request: main_models.ListTransformersRequest,
    ) -> main_models.ListTransformersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_transformers_with_options_async(request, headers, runtime)

    def list_user_notify_histories_with_options(
        self,
        request: main_models.ListUserNotifyHistoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUserNotifyHistoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.batch_id):
            query['batchId'] = request.batch_id
        if not DaraCore.is_null(request.biz_source):
            query['bizSource'] = request.biz_source
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.channel_category):
            query['channelCategory'] = request.channel_category
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        if not DaraCore.is_null(request.incident_id):
            query['incidentId'] = request.incident_id
        if not DaraCore.is_null(request.include_no_channel):
            query['includeNoChannel'] = request.include_no_channel
        if not DaraCore.is_null(request.is_desc):
            query['isDesc'] = request.is_desc
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.notify_strategy_id):
            query['notifyStrategyId'] = request.notify_strategy_id
        if not DaraCore.is_null(request.notify_strategy_name):
            query['notifyStrategyName'] = request.notify_strategy_name
        if not DaraCore.is_null(request.partition_key):
            query['partitionKey'] = request.partition_key
        if not DaraCore.is_null(request.receiver):
            query['receiver'] = request.receiver
        if not DaraCore.is_null(request.rule_id):
            query['ruleId'] = request.rule_id
        if not DaraCore.is_null(request.rule_name):
            query['ruleName'] = request.rule_name
        if not DaraCore.is_null(request.send_type):
            query['sendType'] = request.send_type
        if not DaraCore.is_null(request.severity):
            query['severity'] = request.severity
        if not DaraCore.is_null(request.subscription_id):
            query['subscriptionId'] = request.subscription_id
        if not DaraCore.is_null(request.subscription_name):
            query['subscriptionName'] = request.subscription_name
        if not DaraCore.is_null(request.success):
            query['success'] = request.success
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUserNotifyHistories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/userHistories',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUserNotifyHistoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_user_notify_histories_with_options_async(
        self,
        request: main_models.ListUserNotifyHistoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUserNotifyHistoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.batch_id):
            query['batchId'] = request.batch_id
        if not DaraCore.is_null(request.biz_source):
            query['bizSource'] = request.biz_source
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.channel_category):
            query['channelCategory'] = request.channel_category
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        if not DaraCore.is_null(request.incident_id):
            query['incidentId'] = request.incident_id
        if not DaraCore.is_null(request.include_no_channel):
            query['includeNoChannel'] = request.include_no_channel
        if not DaraCore.is_null(request.is_desc):
            query['isDesc'] = request.is_desc
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.notify_strategy_id):
            query['notifyStrategyId'] = request.notify_strategy_id
        if not DaraCore.is_null(request.notify_strategy_name):
            query['notifyStrategyName'] = request.notify_strategy_name
        if not DaraCore.is_null(request.partition_key):
            query['partitionKey'] = request.partition_key
        if not DaraCore.is_null(request.receiver):
            query['receiver'] = request.receiver
        if not DaraCore.is_null(request.rule_id):
            query['ruleId'] = request.rule_id
        if not DaraCore.is_null(request.rule_name):
            query['ruleName'] = request.rule_name
        if not DaraCore.is_null(request.send_type):
            query['sendType'] = request.send_type
        if not DaraCore.is_null(request.severity):
            query['severity'] = request.severity
        if not DaraCore.is_null(request.subscription_id):
            query['subscriptionId'] = request.subscription_id
        if not DaraCore.is_null(request.subscription_name):
            query['subscriptionName'] = request.subscription_name
        if not DaraCore.is_null(request.success):
            query['success'] = request.success
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUserNotifyHistories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/userHistories',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUserNotifyHistoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_user_notify_histories(
        self,
        request: main_models.ListUserNotifyHistoriesRequest,
    ) -> main_models.ListUserNotifyHistoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_user_notify_histories_with_options(request, headers, runtime)

    async def list_user_notify_histories_async(
        self,
        request: main_models.ListUserNotifyHistoriesRequest,
    ) -> main_models.ListUserNotifyHistoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_user_notify_histories_with_options_async(request, headers, runtime)

    def list_workspace_addon_releases_with_options(
        self,
        workspace: str,
        tmp_req: main_models.ListWorkspaceAddonReleasesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspaceAddonReleasesResponse:
        tmp_req.validate()
        request = main_models.ListWorkspaceAddonReleasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.addon_name):
            request.addon_name_shrink = Utils.array_to_string_with_specified_style(tmp_req.addon_name, 'addonName', 'simple')
        query = {}
        if not DaraCore.is_null(request.addon_name_shrink):
            query['addonName'] = request.addon_name_shrink
        if not DaraCore.is_null(request.env_type):
            query['envType'] = request.env_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaceAddonReleases',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspaces/{DaraURL.percent_encode(workspace)}/addon-releases',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspaceAddonReleasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_workspace_addon_releases_with_options_async(
        self,
        workspace: str,
        tmp_req: main_models.ListWorkspaceAddonReleasesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspaceAddonReleasesResponse:
        tmp_req.validate()
        request = main_models.ListWorkspaceAddonReleasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.addon_name):
            request.addon_name_shrink = Utils.array_to_string_with_specified_style(tmp_req.addon_name, 'addonName', 'simple')
        query = {}
        if not DaraCore.is_null(request.addon_name_shrink):
            query['addonName'] = request.addon_name_shrink
        if not DaraCore.is_null(request.env_type):
            query['envType'] = request.env_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaceAddonReleases',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspaces/{DaraURL.percent_encode(workspace)}/addon-releases',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspaceAddonReleasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_workspace_addon_releases(
        self,
        workspace: str,
        request: main_models.ListWorkspaceAddonReleasesRequest,
    ) -> main_models.ListWorkspaceAddonReleasesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_workspace_addon_releases_with_options(workspace, request, headers, runtime)

    async def list_workspace_addon_releases_async(
        self,
        workspace: str,
        request: main_models.ListWorkspaceAddonReleasesRequest,
    ) -> main_models.ListWorkspaceAddonReleasesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_workspace_addon_releases_with_options_async(workspace, request, headers, runtime)

    def list_workspaces_with_options(
        self,
        tmp_req: main_models.ListWorkspacesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspacesResponse:
        tmp_req.validate()
        request = main_models.ListWorkspacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        if not DaraCore.is_null(tmp_req.workspace_name_list):
            request.workspace_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.workspace_name_list, 'workspaceNameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.workspace_name):
            query['workspaceName'] = request.workspace_name
        if not DaraCore.is_null(request.workspace_name_list_shrink):
            query['workspaceNameList'] = request.workspace_name_list_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspacesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_workspaces_with_options_async(
        self,
        tmp_req: main_models.ListWorkspacesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspacesResponse:
        tmp_req.validate()
        request = main_models.ListWorkspacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        if not DaraCore.is_null(tmp_req.workspace_name_list):
            request.workspace_name_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.workspace_name_list, 'workspaceNameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.workspace_name):
            query['workspaceName'] = request.workspace_name
        if not DaraCore.is_null(request.workspace_name_list_shrink):
            query['workspaceNameList'] = request.workspace_name_list_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspacesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_workspaces(
        self,
        request: main_models.ListWorkspacesRequest,
    ) -> main_models.ListWorkspacesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_workspaces_with_options(request, headers, runtime)

    async def list_workspaces_async(
        self,
        request: main_models.ListWorkspacesRequest,
    ) -> main_models.ListWorkspacesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_workspaces_with_options_async(request, headers, runtime)

    def manage_alert_rules_with_options(
        self,
        tmp_req: main_models.ManageAlertRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ManageAlertRulesResponse:
        tmp_req.validate()
        request = main_models.ManageAlertRulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.body):
            request.body_shrink = Utils.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['DryRun'] = request.dry_run
        if not DaraCore.is_null(request.call_source):
            query['callSource'] = request.call_source
        body = {}
        if not DaraCore.is_null(request.body_shrink):
            body['body'] = request.body_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ManageAlertRules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/manageAlertRules',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ManageAlertRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def manage_alert_rules_with_options_async(
        self,
        tmp_req: main_models.ManageAlertRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ManageAlertRulesResponse:
        tmp_req.validate()
        request = main_models.ManageAlertRulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.body):
            request.body_shrink = Utils.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['DryRun'] = request.dry_run
        if not DaraCore.is_null(request.call_source):
            query['callSource'] = request.call_source
        body = {}
        if not DaraCore.is_null(request.body_shrink):
            body['body'] = request.body_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ManageAlertRules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/manageAlertRules',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ManageAlertRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def manage_alert_rules(
        self,
        request: main_models.ManageAlertRulesRequest,
    ) -> main_models.ManageAlertRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.manage_alert_rules_with_options(request, headers, runtime)

    async def manage_alert_rules_async(
        self,
        request: main_models.ManageAlertRulesRequest,
    ) -> main_models.ManageAlertRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.manage_alert_rules_with_options_async(request, headers, runtime)

    def open_cms_service_with_options(
        self,
        request: main_models.OpenCmsServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenCmsServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenCmsService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cmsservice',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenCmsServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_cms_service_with_options_async(
        self,
        request: main_models.OpenCmsServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenCmsServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenCmsService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/cmsservice',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenCmsServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_cms_service(
        self,
        request: main_models.OpenCmsServiceRequest,
    ) -> main_models.OpenCmsServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.open_cms_service_with_options(request, headers, runtime)

    async def open_cms_service_async(
        self,
        request: main_models.OpenCmsServiceRequest,
    ) -> main_models.OpenCmsServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.open_cms_service_with_options_async(request, headers, runtime)

    def preview_data_pipeline_with_options(
        self,
        workspace: str,
        request: main_models.PreviewDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewDataPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.outputs):
            body['outputs'] = request.outputs
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.processors):
            body['processors'] = request.processors
        if not DaraCore.is_null(request.sinks):
            body['sinks'] = request.sinks
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PreviewDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/preview',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewDataPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def preview_data_pipeline_with_options_async(
        self,
        workspace: str,
        request: main_models.PreviewDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewDataPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.outputs):
            body['outputs'] = request.outputs
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.processors):
            body['processors'] = request.processors
        if not DaraCore.is_null(request.sinks):
            body['sinks'] = request.sinks
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PreviewDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/preview',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewDataPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def preview_data_pipeline(
        self,
        workspace: str,
        request: main_models.PreviewDataPipelineRequest,
    ) -> main_models.PreviewDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.preview_data_pipeline_with_options(workspace, request, headers, runtime)

    async def preview_data_pipeline_async(
        self,
        workspace: str,
        request: main_models.PreviewDataPipelineRequest,
    ) -> main_models.PreviewDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.preview_data_pipeline_with_options_async(workspace, request, headers, runtime)

    def preview_notify_template_with_options(
        self,
        request: main_models.PreviewNotifyTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewNotifyTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data):
            body['data'] = request.data
        if not DaraCore.is_null(request.templates):
            body['templates'] = request.templates
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PreviewNotifyTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/template/batchRender',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewNotifyTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def preview_notify_template_with_options_async(
        self,
        request: main_models.PreviewNotifyTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewNotifyTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data):
            body['data'] = request.data
        if not DaraCore.is_null(request.templates):
            body['templates'] = request.templates
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PreviewNotifyTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/template/batchRender',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewNotifyTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def preview_notify_template(
        self,
        request: main_models.PreviewNotifyTemplateRequest,
    ) -> main_models.PreviewNotifyTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.preview_notify_template_with_options(request, headers, runtime)

    async def preview_notify_template_async(
        self,
        request: main_models.PreviewNotifyTemplateRequest,
    ) -> main_models.PreviewNotifyTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.preview_notify_template_with_options_async(request, headers, runtime)

    def put_workspace_with_options(
        self,
        workspace_name: str,
        request: main_models.PutWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PutWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['DryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.sls_project):
            body['slsProject'] = request.sls_project
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PutWorkspace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PutWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def put_workspace_with_options_async(
        self,
        workspace_name: str,
        request: main_models.PutWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PutWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['DryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.sls_project):
            body['slsProject'] = request.sls_project
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PutWorkspace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace_name)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PutWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def put_workspace(
        self,
        workspace_name: str,
        request: main_models.PutWorkspaceRequest,
    ) -> main_models.PutWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.put_workspace_with_options(workspace_name, request, headers, runtime)

    async def put_workspace_async(
        self,
        workspace_name: str,
        request: main_models.PutWorkspaceRequest,
    ) -> main_models.PutWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.put_workspace_with_options_async(workspace_name, request, headers, runtime)

    def query_alert_rules_with_options(
        self,
        tmp_req: main_models.QueryAlertRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryAlertRulesResponse:
        tmp_req.validate()
        request = main_models.QueryAlertRulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.body):
            request.body_shrink = Utils.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.query_json):
            query['queryJson'] = request.query_json
        body = {}
        if not DaraCore.is_null(request.body_shrink):
            body['body'] = request.body_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryAlertRules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/queryAlertRules',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAlertRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_alert_rules_with_options_async(
        self,
        tmp_req: main_models.QueryAlertRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryAlertRulesResponse:
        tmp_req.validate()
        request = main_models.QueryAlertRulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.body):
            request.body_shrink = Utils.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.query_json):
            query['queryJson'] = request.query_json
        body = {}
        if not DaraCore.is_null(request.body_shrink):
            body['body'] = request.body_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryAlertRules',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/queryAlertRules',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAlertRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_alert_rules(
        self,
        request: main_models.QueryAlertRulesRequest,
    ) -> main_models.QueryAlertRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_alert_rules_with_options(request, headers, runtime)

    async def query_alert_rules_async(
        self,
        request: main_models.QueryAlertRulesRequest,
    ) -> main_models.QueryAlertRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_alert_rules_with_options_async(request, headers, runtime)

    def query_entity_portrait_with_options(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.QueryEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryEntityPortraitResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dimension):
            body['dimension'] = request.dimension
        if not DaraCore.is_null(request.lookback_days):
            body['lookbackDays'] = request.lookback_days
        if not DaraCore.is_null(request.need_raw_evidence):
            body['needRawEvidence'] = request.need_raw_evidence
        if not DaraCore.is_null(request.strict_time_filter):
            body['strictTimeFilter'] = request.strict_time_filter
        if not DaraCore.is_null(request.symptom):
            body['symptom'] = request.symptom
        if not DaraCore.is_null(request.token_budget):
            body['tokenBudget'] = request.token_budget
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryEntityPortraitResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_entity_portrait_with_options_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.QueryEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryEntityPortraitResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dimension):
            body['dimension'] = request.dimension
        if not DaraCore.is_null(request.lookback_days):
            body['lookbackDays'] = request.lookback_days
        if not DaraCore.is_null(request.need_raw_evidence):
            body['needRawEvidence'] = request.need_raw_evidence
        if not DaraCore.is_null(request.strict_time_filter):
            body['strictTimeFilter'] = request.strict_time_filter
        if not DaraCore.is_null(request.symptom):
            body['symptom'] = request.symptom
        if not DaraCore.is_null(request.token_budget):
            body['tokenBudget'] = request.token_budget
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryEntityPortraitResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_entity_portrait(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.QueryEntityPortraitRequest,
    ) -> main_models.QueryEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_entity_portrait_with_options(workspace, entity_type, entity_id, request, headers, runtime)

    async def query_entity_portrait_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.QueryEntityPortraitRequest,
    ) -> main_models.QueryEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_entity_portrait_with_options_async(workspace, entity_type, entity_id, request, headers, runtime)

    def reflect_entity_portrait_with_options(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.ReflectEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ReflectEntityPortraitResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dimension):
            body['dimension'] = request.dimension
        if not DaraCore.is_null(request.max_tokens):
            body['maxTokens'] = request.max_tokens
        if not DaraCore.is_null(request.question):
            body['question'] = request.question
        if not DaraCore.is_null(request.response_schema):
            body['responseSchema'] = request.response_schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReflectEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/reflect',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReflectEntityPortraitResponse(),
            self.call_api(params, req, runtime)
        )

    async def reflect_entity_portrait_with_options_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.ReflectEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ReflectEntityPortraitResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dimension):
            body['dimension'] = request.dimension
        if not DaraCore.is_null(request.max_tokens):
            body['maxTokens'] = request.max_tokens
        if not DaraCore.is_null(request.question):
            body['question'] = request.question
        if not DaraCore.is_null(request.response_schema):
            body['responseSchema'] = request.response_schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReflectEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait/reflect',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReflectEntityPortraitResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reflect_entity_portrait(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.ReflectEntityPortraitRequest,
    ) -> main_models.ReflectEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.reflect_entity_portrait_with_options(workspace, entity_type, entity_id, request, headers, runtime)

    async def reflect_entity_portrait_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.ReflectEntityPortraitRequest,
    ) -> main_models.ReflectEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.reflect_entity_portrait_with_options_async(workspace, entity_type, entity_id, request, headers, runtime)

    def render_alert_metric_with_options(
        self,
        alert_metric_id: str,
        tmp_req: main_models.RenderAlertMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RenderAlertMetricResponse:
        tmp_req.validate()
        request = main_models.RenderAlertMetricShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter_values):
            request.filter_values_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter_values, 'filterValues', 'json')
        if not DaraCore.is_null(tmp_req.param_values):
            request.param_values_shrink = Utils.array_to_string_with_specified_style(tmp_req.param_values, 'paramValues', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_values_shrink):
            query['filterValues'] = request.filter_values_shrink
        if not DaraCore.is_null(request.param_values_shrink):
            query['paramValues'] = request.param_values_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RenderAlertMetric',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertMetrics/{DaraURL.percent_encode(alert_metric_id)}/render',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenderAlertMetricResponse(),
            self.call_api(params, req, runtime)
        )

    async def render_alert_metric_with_options_async(
        self,
        alert_metric_id: str,
        tmp_req: main_models.RenderAlertMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RenderAlertMetricResponse:
        tmp_req.validate()
        request = main_models.RenderAlertMetricShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter_values):
            request.filter_values_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter_values, 'filterValues', 'json')
        if not DaraCore.is_null(tmp_req.param_values):
            request.param_values_shrink = Utils.array_to_string_with_specified_style(tmp_req.param_values, 'paramValues', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_values_shrink):
            query['filterValues'] = request.filter_values_shrink
        if not DaraCore.is_null(request.param_values_shrink):
            query['paramValues'] = request.param_values_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RenderAlertMetric',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertMetrics/{DaraURL.percent_encode(alert_metric_id)}/render',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenderAlertMetricResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def render_alert_metric(
        self,
        alert_metric_id: str,
        request: main_models.RenderAlertMetricRequest,
    ) -> main_models.RenderAlertMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.render_alert_metric_with_options(alert_metric_id, request, headers, runtime)

    async def render_alert_metric_async(
        self,
        alert_metric_id: str,
        request: main_models.RenderAlertMetricRequest,
    ) -> main_models.RenderAlertMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.render_alert_metric_with_options_async(alert_metric_id, request, headers, runtime)

    def resend_verify_activate_with_options(
        self,
        contact_id: str,
        request: main_models.ResendVerifyActivateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResendVerifyActivateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.channel_type):
            body['channelType'] = request.channel_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ResendVerifyActivate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact/{DaraURL.percent_encode(contact_id)}/action/reSendVerifyActivate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResendVerifyActivateResponse(),
            self.call_api(params, req, runtime)
        )

    async def resend_verify_activate_with_options_async(
        self,
        contact_id: str,
        request: main_models.ResendVerifyActivateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResendVerifyActivateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.channel_type):
            body['channelType'] = request.channel_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ResendVerifyActivate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact/{DaraURL.percent_encode(contact_id)}/action/reSendVerifyActivate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResendVerifyActivateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def resend_verify_activate(
        self,
        contact_id: str,
        request: main_models.ResendVerifyActivateRequest,
    ) -> main_models.ResendVerifyActivateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.resend_verify_activate_with_options(contact_id, request, headers, runtime)

    async def resend_verify_activate_async(
        self,
        contact_id: str,
        request: main_models.ResendVerifyActivateRequest,
    ) -> main_models.ResendVerifyActivateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.resend_verify_activate_with_options_async(contact_id, request, headers, runtime)

    def resolve_incident_with_options(
        self,
        uuid: str,
        request: main_models.ResolveIncidentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResolveIncidentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        body = {}
        if not DaraCore.is_null(request.operator_contact_id):
            body['operatorContactId'] = request.operator_contact_id
        if not DaraCore.is_null(request.operator_name):
            body['operatorName'] = request.operator_name
        if not DaraCore.is_null(request.root_cause_category):
            body['rootCauseCategory'] = request.root_cause_category
        if not DaraCore.is_null(request.solution):
            body['solution'] = request.solution
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ResolveIncident',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/incident/pop/{DaraURL.percent_encode(uuid)}/resolve',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResolveIncidentResponse(),
            self.call_api(params, req, runtime)
        )

    async def resolve_incident_with_options_async(
        self,
        uuid: str,
        request: main_models.ResolveIncidentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResolveIncidentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        body = {}
        if not DaraCore.is_null(request.operator_contact_id):
            body['operatorContactId'] = request.operator_contact_id
        if not DaraCore.is_null(request.operator_name):
            body['operatorName'] = request.operator_name
        if not DaraCore.is_null(request.root_cause_category):
            body['rootCauseCategory'] = request.root_cause_category
        if not DaraCore.is_null(request.solution):
            body['solution'] = request.solution
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ResolveIncident',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/incident/pop/{DaraURL.percent_encode(uuid)}/resolve',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResolveIncidentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def resolve_incident(
        self,
        uuid: str,
        request: main_models.ResolveIncidentRequest,
    ) -> main_models.ResolveIncidentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.resolve_incident_with_options(uuid, request, headers, runtime)

    async def resolve_incident_async(
        self,
        uuid: str,
        request: main_models.ResolveIncidentRequest,
    ) -> main_models.ResolveIncidentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.resolve_incident_with_options_async(uuid, request, headers, runtime)

    def search_context_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.SearchContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SearchContextResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.filter):
            body['filter'] = request.filter
        if not DaraCore.is_null(request.formatted):
            body['formatted'] = request.formatted
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.retrieval_option):
            body['retrievalOption'] = request.retrieval_option
        if not DaraCore.is_null(request.threshold):
            body['threshold'] = request.threshold
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SearchContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/search',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SearchContextResponse(),
            self.call_api(params, req, runtime)
        )

    async def search_context_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.SearchContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SearchContextResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.filter):
            body['filter'] = request.filter
        if not DaraCore.is_null(request.formatted):
            body['formatted'] = request.formatted
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.retrieval_option):
            body['retrievalOption'] = request.retrieval_option
        if not DaraCore.is_null(request.threshold):
            body['threshold'] = request.threshold
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SearchContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/search',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SearchContextResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def search_context(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.SearchContextRequest,
    ) -> main_models.SearchContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.search_context_with_options(workspace, context_store_name, request, headers, runtime)

    async def search_context_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.SearchContextRequest,
    ) -> main_models.SearchContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.search_context_with_options_async(workspace, context_store_name, request, headers, runtime)

    def search_memories_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.SearchMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SearchMemoriesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.filters):
            body['filters'] = request.filters
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.rerank):
            body['rerank'] = request.rerank
        if not DaraCore.is_null(request.retrieval_option):
            body['retrievalOption'] = request.retrieval_option
        if not DaraCore.is_null(request.run_id):
            body['runId'] = request.run_id
        if not DaraCore.is_null(request.search_type):
            body['searchType'] = request.search_type
        if not DaraCore.is_null(request.threshold):
            body['threshold'] = request.threshold
        if not DaraCore.is_null(request.top_k):
            body['topK'] = request.top_k
        if not DaraCore.is_null(request.user_id):
            body['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SearchMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/search',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SearchMemoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def search_memories_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.SearchMemoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SearchMemoriesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['agentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.filters):
            body['filters'] = request.filters
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.rerank):
            body['rerank'] = request.rerank
        if not DaraCore.is_null(request.retrieval_option):
            body['retrievalOption'] = request.retrieval_option
        if not DaraCore.is_null(request.run_id):
            body['runId'] = request.run_id
        if not DaraCore.is_null(request.search_type):
            body['searchType'] = request.search_type
        if not DaraCore.is_null(request.threshold):
            body['threshold'] = request.threshold
        if not DaraCore.is_null(request.top_k):
            body['topK'] = request.top_k
        if not DaraCore.is_null(request.user_id):
            body['userId'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SearchMemories',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/search',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SearchMemoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def search_memories(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.SearchMemoriesRequest,
    ) -> main_models.SearchMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.search_memories_with_options(workspace, memory_store_name, request, headers, runtime)

    async def search_memories_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.SearchMemoriesRequest,
    ) -> main_models.SearchMemoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.search_memories_with_options_async(workspace, memory_store_name, request, headers, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_id):
            body['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def tag_resources_with_options_async(
        self,
        request: main_models.TagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_id):
            body['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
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
        headers = {}
        return self.tag_resources_with_options(request, headers, runtime)

    async def tag_resources_async(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.tag_resources_with_options_async(request, headers, runtime)

    def untag_resources_with_options(
        self,
        tmp_req: main_models.UntagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        tmp_req.validate()
        request = main_models.UntagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag_key):
            request.tag_key_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_key, 'tagKey', 'json')
        query = {}
        if not DaraCore.is_null(request.all):
            query['all'] = request.all
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key_shrink):
            query['tagKey'] = request.tag_key_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def untag_resources_with_options_async(
        self,
        tmp_req: main_models.UntagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        tmp_req.validate()
        request = main_models.UntagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag_key):
            request.tag_key_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_key, 'tagKey', 'json')
        query = {}
        if not DaraCore.is_null(request.all):
            query['all'] = request.all
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key_shrink):
            query['tagKey'] = request.tag_key_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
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
        headers = {}
        return self.untag_resources_with_options(request, headers, runtime)

    async def untag_resources_async(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.untag_resources_with_options_async(request, headers, runtime)

    def update_addon_release_with_options(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.UpdateAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAddonReleaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.addon_version):
            body['addonVersion'] = request.addon_version
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.entity_rules):
            body['entityRules'] = request.entity_rules
        if not DaraCore.is_null(request.values):
            body['values'] = request.values
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases/{DaraURL.percent_encode(release_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAddonReleaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_addon_release_with_options_async(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.UpdateAddonReleaseRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAddonReleaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.addon_version):
            body['addonVersion'] = request.addon_version
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.entity_rules):
            body['entityRules'] = request.entity_rules
        if not DaraCore.is_null(request.values):
            body['values'] = request.values
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAddonRelease',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(policy_id)}/addon-releases/{DaraURL.percent_encode(release_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAddonReleaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_addon_release(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.UpdateAddonReleaseRequest,
    ) -> main_models.UpdateAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_addon_release_with_options(release_name, policy_id, request, headers, runtime)

    async def update_addon_release_async(
        self,
        release_name: str,
        policy_id: str,
        request: main_models.UpdateAddonReleaseRequest,
    ) -> main_models.UpdateAddonReleaseResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_addon_release_with_options_async(release_name, policy_id, request, headers, runtime)

    def update_agg_task_group_with_options(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAggTaskGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agg_task_group_config):
            body['aggTaskGroupConfig'] = request.agg_task_group_config
        if not DaraCore.is_null(request.agg_task_group_config_type):
            body['aggTaskGroupConfigType'] = request.agg_task_group_config_type
        if not DaraCore.is_null(request.agg_task_group_name):
            body['aggTaskGroupName'] = request.agg_task_group_name
        if not DaraCore.is_null(request.cron_expr):
            body['cronExpr'] = request.cron_expr
        if not DaraCore.is_null(request.delay):
            body['delay'] = request.delay
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.max_retries):
            body['maxRetries'] = request.max_retries
        if not DaraCore.is_null(request.max_run_time_in_seconds):
            body['maxRunTimeInSeconds'] = request.max_run_time_in_seconds
        if not DaraCore.is_null(request.precheck_string):
            body['precheckString'] = request.precheck_string
        if not DaraCore.is_null(request.schedule_mode):
            body['scheduleMode'] = request.schedule_mode
        if not DaraCore.is_null(request.schedule_time_expr):
            body['scheduleTimeExpr'] = request.schedule_time_expr
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.target_prometheus_id):
            body['targetPrometheusId'] = request.target_prometheus_id
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAggTaskGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_agg_task_group_with_options_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAggTaskGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agg_task_group_config):
            body['aggTaskGroupConfig'] = request.agg_task_group_config
        if not DaraCore.is_null(request.agg_task_group_config_type):
            body['aggTaskGroupConfigType'] = request.agg_task_group_config_type
        if not DaraCore.is_null(request.agg_task_group_name):
            body['aggTaskGroupName'] = request.agg_task_group_name
        if not DaraCore.is_null(request.cron_expr):
            body['cronExpr'] = request.cron_expr
        if not DaraCore.is_null(request.delay):
            body['delay'] = request.delay
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.max_retries):
            body['maxRetries'] = request.max_retries
        if not DaraCore.is_null(request.max_run_time_in_seconds):
            body['maxRunTimeInSeconds'] = request.max_run_time_in_seconds
        if not DaraCore.is_null(request.precheck_string):
            body['precheckString'] = request.precheck_string
        if not DaraCore.is_null(request.schedule_mode):
            body['scheduleMode'] = request.schedule_mode
        if not DaraCore.is_null(request.schedule_time_expr):
            body['scheduleTimeExpr'] = request.schedule_time_expr
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.target_prometheus_id):
            body['targetPrometheusId'] = request.target_prometheus_id
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAggTaskGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAggTaskGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_agg_task_group(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupRequest,
    ) -> main_models.UpdateAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_agg_task_group_with_options(instance_id, group_id, request, headers, runtime)

    async def update_agg_task_group_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupRequest,
    ) -> main_models.UpdateAggTaskGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_agg_task_group_with_options_async(instance_id, group_id, request, headers, runtime)

    def update_agg_task_group_status_with_options(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAggTaskGroupStatusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAggTaskGroupStatus',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}/status',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAggTaskGroupStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_agg_task_group_status_with_options_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAggTaskGroupStatusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAggTaskGroupStatus',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(instance_id)}/agg-task-groups/{DaraURL.percent_encode(group_id)}/status',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAggTaskGroupStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_agg_task_group_status(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupStatusRequest,
    ) -> main_models.UpdateAggTaskGroupStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_agg_task_group_status_with_options(instance_id, group_id, request, headers, runtime)

    async def update_agg_task_group_status_async(
        self,
        instance_id: str,
        group_id: str,
        request: main_models.UpdateAggTaskGroupStatusRequest,
    ) -> main_models.UpdateAggTaskGroupStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_agg_task_group_status_with_options_async(instance_id, group_id, request, headers, runtime)

    def update_alert_action_with_options(
        self,
        alert_action_id: str,
        request: main_models.UpdateAlertActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertActionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_action_name):
            body['alertActionName'] = request.alert_action_name
        if not DaraCore.is_null(request.eb_param):
            body['ebParam'] = request.eb_param
        if not DaraCore.is_null(request.ess_param):
            body['essParam'] = request.ess_param
        if not DaraCore.is_null(request.fc_3param):
            body['fc3Param'] = request.fc_3param
        if not DaraCore.is_null(request.fc_param):
            body['fcParam'] = request.fc_param
        if not DaraCore.is_null(request.mns_param):
            body['mnsParam'] = request.mns_param
        if not DaraCore.is_null(request.pager_duty_param):
            body['pagerDutyParam'] = request.pager_duty_param
        if not DaraCore.is_null(request.sls_param):
            body['slsParam'] = request.sls_param
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.webhook_param):
            body['webhookParam'] = request.webhook_param
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertAction',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertAction/{DaraURL.percent_encode(alert_action_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertActionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_alert_action_with_options_async(
        self,
        alert_action_id: str,
        request: main_models.UpdateAlertActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertActionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_action_name):
            body['alertActionName'] = request.alert_action_name
        if not DaraCore.is_null(request.eb_param):
            body['ebParam'] = request.eb_param
        if not DaraCore.is_null(request.ess_param):
            body['essParam'] = request.ess_param
        if not DaraCore.is_null(request.fc_3param):
            body['fc3Param'] = request.fc_3param
        if not DaraCore.is_null(request.fc_param):
            body['fcParam'] = request.fc_param
        if not DaraCore.is_null(request.mns_param):
            body['mnsParam'] = request.mns_param
        if not DaraCore.is_null(request.pager_duty_param):
            body['pagerDutyParam'] = request.pager_duty_param
        if not DaraCore.is_null(request.sls_param):
            body['slsParam'] = request.sls_param
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.webhook_param):
            body['webhookParam'] = request.webhook_param
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertAction',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertAction/{DaraURL.percent_encode(alert_action_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertActionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_alert_action(
        self,
        alert_action_id: str,
        request: main_models.UpdateAlertActionRequest,
    ) -> main_models.UpdateAlertActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_alert_action_with_options(alert_action_id, request, headers, runtime)

    async def update_alert_action_async(
        self,
        alert_action_id: str,
        request: main_models.UpdateAlertActionRequest,
    ) -> main_models.UpdateAlertActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_alert_action_with_options_async(alert_action_id, request, headers, runtime)

    def update_alert_event_integration_policy_with_options(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertEventIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_alert_event_integration_policy_with_options_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertEventIntegrationPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertEventIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertEventIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_alert_event_integration_policy(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyRequest,
    ) -> main_models.UpdateAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_alert_event_integration_policy_with_options(alert_event_integration_policy_id, request, headers, runtime)

    async def update_alert_event_integration_policy_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyRequest,
    ) -> main_models.UpdateAlertEventIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_alert_event_integration_policy_with_options_async(alert_event_integration_policy_id, request, headers, runtime)

    def update_alert_event_integration_policy_token_with_options(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertEventIntegrationPolicyTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertEventIntegrationPolicyToken',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}/updateToken',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertEventIntegrationPolicyTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_alert_event_integration_policy_token_with_options_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertEventIntegrationPolicyTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertEventIntegrationPolicyToken',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertEventIntegrationPolicies/{DaraURL.percent_encode(alert_event_integration_policy_id)}/updateToken',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertEventIntegrationPolicyTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_alert_event_integration_policy_token(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyTokenRequest,
    ) -> main_models.UpdateAlertEventIntegrationPolicyTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_alert_event_integration_policy_token_with_options(alert_event_integration_policy_id, request, headers, runtime)

    async def update_alert_event_integration_policy_token_async(
        self,
        alert_event_integration_policy_id: str,
        request: main_models.UpdateAlertEventIntegrationPolicyTokenRequest,
    ) -> main_models.UpdateAlertEventIntegrationPolicyTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_alert_event_integration_policy_token_with_options_async(alert_event_integration_policy_id, request, headers, runtime)

    def update_alert_notify_template_with_options(
        self,
        alert_notify_template_id: str,
        request: main_models.UpdateAlertNotifyTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertNotifyTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_notify_template_name):
            body['alertNotifyTemplateName'] = request.alert_notify_template_name
        if not DaraCore.is_null(request.templates):
            body['templates'] = request.templates
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertNotifyTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplate/{DaraURL.percent_encode(alert_notify_template_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertNotifyTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_alert_notify_template_with_options_async(
        self,
        alert_notify_template_id: str,
        request: main_models.UpdateAlertNotifyTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertNotifyTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.alert_notify_template_name):
            body['alertNotifyTemplateName'] = request.alert_notify_template_name
        if not DaraCore.is_null(request.templates):
            body['templates'] = request.templates
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertNotifyTemplate',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/alertNotifyTemplate/{DaraURL.percent_encode(alert_notify_template_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertNotifyTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_alert_notify_template(
        self,
        alert_notify_template_id: str,
        request: main_models.UpdateAlertNotifyTemplateRequest,
    ) -> main_models.UpdateAlertNotifyTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_alert_notify_template_with_options(alert_notify_template_id, request, headers, runtime)

    async def update_alert_notify_template_async(
        self,
        alert_notify_template_id: str,
        request: main_models.UpdateAlertNotifyTemplateRequest,
    ) -> main_models.UpdateAlertNotifyTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_alert_notify_template_with_options_async(alert_notify_template_id, request, headers, runtime)

    def update_alert_robot_with_options(
        self,
        robot_id: str,
        request: main_models.UpdateAlertRobotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertRobotResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.robot_sign_key):
            body['robotSignKey'] = request.robot_sign_key
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertRobot',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robot/{DaraURL.percent_encode(robot_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertRobotResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_alert_robot_with_options_async(
        self,
        robot_id: str,
        request: main_models.UpdateAlertRobotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertRobotResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.robot_sign_key):
            body['robotSignKey'] = request.robot_sign_key
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertRobot',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/robot/{DaraURL.percent_encode(robot_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertRobotResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_alert_robot(
        self,
        robot_id: str,
        request: main_models.UpdateAlertRobotRequest,
    ) -> main_models.UpdateAlertRobotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_alert_robot_with_options(robot_id, request, headers, runtime)

    async def update_alert_robot_async(
        self,
        robot_id: str,
        request: main_models.UpdateAlertRobotRequest,
    ) -> main_models.UpdateAlertRobotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_alert_robot_with_options_async(robot_id, request, headers, runtime)

    def update_alert_webhook_with_options(
        self,
        webhook_id: str,
        request: main_models.UpdateAlertWebhookRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertWebhookResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content_type):
            body['contentType'] = request.content_type
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertWebhook',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhook/{DaraURL.percent_encode(webhook_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertWebhookResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_alert_webhook_with_options_async(
        self,
        webhook_id: str,
        request: main_models.UpdateAlertWebhookRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAlertWebhookResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content_type):
            body['contentType'] = request.content_type
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.url):
            body['url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAlertWebhook',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/webhook/{DaraURL.percent_encode(webhook_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAlertWebhookResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_alert_webhook(
        self,
        webhook_id: str,
        request: main_models.UpdateAlertWebhookRequest,
    ) -> main_models.UpdateAlertWebhookResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_alert_webhook_with_options(webhook_id, request, headers, runtime)

    async def update_alert_webhook_async(
        self,
        webhook_id: str,
        request: main_models.UpdateAlertWebhookRequest,
    ) -> main_models.UpdateAlertWebhookResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_alert_webhook_with_options_async(webhook_id, request, headers, runtime)

    def update_biz_trace_with_options(
        self,
        biz_trace_id: str,
        request: main_models.UpdateBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateBizTraceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.advanced_config):
            body['advancedConfig'] = request.advanced_config
        if not DaraCore.is_null(request.biz_trace_name):
            body['bizTraceName'] = request.biz_trace_name
        if not DaraCore.is_null(request.rule_config):
            body['ruleConfig'] = request.rule_config
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace/{DaraURL.percent_encode(biz_trace_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateBizTraceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_biz_trace_with_options_async(
        self,
        biz_trace_id: str,
        request: main_models.UpdateBizTraceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateBizTraceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.advanced_config):
            body['advancedConfig'] = request.advanced_config
        if not DaraCore.is_null(request.biz_trace_name):
            body['bizTraceName'] = request.biz_trace_name
        if not DaraCore.is_null(request.rule_config):
            body['ruleConfig'] = request.rule_config
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateBizTrace',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/bizTrace/{DaraURL.percent_encode(biz_trace_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateBizTraceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_biz_trace(
        self,
        biz_trace_id: str,
        request: main_models.UpdateBizTraceRequest,
    ) -> main_models.UpdateBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_biz_trace_with_options(biz_trace_id, request, headers, runtime)

    async def update_biz_trace_async(
        self,
        biz_trace_id: str,
        request: main_models.UpdateBizTraceRequest,
    ) -> main_models.UpdateBizTraceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_biz_trace_with_options_async(biz_trace_id, request, headers, runtime)

    def update_contact_with_options(
        self,
        contact_id: str,
        request: main_models.UpdateContactRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContactResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.email):
            body['email'] = request.email
        if not DaraCore.is_null(request.im_user_ids):
            body['imUserIds'] = request.im_user_ids
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.phone):
            body['phone'] = request.phone
        if not DaraCore.is_null(request.phone_code):
            body['phoneCode'] = request.phone_code
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContact',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact/{DaraURL.percent_encode(contact_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContactResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_contact_with_options_async(
        self,
        contact_id: str,
        request: main_models.UpdateContactRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContactResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.email):
            body['email'] = request.email
        if not DaraCore.is_null(request.im_user_ids):
            body['imUserIds'] = request.im_user_ids
        if not DaraCore.is_null(request.lang):
            body['lang'] = request.lang
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.phone):
            body['phone'] = request.phone
        if not DaraCore.is_null(request.phone_code):
            body['phoneCode'] = request.phone_code
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContact',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contact/{DaraURL.percent_encode(contact_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContactResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_contact(
        self,
        contact_id: str,
        request: main_models.UpdateContactRequest,
    ) -> main_models.UpdateContactResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_contact_with_options(contact_id, request, headers, runtime)

    async def update_contact_async(
        self,
        contact_id: str,
        request: main_models.UpdateContactRequest,
    ) -> main_models.UpdateContactResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_contact_with_options_async(contact_id, request, headers, runtime)

    def update_contact_group_with_options(
        self,
        contact_group_id: str,
        request: main_models.UpdateContactGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContactGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contacts):
            body['contacts'] = request.contacts
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContactGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroup/{DaraURL.percent_encode(contact_group_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContactGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_contact_group_with_options_async(
        self,
        contact_group_id: str,
        request: main_models.UpdateContactGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContactGroupResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contacts):
            body['contacts'] = request.contacts
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContactGroup',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/contactGroup/{DaraURL.percent_encode(contact_group_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContactGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_contact_group(
        self,
        contact_group_id: str,
        request: main_models.UpdateContactGroupRequest,
    ) -> main_models.UpdateContactGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_contact_group_with_options(contact_group_id, request, headers, runtime)

    async def update_contact_group_async(
        self,
        contact_group_id: str,
        request: main_models.UpdateContactGroupRequest,
    ) -> main_models.UpdateContactGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_contact_group_with_options_async(contact_group_id, request, headers, runtime)

    def update_context_with_options(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.UpdateContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        if not DaraCore.is_null(request.experience):
            body['experience'] = request.experience
        if not DaraCore.is_null(request.metadata):
            body['metadata'] = request.metadata
        if not DaraCore.is_null(request.payload):
            body['payload'] = request.payload
        if not DaraCore.is_null(request.trigger_condition):
            body['triggerCondition'] = request.trigger_condition
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/{DaraURL.percent_encode(context_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.UpdateContextRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        if not DaraCore.is_null(request.experience):
            body['experience'] = request.experience
        if not DaraCore.is_null(request.metadata):
            body['metadata'] = request.metadata
        if not DaraCore.is_null(request.payload):
            body['payload'] = request.payload
        if not DaraCore.is_null(request.trigger_condition):
            body['triggerCondition'] = request.trigger_condition
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContext',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/{DaraURL.percent_encode(context_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.UpdateContextRequest,
    ) -> main_models.UpdateContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_context_with_options(workspace, context_store_name, context_id, request, headers, runtime)

    async def update_context_async(
        self,
        workspace: str,
        context_store_name: str,
        context_id: str,
        request: main_models.UpdateContextRequest,
    ) -> main_models.UpdateContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_context_with_options_async(workspace, context_store_name, context_id, request, headers, runtime)

    def update_context_store_with_options(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.dataset):
            body['dataset'] = request.dataset
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_store_with_options_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.dataset):
            body['dataset'] = request.dataset
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_store(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
    ) -> main_models.UpdateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_context_store_with_options(workspace, context_store_name, request, headers, runtime)

    async def update_context_store_async(
        self,
        workspace: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
    ) -> main_models.UpdateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_context_store_with_options_async(workspace, context_store_name, request, headers, runtime)

    def update_data_pipeline_with_options(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdateDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDataPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.expected_version):
            body['expectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.outputs):
            body['outputs'] = request.outputs
        if not DaraCore.is_null(request.processors):
            body['processors'] = request.processors
        if not DaraCore.is_null(request.sinks):
            body['sinks'] = request.sinks
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDataPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_data_pipeline_with_options_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdateDataPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDataPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.expected_version):
            body['expectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.outputs):
            body['outputs'] = request.outputs
        if not DaraCore.is_null(request.processors):
            body['processors'] = request.processors
        if not DaraCore.is_null(request.sinks):
            body['sinks'] = request.sinks
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDataPipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/datapipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDataPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_data_pipeline(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdateDataPipelineRequest,
    ) -> main_models.UpdateDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_data_pipeline_with_options(workspace, pipeline_name, request, headers, runtime)

    async def update_data_pipeline_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdateDataPipelineRequest,
    ) -> main_models.UpdateDataPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_data_pipeline_with_options_async(workspace, pipeline_name, request, headers, runtime)

    def update_dataset_with_options(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDatasetResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDatasetResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_dataset_with_options_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDatasetResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDataset',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/dataset/{DaraURL.percent_encode(dataset_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDatasetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_dataset(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
    ) -> main_models.UpdateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_dataset_with_options(workspace, dataset_name, request, headers, runtime)

    async def update_dataset_async(
        self,
        workspace: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
    ) -> main_models.UpdateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_dataset_with_options_async(workspace, dataset_name, request, headers, runtime)

    def update_delivery_task_with_options(
        self,
        task_id: str,
        request: main_models.UpdateDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDeliveryTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_source_id):
            body['dataSourceId'] = request.data_source_id
        if not DaraCore.is_null(request.external_labels):
            body['externalLabels'] = request.external_labels
        if not DaraCore.is_null(request.label_filters):
            body['labelFilters'] = request.label_filters
        if not DaraCore.is_null(request.label_filters_type):
            body['labelFiltersType'] = request.label_filters_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.sink_list):
            body['sinkList'] = request.sink_list
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.task_description):
            body['taskDescription'] = request.task_description
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-task/{DaraURL.percent_encode(task_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDeliveryTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_delivery_task_with_options_async(
        self,
        task_id: str,
        request: main_models.UpdateDeliveryTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDeliveryTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_source_id):
            body['dataSourceId'] = request.data_source_id
        if not DaraCore.is_null(request.external_labels):
            body['externalLabels'] = request.external_labels
        if not DaraCore.is_null(request.label_filters):
            body['labelFilters'] = request.label_filters
        if not DaraCore.is_null(request.label_filters_type):
            body['labelFiltersType'] = request.label_filters_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.sink_list):
            body['sinkList'] = request.sink_list
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.task_description):
            body['taskDescription'] = request.task_description
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDeliveryTask',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/delivery-task/{DaraURL.percent_encode(task_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDeliveryTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_delivery_task(
        self,
        task_id: str,
        request: main_models.UpdateDeliveryTaskRequest,
    ) -> main_models.UpdateDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_delivery_task_with_options(task_id, request, headers, runtime)

    async def update_delivery_task_async(
        self,
        task_id: str,
        request: main_models.UpdateDeliveryTaskRequest,
    ) -> main_models.UpdateDeliveryTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_delivery_task_with_options_async(task_id, request, headers, runtime)

    def update_digital_employee_skill_with_options(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDigitalEmployeeSkillResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        if not DaraCore.is_null(request.remark):
            body['remark'] = request.remark
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDigitalEmployeeSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_digital_employee_skill_with_options_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateDigitalEmployeeSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDigitalEmployeeSkillResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        if not DaraCore.is_null(request.remark):
            body['remark'] = request.remark
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDigitalEmployeeSkill',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDigitalEmployeeSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_digital_employee_skill(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateDigitalEmployeeSkillRequest,
    ) -> main_models.UpdateDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_digital_employee_skill_with_options(name, skill_name, request, headers, runtime)

    async def update_digital_employee_skill_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateDigitalEmployeeSkillRequest,
    ) -> main_models.UpdateDigitalEmployeeSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_digital_employee_skill_with_options_async(name, skill_name, request, headers, runtime)

    def update_integration_policy_with_options(
        self,
        integration_policy_id: str,
        request: main_models.UpdateIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateIntegrationPolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.fee_package):
            body['feePackage'] = request.fee_package
        if not DaraCore.is_null(request.policy_name):
            body['policyName'] = request.policy_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(integration_policy_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateIntegrationPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_integration_policy_with_options_async(
        self,
        integration_policy_id: str,
        request: main_models.UpdateIntegrationPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateIntegrationPolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.fee_package):
            body['feePackage'] = request.fee_package
        if not DaraCore.is_null(request.policy_name):
            body['policyName'] = request.policy_name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateIntegrationPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/integration-policies/{DaraURL.percent_encode(integration_policy_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateIntegrationPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_integration_policy(
        self,
        integration_policy_id: str,
        request: main_models.UpdateIntegrationPolicyRequest,
    ) -> main_models.UpdateIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_integration_policy_with_options(integration_policy_id, request, headers, runtime)

    async def update_integration_policy_async(
        self,
        integration_policy_id: str,
        request: main_models.UpdateIntegrationPolicyRequest,
    ) -> main_models.UpdateIntegrationPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_integration_policy_with_options_async(integration_policy_id, request, headers, runtime)

    def update_maintain_window_with_options(
        self,
        maintain_window_id: str,
        request: main_models.UpdateMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMaintainWindowResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_maintain_window_with_options_async(
        self,
        maintain_window_id: str,
        request: main_models.UpdateMaintainWindowRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMaintainWindowResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMaintainWindow',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/maintainWindows/{DaraURL.percent_encode(maintain_window_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMaintainWindowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_maintain_window(
        self,
        maintain_window_id: str,
        request: main_models.UpdateMaintainWindowRequest,
    ) -> main_models.UpdateMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_maintain_window_with_options(maintain_window_id, request, headers, runtime)

    async def update_maintain_window_async(
        self,
        maintain_window_id: str,
        request: main_models.UpdateMaintainWindowRequest,
    ) -> main_models.UpdateMaintainWindowResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_maintain_window_with_options_async(maintain_window_id, request, headers, runtime)

    def update_managed_collector_with_options(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.UpdateManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateManagedCollectorResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.collector_version):
            body['collectorVersion'] = request.collector_version
        if not DaraCore.is_null(request.config_yaml):
            body['configYaml'] = request.config_yaml
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.expected_version):
            body['expectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.protocols):
            body['protocols'] = request.protocols
        if not DaraCore.is_null(request.restore_previous):
            body['restorePrevious'] = request.restore_previous
        if not DaraCore.is_null(request.telemetry):
            body['telemetry'] = request.telemetry
        if not DaraCore.is_null(request.tls_secret_ref):
            body['tlsSecretRef'] = request.tls_secret_ref
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/{DaraURL.percent_encode(collector_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateManagedCollectorResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_managed_collector_with_options_async(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.UpdateManagedCollectorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateManagedCollectorResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.collector_version):
            body['collectorVersion'] = request.collector_version
        if not DaraCore.is_null(request.config_yaml):
            body['configYaml'] = request.config_yaml
        if not DaraCore.is_null(request.dry_run):
            body['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.expected_version):
            body['expectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.protocols):
            body['protocols'] = request.protocols
        if not DaraCore.is_null(request.restore_previous):
            body['restorePrevious'] = request.restore_previous
        if not DaraCore.is_null(request.telemetry):
            body['telemetry'] = request.telemetry
        if not DaraCore.is_null(request.tls_secret_ref):
            body['tlsSecretRef'] = request.tls_secret_ref
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateManagedCollector',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/managedcollector/{DaraURL.percent_encode(collector_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateManagedCollectorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_managed_collector(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.UpdateManagedCollectorRequest,
    ) -> main_models.UpdateManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_managed_collector_with_options(workspace, collector_id, request, headers, runtime)

    async def update_managed_collector_async(
        self,
        workspace: str,
        collector_id: str,
        request: main_models.UpdateManagedCollectorRequest,
    ) -> main_models.UpdateManagedCollectorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_managed_collector_with_options_async(workspace, collector_id, request, headers, runtime)

    def update_memory_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.UpdateMemoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMemoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.metadata):
            body['metadata'] = request.metadata
        if not DaraCore.is_null(request.text):
            body['text'] = request.text
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMemory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMemoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_memory_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.UpdateMemoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMemoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.metadata):
            body['metadata'] = request.metadata
        if not DaraCore.is_null(request.text):
            body['text'] = request.text
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMemory',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}/memory/{DaraURL.percent_encode(memory_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMemoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_memory(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.UpdateMemoryRequest,
    ) -> main_models.UpdateMemoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_memory_with_options(workspace, memory_store_name, memory_id, request, headers, runtime)

    async def update_memory_async(
        self,
        workspace: str,
        memory_store_name: str,
        memory_id: str,
        request: main_models.UpdateMemoryRequest,
    ) -> main_models.UpdateMemoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_memory_with_options_async(workspace, memory_store_name, memory_id, request, headers, runtime)

    def update_memory_store_with_options(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.UpdateMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMemoryStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.custom_extraction_strategies):
            body['customExtractionStrategies'] = request.custom_extraction_strategies
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.extraction_strategies):
            body['extractionStrategies'] = request.extraction_strategies
        if not DaraCore.is_null(request.short_term_ttl):
            body['shortTermTtl'] = request.short_term_ttl
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMemoryStoreResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_memory_store_with_options_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.UpdateMemoryStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMemoryStoreResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.custom_extraction_strategies):
            body['customExtractionStrategies'] = request.custom_extraction_strategies
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.extraction_strategies):
            body['extractionStrategies'] = request.extraction_strategies
        if not DaraCore.is_null(request.short_term_ttl):
            body['shortTermTtl'] = request.short_term_ttl
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMemoryStore',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/memorystore/{DaraURL.percent_encode(memory_store_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMemoryStoreResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_memory_store(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.UpdateMemoryStoreRequest,
    ) -> main_models.UpdateMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_memory_store_with_options(workspace, memory_store_name, request, headers, runtime)

    async def update_memory_store_async(
        self,
        workspace: str,
        memory_store_name: str,
        request: main_models.UpdateMemoryStoreRequest,
    ) -> main_models.UpdateMemoryStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_memory_store_with_options_async(workspace, memory_store_name, request, headers, runtime)

    def update_notify_policy_with_options(
        self,
        request: main_models.UpdateNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/update',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNotifyPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_notify_policy_with_options_async(
        self,
        request: main_models.UpdateNotifyPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNotifyPolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNotifyPolicy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/api/eventbase/notify-policy/update',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNotifyPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_notify_policy(
        self,
        request: main_models.UpdateNotifyPolicyRequest,
    ) -> main_models.UpdateNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_notify_policy_with_options(request, headers, runtime)

    async def update_notify_policy_async(
        self,
        request: main_models.UpdateNotifyPolicyRequest,
    ) -> main_models.UpdateNotifyPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_notify_policy_with_options_async(request, headers, runtime)

    def update_notify_strategy_with_options(
        self,
        notify_strategy_id: str,
        request: main_models.UpdateNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNotifyStrategyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_notify_strategy_with_options_async(
        self,
        notify_strategy_id: str,
        request: main_models.UpdateNotifyStrategyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNotifyStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNotifyStrategy',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/notifyStrategies/{DaraURL.percent_encode(notify_strategy_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNotifyStrategyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_notify_strategy(
        self,
        notify_strategy_id: str,
        request: main_models.UpdateNotifyStrategyRequest,
    ) -> main_models.UpdateNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_notify_strategy_with_options(notify_strategy_id, request, headers, runtime)

    async def update_notify_strategy_async(
        self,
        notify_strategy_id: str,
        request: main_models.UpdateNotifyStrategyRequest,
    ) -> main_models.UpdateNotifyStrategyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_notify_strategy_with_options_async(notify_strategy_id, request, headers, runtime)

    def update_oncall_schedule_with_options(
        self,
        oncall_schedule_id: str,
        request: main_models.UpdateOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOncallScheduleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.oncall_schedule_name):
            body['oncallScheduleName'] = request.oncall_schedule_name
        if not DaraCore.is_null(request.rotations):
            body['rotations'] = request.rotations
        if not DaraCore.is_null(request.shift_robot_id):
            body['shiftRobotId'] = request.shift_robot_id
        if not DaraCore.is_null(request.substitudes):
            body['substitudes'] = request.substitudes
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOncallScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_oncall_schedule_with_options_async(
        self,
        oncall_schedule_id: str,
        request: main_models.UpdateOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOncallScheduleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.oncall_schedule_name):
            body['oncallScheduleName'] = request.oncall_schedule_name
        if not DaraCore.is_null(request.rotations):
            body['rotations'] = request.rotations
        if not DaraCore.is_null(request.shift_robot_id):
            body['shiftRobotId'] = request.shift_robot_id
        if not DaraCore.is_null(request.substitudes):
            body['substitudes'] = request.substitudes
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOncallScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_oncall_schedule(
        self,
        oncall_schedule_id: str,
        request: main_models.UpdateOncallScheduleRequest,
    ) -> main_models.UpdateOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_oncall_schedule_with_options(oncall_schedule_id, request, headers, runtime)

    async def update_oncall_schedule_async(
        self,
        oncall_schedule_id: str,
        request: main_models.UpdateOncallScheduleRequest,
    ) -> main_models.UpdateOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_oncall_schedule_with_options_async(oncall_schedule_id, request, headers, runtime)

    def update_pipeline_with_options(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.execute_policy):
            body['executePolicy'] = request.execute_policy
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.sink):
            body['sink'] = request.sink
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_pipeline_with_options_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.execute_policy):
            body['executePolicy'] = request.execute_policy
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.sink):
            body['sink'] = request.sink
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePipeline',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_pipeline(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
    ) -> main_models.UpdatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_pipeline_with_options(workspace, pipeline_name, request, headers, runtime)

    async def update_pipeline_async(
        self,
        workspace: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
    ) -> main_models.UpdatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_pipeline_with_options_async(workspace, pipeline_name, request, headers, runtime)

    def update_prometheus_instance_with_options(
        self,
        prometheus_instance_id: str,
        request: main_models.UpdatePrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePrometheusInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.archive_duration):
            body['archiveDuration'] = request.archive_duration
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.auth_free_write_policy):
            body['authFreeWritePolicy'] = request.auth_free_write_policy
        if not DaraCore.is_null(request.dryrun):
            body['dryrun'] = request.dryrun
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_free_write):
            body['enableAuthFreeWrite'] = request.enable_auth_free_write
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.prometheus_instance_name):
            body['prometheusInstanceName'] = request.prometheus_instance_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.storage_duration):
            body['storageDuration'] = request.storage_duration
        if not DaraCore.is_null(request.store_config):
            body['storeConfig'] = request.store_config
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePrometheusInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_prometheus_instance_with_options_async(
        self,
        prometheus_instance_id: str,
        request: main_models.UpdatePrometheusInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePrometheusInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.archive_duration):
            body['archiveDuration'] = request.archive_duration
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.auth_free_write_policy):
            body['authFreeWritePolicy'] = request.auth_free_write_policy
        if not DaraCore.is_null(request.dryrun):
            body['dryrun'] = request.dryrun
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_free_write):
            body['enableAuthFreeWrite'] = request.enable_auth_free_write
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.prometheus_instance_name):
            body['prometheusInstanceName'] = request.prometheus_instance_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.storage_duration):
            body['storageDuration'] = request.storage_duration
        if not DaraCore.is_null(request.store_config):
            body['storeConfig'] = request.store_config
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePrometheusInstance',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-instances/{DaraURL.percent_encode(prometheus_instance_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePrometheusInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_prometheus_instance(
        self,
        prometheus_instance_id: str,
        request: main_models.UpdatePrometheusInstanceRequest,
    ) -> main_models.UpdatePrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_prometheus_instance_with_options(prometheus_instance_id, request, headers, runtime)

    async def update_prometheus_instance_async(
        self,
        prometheus_instance_id: str,
        request: main_models.UpdatePrometheusInstanceRequest,
    ) -> main_models.UpdatePrometheusInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_prometheus_instance_with_options_async(prometheus_instance_id, request, headers, runtime)

    def update_prometheus_user_setting_with_options(
        self,
        setting_key: str,
        request: main_models.UpdatePrometheusUserSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePrometheusUserSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.setting_value):
            query['settingValue'] = request.setting_value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePrometheusUserSetting',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-user-setting/{DaraURL.percent_encode(setting_key)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePrometheusUserSettingResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_prometheus_user_setting_with_options_async(
        self,
        setting_key: str,
        request: main_models.UpdatePrometheusUserSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePrometheusUserSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.setting_value):
            query['settingValue'] = request.setting_value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePrometheusUserSetting',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-user-setting/{DaraURL.percent_encode(setting_key)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePrometheusUserSettingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_prometheus_user_setting(
        self,
        setting_key: str,
        request: main_models.UpdatePrometheusUserSettingRequest,
    ) -> main_models.UpdatePrometheusUserSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_prometheus_user_setting_with_options(setting_key, request, headers, runtime)

    async def update_prometheus_user_setting_async(
        self,
        setting_key: str,
        request: main_models.UpdatePrometheusUserSettingRequest,
    ) -> main_models.UpdatePrometheusUserSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_prometheus_user_setting_with_options_async(setting_key, request, headers, runtime)

    def update_prometheus_view_with_options(
        self,
        prometheus_view_id: str,
        request: main_models.UpdatePrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePrometheusViewResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.prometheus_instances):
            body['prometheusInstances'] = request.prometheus_instances
        if not DaraCore.is_null(request.prometheus_view_name):
            body['prometheusViewName'] = request.prometheus_view_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views/{DaraURL.percent_encode(prometheus_view_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePrometheusViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_prometheus_view_with_options_async(
        self,
        prometheus_view_id: str,
        request: main_models.UpdatePrometheusViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePrometheusViewResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.auth_free_read_policy):
            body['authFreeReadPolicy'] = request.auth_free_read_policy
        if not DaraCore.is_null(request.enable_auth_free_read):
            body['enableAuthFreeRead'] = request.enable_auth_free_read
        if not DaraCore.is_null(request.enable_auth_token):
            body['enableAuthToken'] = request.enable_auth_token
        if not DaraCore.is_null(request.prometheus_instances):
            body['prometheusInstances'] = request.prometheus_instances
        if not DaraCore.is_null(request.prometheus_view_name):
            body['prometheusViewName'] = request.prometheus_view_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.workspace):
            body['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePrometheusView',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/prometheus-views/{DaraURL.percent_encode(prometheus_view_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePrometheusViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_prometheus_view(
        self,
        prometheus_view_id: str,
        request: main_models.UpdatePrometheusViewRequest,
    ) -> main_models.UpdatePrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_prometheus_view_with_options(prometheus_view_id, request, headers, runtime)

    async def update_prometheus_view_async(
        self,
        prometheus_view_id: str,
        request: main_models.UpdatePrometheusViewRequest,
    ) -> main_models.UpdatePrometheusViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_prometheus_view_with_options_async(prometheus_view_id, request, headers, runtime)

    def update_service_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.service_status):
            body['serviceStatus'] = request.service_status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_service_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.service_status):
            body['serviceStatus'] = request.service_status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateService',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_service(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRequest,
    ) -> main_models.UpdateServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_service_with_options(workspace, service_id, request, headers, runtime)

    async def update_service_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRequest,
    ) -> main_models.UpdateServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_service_with_options_async(workspace, service_id, request, headers, runtime)

    def update_service_record_with_options(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateServiceRecordResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.record_content):
            body['recordContent'] = request.record_content
        if not DaraCore.is_null(request.record_type):
            body['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateServiceRecordResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_service_record_with_options_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateServiceRecordResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.record_content):
            body['recordContent'] = request.record_content
        if not DaraCore.is_null(request.record_type):
            body['recordType'] = request.record_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateServiceRecord',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/service/{DaraURL.percent_encode(service_id)}/record',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateServiceRecordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_service_record(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRecordRequest,
    ) -> main_models.UpdateServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_service_record_with_options(workspace, service_id, request, headers, runtime)

    async def update_service_record_async(
        self,
        workspace: str,
        service_id: str,
        request: main_models.UpdateServiceRecordRequest,
    ) -> main_models.UpdateServiceRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_service_record_with_options_async(workspace, service_id, request, headers, runtime)

    def update_subscription_with_options(
        self,
        subscription_id: str,
        request: main_models.UpdateSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_subscription_with_options_async(
        self,
        subscription_id: str,
        request: main_models.UpdateSubscriptionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSubscriptionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSubscription',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/subscriptions/{DaraURL.percent_encode(subscription_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_subscription(
        self,
        subscription_id: str,
        request: main_models.UpdateSubscriptionRequest,
    ) -> main_models.UpdateSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_subscription_with_options(subscription_id, request, headers, runtime)

    async def update_subscription_async(
        self,
        subscription_id: str,
        request: main_models.UpdateSubscriptionRequest,
    ) -> main_models.UpdateSubscriptionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_subscription_with_options_async(subscription_id, request, headers, runtime)

    def update_transformer_with_options(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTransformerResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_transformer_with_options_async(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTransformerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTransformer',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTransformerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_transformer(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerRequest,
    ) -> main_models.UpdateTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_transformer_with_options(transformer_id, request, headers, runtime)

    async def update_transformer_async(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerRequest,
    ) -> main_models.UpdateTransformerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_transformer_with_options_async(transformer_id, request, headers, runtime)

    def update_transformer_sort_id_with_options(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerSortIdRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTransformerSortIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.sort_id):
            query['sortId'] = request.sort_id
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTransformerSortId',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}/updateSortId',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTransformerSortIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_transformer_sort_id_with_options_async(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerSortIdRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTransformerSortIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.sort_id):
            query['sortId'] = request.sort_id
        if not DaraCore.is_null(request.workspace):
            query['workspace'] = request.workspace
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTransformerSortId',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/transformers/{DaraURL.percent_encode(transformer_id)}/updateSortId',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTransformerSortIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_transformer_sort_id(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerSortIdRequest,
    ) -> main_models.UpdateTransformerSortIdResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_transformer_sort_id_with_options(transformer_id, request, headers, runtime)

    async def update_transformer_sort_id_async(
        self,
        transformer_id: str,
        request: main_models.UpdateTransformerSortIdRequest,
    ) -> main_models.UpdateTransformerSortIdResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_transformer_sort_id_with_options_async(transformer_id, request, headers, runtime)

    def update_umodel_with_options(
        self,
        workspace: str,
        request: main_models.UpdateUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateUmodelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateUmodelResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_umodel_with_options_async(
        self,
        workspace: str,
        request: main_models.UpdateUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateUmodelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateUmodel',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateUmodelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_umodel(
        self,
        workspace: str,
        request: main_models.UpdateUmodelRequest,
    ) -> main_models.UpdateUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_umodel_with_options(workspace, request, headers, runtime)

    async def update_umodel_async(
        self,
        workspace: str,
        request: main_models.UpdateUmodelRequest,
    ) -> main_models.UpdateUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_umodel_with_options_async(workspace, request, headers, runtime)

    def upsert_umodel_common_schema_ref_with_options(
        self,
        workspace: str,
        request: main_models.UpsertUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpsertUmodelCommonSchemaRefResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpsertUmodelCommonSchemaRef',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/common-schema-ref',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertUmodelCommonSchemaRefResponse(),
            self.call_api(params, req, runtime)
        )

    async def upsert_umodel_common_schema_ref_with_options_async(
        self,
        workspace: str,
        request: main_models.UpsertUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpsertUmodelCommonSchemaRefResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.group):
            query['group'] = request.group
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpsertUmodelCommonSchemaRef',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/common-schema-ref',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertUmodelCommonSchemaRefResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upsert_umodel_common_schema_ref(
        self,
        workspace: str,
        request: main_models.UpsertUmodelCommonSchemaRefRequest,
    ) -> main_models.UpsertUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.upsert_umodel_common_schema_ref_with_options(workspace, request, headers, runtime)

    async def upsert_umodel_common_schema_ref_async(
        self,
        workspace: str,
        request: main_models.UpsertUmodelCommonSchemaRefRequest,
    ) -> main_models.UpsertUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.upsert_umodel_common_schema_ref_with_options_async(workspace, request, headers, runtime)

    def upsert_umodel_data_with_options(
        self,
        workspace: str,
        request: main_models.UpsertUmodelDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpsertUmodelDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.method):
            query['method'] = request.method
        body = {}
        if not DaraCore.is_null(request.elements):
            body['elements'] = request.elements
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpsertUmodelData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/data',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertUmodelDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def upsert_umodel_data_with_options_async(
        self,
        workspace: str,
        request: main_models.UpsertUmodelDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpsertUmodelDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dry_run):
            query['dryRun'] = request.dry_run
        if not DaraCore.is_null(request.method):
            query['method'] = request.method
        body = {}
        if not DaraCore.is_null(request.elements):
            body['elements'] = request.elements
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpsertUmodelData',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/workspace/{DaraURL.percent_encode(workspace)}/umodel/data',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertUmodelDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upsert_umodel_data(
        self,
        workspace: str,
        request: main_models.UpsertUmodelDataRequest,
    ) -> main_models.UpsertUmodelDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.upsert_umodel_data_with_options(workspace, request, headers, runtime)

    async def upsert_umodel_data_async(
        self,
        workspace: str,
        request: main_models.UpsertUmodelDataRequest,
    ) -> main_models.UpsertUmodelDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.upsert_umodel_data_with_options_async(workspace, request, headers, runtime)

    def view_oncall_schedule_with_options(
        self,
        oncall_schedule_id: str,
        request: main_models.ViewOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ViewOncallScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.start_date):
            query['startDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ViewOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}/calendar',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ViewOncallScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def view_oncall_schedule_with_options_async(
        self,
        oncall_schedule_id: str,
        request: main_models.ViewOncallScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ViewOncallScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.start_date):
            query['startDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ViewOncallSchedule',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/oncallSchedule/{DaraURL.percent_encode(oncall_schedule_id)}/calendar',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ViewOncallScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def view_oncall_schedule(
        self,
        oncall_schedule_id: str,
        request: main_models.ViewOncallScheduleRequest,
    ) -> main_models.ViewOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.view_oncall_schedule_with_options(oncall_schedule_id, request, headers, runtime)

    async def view_oncall_schedule_async(
        self,
        oncall_schedule_id: str,
        request: main_models.ViewOncallScheduleRequest,
    ) -> main_models.ViewOncallScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.view_oncall_schedule_with_options_async(oncall_schedule_id, request, headers, runtime)

    def write_entity_portrait_with_options(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.WriteEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.WriteEntityPortraitResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        if not DaraCore.is_null(request.dimension):
            body['dimension'] = request.dimension
        if not DaraCore.is_null(request.doc_slug):
            body['docSlug'] = request.doc_slug
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.occurred_at):
            body['occurredAt'] = request.occurred_at
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        if not DaraCore.is_null(request.sync_ingest):
            body['syncIngest'] = request.sync_ingest
        if not DaraCore.is_null(request.title):
            body['title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'WriteEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.WriteEntityPortraitResponse(),
            self.call_api(params, req, runtime)
        )

    async def write_entity_portrait_with_options_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.WriteEntityPortraitRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.WriteEntityPortraitResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        if not DaraCore.is_null(request.dimension):
            body['dimension'] = request.dimension
        if not DaraCore.is_null(request.doc_slug):
            body['docSlug'] = request.doc_slug
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.occurred_at):
            body['occurredAt'] = request.occurred_at
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        if not DaraCore.is_null(request.sync_ingest):
            body['syncIngest'] = request.sync_ingest
        if not DaraCore.is_null(request.title):
            body['title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'WriteEntityPortrait',
            version = '2024-03-30',
            protocol = 'HTTPS',
            pathname = f'/v1/workspaces/{DaraURL.percent_encode(workspace)}/entities/{DaraURL.percent_encode(entity_type)}/{DaraURL.percent_encode(entity_id)}/portrait',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.WriteEntityPortraitResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def write_entity_portrait(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.WriteEntityPortraitRequest,
    ) -> main_models.WriteEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.write_entity_portrait_with_options(workspace, entity_type, entity_id, request, headers, runtime)

    async def write_entity_portrait_async(
        self,
        workspace: str,
        entity_type: str,
        entity_id: str,
        request: main_models.WriteEntityPortraitRequest,
    ) -> main_models.WriteEntityPortraitResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.write_entity_portrait_with_options_async(workspace, entity_type, entity_id, request, headers, runtime)
