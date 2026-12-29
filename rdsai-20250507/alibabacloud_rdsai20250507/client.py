# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_rdsai20250507 import models as main_models
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.runtime import RuntimeOptions

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'RdsAi'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'cn-wulanchabu': 'rdsai.aliyuncs.com',
            'cn-beijing': 'rdsai.aliyuncs.com',
            'cn-shanghai': 'rdsai.aliyuncs.com',
            'cn-hangzhou': 'rdsai.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('rdsai', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_context_database_sync_job_exclusion_with_options(
        self,
        request: main_models.AddContextDatabaseSyncJobExclusionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddContextDatabaseSyncJobExclusionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.document_id):
            query['DocumentId'] = request.document_id
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddContextDatabaseSyncJobExclusion',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddContextDatabaseSyncJobExclusionResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_context_database_sync_job_exclusion_with_options_async(
        self,
        request: main_models.AddContextDatabaseSyncJobExclusionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddContextDatabaseSyncJobExclusionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.document_id):
            query['DocumentId'] = request.document_id
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddContextDatabaseSyncJobExclusion',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddContextDatabaseSyncJobExclusionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_context_database_sync_job_exclusion(
        self,
        request: main_models.AddContextDatabaseSyncJobExclusionRequest,
    ) -> main_models.AddContextDatabaseSyncJobExclusionResponse:
        runtime = RuntimeOptions()
        return self.add_context_database_sync_job_exclusion_with_options(request, runtime)

    async def add_context_database_sync_job_exclusion_async(
        self,
        request: main_models.AddContextDatabaseSyncJobExclusionRequest,
    ) -> main_models.AddContextDatabaseSyncJobExclusionResponse:
        runtime = RuntimeOptions()
        return await self.add_context_database_sync_job_exclusion_with_options_async(request, runtime)

    def cancel_context_database_sync_discovery_with_options(
        self,
        request: main_models.CancelContextDatabaseSyncDiscoveryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelContextDatabaseSyncDiscoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelContextDatabaseSyncDiscovery',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelContextDatabaseSyncDiscoveryResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_context_database_sync_discovery_with_options_async(
        self,
        request: main_models.CancelContextDatabaseSyncDiscoveryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelContextDatabaseSyncDiscoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelContextDatabaseSyncDiscovery',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelContextDatabaseSyncDiscoveryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_context_database_sync_discovery(
        self,
        request: main_models.CancelContextDatabaseSyncDiscoveryRequest,
    ) -> main_models.CancelContextDatabaseSyncDiscoveryResponse:
        runtime = RuntimeOptions()
        return self.cancel_context_database_sync_discovery_with_options(request, runtime)

    async def cancel_context_database_sync_discovery_async(
        self,
        request: main_models.CancelContextDatabaseSyncDiscoveryRequest,
    ) -> main_models.CancelContextDatabaseSyncDiscoveryResponse:
        runtime = RuntimeOptions()
        return await self.cancel_context_database_sync_discovery_with_options_async(request, runtime)

    def cancel_context_database_sync_run_with_options(
        self,
        request: main_models.CancelContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelContextDatabaseSyncRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_context_database_sync_run_with_options_async(
        self,
        request: main_models.CancelContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelContextDatabaseSyncRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_context_database_sync_run(
        self,
        request: main_models.CancelContextDatabaseSyncRunRequest,
    ) -> main_models.CancelContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return self.cancel_context_database_sync_run_with_options(request, runtime)

    async def cancel_context_database_sync_run_async(
        self,
        request: main_models.CancelContextDatabaseSyncRunRequest,
    ) -> main_models.CancelContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return await self.cancel_context_database_sync_run_with_options_async(request, runtime)

    def chat_messages_with_sse(
        self,
        tmp_req: main_models.ChatMessagesRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.ChatMessagesResponse, None, None]:
        tmp_req.validate()
        request = main_models.ChatMessagesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.files):
            request.files_shrink = Utils.array_to_string_with_specified_style(tmp_req.files, 'Files', 'json')
        if not DaraCore.is_null(tmp_req.inputs):
            request.inputs_shrink = Utils.array_to_string_with_specified_style(tmp_req.inputs, 'Inputs', 'json')
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.event_mode):
            query['EventMode'] = request.event_mode
        if not DaraCore.is_null(request.files_shrink):
            query['Files'] = request.files_shrink
        if not DaraCore.is_null(request.inputs_shrink):
            query['Inputs'] = request.inputs_shrink
        if not DaraCore.is_null(request.parent_message_id):
            query['ParentMessageId'] = request.parent_message_id
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi(params, req, runtime)
        for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.ChatMessagesResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def chat_messages_with_sse_async(
        self,
        tmp_req: main_models.ChatMessagesRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.ChatMessagesResponse, None, None]:
        tmp_req.validate()
        request = main_models.ChatMessagesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.files):
            request.files_shrink = Utils.array_to_string_with_specified_style(tmp_req.files, 'Files', 'json')
        if not DaraCore.is_null(tmp_req.inputs):
            request.inputs_shrink = Utils.array_to_string_with_specified_style(tmp_req.inputs, 'Inputs', 'json')
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.event_mode):
            query['EventMode'] = request.event_mode
        if not DaraCore.is_null(request.files_shrink):
            query['Files'] = request.files_shrink
        if not DaraCore.is_null(request.inputs_shrink):
            query['Inputs'] = request.inputs_shrink
        if not DaraCore.is_null(request.parent_message_id):
            query['ParentMessageId'] = request.parent_message_id
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi_async(params, req, runtime)
        async for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.ChatMessagesResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def chat_messages_with_options(
        self,
        tmp_req: main_models.ChatMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChatMessagesResponse:
        tmp_req.validate()
        request = main_models.ChatMessagesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.files):
            request.files_shrink = Utils.array_to_string_with_specified_style(tmp_req.files, 'Files', 'json')
        if not DaraCore.is_null(tmp_req.inputs):
            request.inputs_shrink = Utils.array_to_string_with_specified_style(tmp_req.inputs, 'Inputs', 'json')
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.event_mode):
            query['EventMode'] = request.event_mode
        if not DaraCore.is_null(request.files_shrink):
            query['Files'] = request.files_shrink
        if not DaraCore.is_null(request.inputs_shrink):
            query['Inputs'] = request.inputs_shrink
        if not DaraCore.is_null(request.parent_message_id):
            query['ParentMessageId'] = request.parent_message_id
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChatMessagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def chat_messages_with_options_async(
        self,
        tmp_req: main_models.ChatMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChatMessagesResponse:
        tmp_req.validate()
        request = main_models.ChatMessagesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.files):
            request.files_shrink = Utils.array_to_string_with_specified_style(tmp_req.files, 'Files', 'json')
        if not DaraCore.is_null(tmp_req.inputs):
            request.inputs_shrink = Utils.array_to_string_with_specified_style(tmp_req.inputs, 'Inputs', 'json')
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.event_mode):
            query['EventMode'] = request.event_mode
        if not DaraCore.is_null(request.files_shrink):
            query['Files'] = request.files_shrink
        if not DaraCore.is_null(request.inputs_shrink):
            query['Inputs'] = request.inputs_shrink
        if not DaraCore.is_null(request.parent_message_id):
            query['ParentMessageId'] = request.parent_message_id
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChatMessagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def chat_messages(
        self,
        request: main_models.ChatMessagesRequest,
    ) -> main_models.ChatMessagesResponse:
        runtime = RuntimeOptions()
        return self.chat_messages_with_options(request, runtime)

    async def chat_messages_async(
        self,
        request: main_models.ChatMessagesRequest,
    ) -> main_models.ChatMessagesResponse:
        runtime = RuntimeOptions()
        return await self.chat_messages_with_options_async(request, runtime)

    def chat_messages_task_stop_with_options(
        self,
        request: main_models.ChatMessagesTaskStopRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChatMessagesTaskStopResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.flow_id):
            query['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.schedule_id):
            query['ScheduleId'] = request.schedule_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatMessagesTaskStop',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChatMessagesTaskStopResponse(),
            self.call_api(params, req, runtime)
        )

    async def chat_messages_task_stop_with_options_async(
        self,
        request: main_models.ChatMessagesTaskStopRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ChatMessagesTaskStopResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.flow_id):
            query['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.schedule_id):
            query['ScheduleId'] = request.schedule_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatMessagesTaskStop',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChatMessagesTaskStopResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def chat_messages_task_stop(
        self,
        request: main_models.ChatMessagesTaskStopRequest,
    ) -> main_models.ChatMessagesTaskStopResponse:
        runtime = RuntimeOptions()
        return self.chat_messages_task_stop_with_options(request, runtime)

    async def chat_messages_task_stop_async(
        self,
        request: main_models.ChatMessagesTaskStopRequest,
    ) -> main_models.ChatMessagesTaskStopResponse:
        runtime = RuntimeOptions()
        return await self.chat_messages_task_stop_with_options_async(request, runtime)

    def create_api_key_with_options(
        self,
        request: main_models.CreateApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.daily_token_quota):
            query['DailyTokenQuota'] = request.daily_token_quota
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.key_name):
            query['KeyName'] = request.key_name
        if not DaraCore.is_null(request.limit_rate):
            query['LimitRate'] = request.limit_rate
        if not DaraCore.is_null(request.limit_type):
            query['LimitType'] = request.limit_type
        if not DaraCore.is_null(request.quantity):
            query['Quantity'] = request.quantity
        if not DaraCore.is_null(request.role_arn):
            query['RoleArn'] = request.role_arn
        if not DaraCore.is_null(request.role_name):
            query['RoleName'] = request.role_name
        if not DaraCore.is_null(request.token_quota):
            query['TokenQuota'] = request.token_quota
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_api_key_with_options_async(
        self,
        request: main_models.CreateApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.daily_token_quota):
            query['DailyTokenQuota'] = request.daily_token_quota
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.key_name):
            query['KeyName'] = request.key_name
        if not DaraCore.is_null(request.limit_rate):
            query['LimitRate'] = request.limit_rate
        if not DaraCore.is_null(request.limit_type):
            query['LimitType'] = request.limit_type
        if not DaraCore.is_null(request.quantity):
            query['Quantity'] = request.quantity
        if not DaraCore.is_null(request.role_arn):
            query['RoleArn'] = request.role_arn
        if not DaraCore.is_null(request.role_name):
            query['RoleName'] = request.role_name
        if not DaraCore.is_null(request.token_quota):
            query['TokenQuota'] = request.token_quota
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_api_key(
        self,
        request: main_models.CreateApiKeyRequest,
    ) -> main_models.CreateApiKeyResponse:
        runtime = RuntimeOptions()
        return self.create_api_key_with_options(request, runtime)

    async def create_api_key_async(
        self,
        request: main_models.CreateApiKeyRequest,
    ) -> main_models.CreateApiKeyResponse:
        runtime = RuntimeOptions()
        return await self.create_api_key_with_options_async(request, runtime)

    def create_app_instance_with_options(
        self,
        tmp_req: main_models.CreateAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateAppInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.components):
            request.components_shrink = Utils.array_to_string_with_specified_style(tmp_req.components, 'Components', 'json')
        if not DaraCore.is_null(tmp_req.dbinstance_config):
            request.dbinstance_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.dbinstance_config, 'DBInstanceConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.app_type):
            query['AppType'] = request.app_type
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.components_shrink):
            query['Components'] = request.components_shrink
        if not DaraCore.is_null(request.dbinstance_config_shrink):
            query['DBInstanceConfig'] = request.dbinstance_config_shrink
        if not DaraCore.is_null(request.dbinstance_name):
            query['DBInstanceName'] = request.dbinstance_name
        if not DaraCore.is_null(request.dashboard_password):
            query['DashboardPassword'] = request.dashboard_password
        if not DaraCore.is_null(request.dashboard_username):
            query['DashboardUsername'] = request.dashboard_username
        if not DaraCore.is_null(request.database):
            query['Database'] = request.database
        if not DaraCore.is_null(request.database_password):
            query['DatabasePassword'] = request.database_password
        if not DaraCore.is_null(request.initialize_with_existing_data):
            query['InitializeWithExistingData'] = request.initialize_with_existing_data
        if not DaraCore.is_null(request.instance_class):
            query['InstanceClass'] = request.instance_class
        if not DaraCore.is_null(request.public_endpoint_enabled):
            query['PublicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.public_network_access_enabled):
            query['PublicNetworkAccessEnabled'] = request.public_network_access_enabled
        if not DaraCore.is_null(request.ragenabled):
            query['RAGEnabled'] = request.ragenabled
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAppInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_app_instance_with_options_async(
        self,
        tmp_req: main_models.CreateAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppInstanceResponse:
        tmp_req.validate()
        request = main_models.CreateAppInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.components):
            request.components_shrink = Utils.array_to_string_with_specified_style(tmp_req.components, 'Components', 'json')
        if not DaraCore.is_null(tmp_req.dbinstance_config):
            request.dbinstance_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.dbinstance_config, 'DBInstanceConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.app_type):
            query['AppType'] = request.app_type
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.components_shrink):
            query['Components'] = request.components_shrink
        if not DaraCore.is_null(request.dbinstance_config_shrink):
            query['DBInstanceConfig'] = request.dbinstance_config_shrink
        if not DaraCore.is_null(request.dbinstance_name):
            query['DBInstanceName'] = request.dbinstance_name
        if not DaraCore.is_null(request.dashboard_password):
            query['DashboardPassword'] = request.dashboard_password
        if not DaraCore.is_null(request.dashboard_username):
            query['DashboardUsername'] = request.dashboard_username
        if not DaraCore.is_null(request.database):
            query['Database'] = request.database
        if not DaraCore.is_null(request.database_password):
            query['DatabasePassword'] = request.database_password
        if not DaraCore.is_null(request.initialize_with_existing_data):
            query['InitializeWithExistingData'] = request.initialize_with_existing_data
        if not DaraCore.is_null(request.instance_class):
            query['InstanceClass'] = request.instance_class
        if not DaraCore.is_null(request.public_endpoint_enabled):
            query['PublicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.public_network_access_enabled):
            query['PublicNetworkAccessEnabled'] = request.public_network_access_enabled
        if not DaraCore.is_null(request.ragenabled):
            query['RAGEnabled'] = request.ragenabled
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAppInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_app_instance(
        self,
        request: main_models.CreateAppInstanceRequest,
    ) -> main_models.CreateAppInstanceResponse:
        runtime = RuntimeOptions()
        return self.create_app_instance_with_options(request, runtime)

    async def create_app_instance_async(
        self,
        request: main_models.CreateAppInstanceRequest,
    ) -> main_models.CreateAppInstanceResponse:
        runtime = RuntimeOptions()
        return await self.create_app_instance_with_options_async(request, runtime)

    def create_context_database_api_key_with_options(
        self,
        request: main_models.CreateContextDatabaseApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_database_api_key_with_options_async(
        self,
        request: main_models.CreateContextDatabaseApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_database_api_key(
        self,
        request: main_models.CreateContextDatabaseApiKeyRequest,
    ) -> main_models.CreateContextDatabaseApiKeyResponse:
        runtime = RuntimeOptions()
        return self.create_context_database_api_key_with_options(request, runtime)

    async def create_context_database_api_key_async(
        self,
        request: main_models.CreateContextDatabaseApiKeyRequest,
    ) -> main_models.CreateContextDatabaseApiKeyResponse:
        runtime = RuntimeOptions()
        return await self.create_context_database_api_key_with_options_async(request, runtime)

    def create_context_database_member_with_options(
        self,
        request: main_models.CreateContextDatabaseMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.generate_initial_key):
            query['GenerateInitialKey'] = request.generate_initial_key
        if not DaraCore.is_null(request.initial_key_name):
            query['InitialKeyName'] = request.initial_key_name
        if not DaraCore.is_null(request.member_name):
            query['MemberName'] = request.member_name
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseMemberResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_database_member_with_options_async(
        self,
        request: main_models.CreateContextDatabaseMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.generate_initial_key):
            query['GenerateInitialKey'] = request.generate_initial_key
        if not DaraCore.is_null(request.initial_key_name):
            query['InitialKeyName'] = request.initial_key_name
        if not DaraCore.is_null(request.member_name):
            query['MemberName'] = request.member_name
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseMemberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_database_member(
        self,
        request: main_models.CreateContextDatabaseMemberRequest,
    ) -> main_models.CreateContextDatabaseMemberResponse:
        runtime = RuntimeOptions()
        return self.create_context_database_member_with_options(request, runtime)

    async def create_context_database_member_async(
        self,
        request: main_models.CreateContextDatabaseMemberRequest,
    ) -> main_models.CreateContextDatabaseMemberResponse:
        runtime = RuntimeOptions()
        return await self.create_context_database_member_with_options_async(request, runtime)

    def create_context_database_sync_connection_with_options(
        self,
        tmp_req: main_models.CreateContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseSyncConnectionResponse:
        tmp_req.validate()
        request = main_models.CreateContextDatabaseSyncConnectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.egress_allowlist):
            request.egress_allowlist_shrink = Utils.array_to_string_with_specified_style(tmp_req.egress_allowlist, 'EgressAllowlist', 'json')
        query = {}
        if not DaraCore.is_null(request.auth_kind):
            query['AuthKind'] = request.auth_kind
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.display_name):
            query['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.egress_allowlist_shrink):
            query['EgressAllowlist'] = request.egress_allowlist_shrink
        if not DaraCore.is_null(request.plugin_id):
            query['PluginId'] = request.plugin_id
        if not DaraCore.is_null(request.source_domain):
            query['SourceDomain'] = request.source_domain
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseSyncConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_database_sync_connection_with_options_async(
        self,
        tmp_req: main_models.CreateContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseSyncConnectionResponse:
        tmp_req.validate()
        request = main_models.CreateContextDatabaseSyncConnectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.egress_allowlist):
            request.egress_allowlist_shrink = Utils.array_to_string_with_specified_style(tmp_req.egress_allowlist, 'EgressAllowlist', 'json')
        query = {}
        if not DaraCore.is_null(request.auth_kind):
            query['AuthKind'] = request.auth_kind
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.display_name):
            query['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.egress_allowlist_shrink):
            query['EgressAllowlist'] = request.egress_allowlist_shrink
        if not DaraCore.is_null(request.plugin_id):
            query['PluginId'] = request.plugin_id
        if not DaraCore.is_null(request.source_domain):
            query['SourceDomain'] = request.source_domain
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseSyncConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_database_sync_connection(
        self,
        request: main_models.CreateContextDatabaseSyncConnectionRequest,
    ) -> main_models.CreateContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return self.create_context_database_sync_connection_with_options(request, runtime)

    async def create_context_database_sync_connection_async(
        self,
        request: main_models.CreateContextDatabaseSyncConnectionRequest,
    ) -> main_models.CreateContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return await self.create_context_database_sync_connection_with_options_async(request, runtime)

    def create_context_database_sync_job_with_options(
        self,
        tmp_req: main_models.CreateContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseSyncJobResponse:
        tmp_req.validate()
        request = main_models.CreateContextDatabaseSyncJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.custom_metadata_mapping):
            request.custom_metadata_mapping_shrink = Utils.array_to_string_with_specified_style(tmp_req.custom_metadata_mapping, 'CustomMetadataMapping', 'json')
        if not DaraCore.is_null(tmp_req.filters):
            request.filters_shrink = Utils.array_to_string_with_specified_style(tmp_req.filters, 'Filters', 'json')
        if not DaraCore.is_null(tmp_req.job_config):
            request.job_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_config, 'JobConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.custom_metadata_mapping_shrink):
            query['CustomMetadataMapping'] = request.custom_metadata_mapping_shrink
        if not DaraCore.is_null(request.filters_shrink):
            query['Filters'] = request.filters_shrink
        if not DaraCore.is_null(request.job_config_shrink):
            query['JobConfig'] = request.job_config_shrink
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.target_knowledge_base_id):
            query['TargetKnowledgeBaseId'] = request.target_knowledge_base_id
        if not DaraCore.is_null(request.target_knowledge_base_name):
            query['TargetKnowledgeBaseName'] = request.target_knowledge_base_name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseSyncJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_database_sync_job_with_options_async(
        self,
        tmp_req: main_models.CreateContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseSyncJobResponse:
        tmp_req.validate()
        request = main_models.CreateContextDatabaseSyncJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.custom_metadata_mapping):
            request.custom_metadata_mapping_shrink = Utils.array_to_string_with_specified_style(tmp_req.custom_metadata_mapping, 'CustomMetadataMapping', 'json')
        if not DaraCore.is_null(tmp_req.filters):
            request.filters_shrink = Utils.array_to_string_with_specified_style(tmp_req.filters, 'Filters', 'json')
        if not DaraCore.is_null(tmp_req.job_config):
            request.job_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_config, 'JobConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.custom_metadata_mapping_shrink):
            query['CustomMetadataMapping'] = request.custom_metadata_mapping_shrink
        if not DaraCore.is_null(request.filters_shrink):
            query['Filters'] = request.filters_shrink
        if not DaraCore.is_null(request.job_config_shrink):
            query['JobConfig'] = request.job_config_shrink
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.target_knowledge_base_id):
            query['TargetKnowledgeBaseId'] = request.target_knowledge_base_id
        if not DaraCore.is_null(request.target_knowledge_base_name):
            query['TargetKnowledgeBaseName'] = request.target_knowledge_base_name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseSyncJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_database_sync_job(
        self,
        request: main_models.CreateContextDatabaseSyncJobRequest,
    ) -> main_models.CreateContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return self.create_context_database_sync_job_with_options(request, runtime)

    async def create_context_database_sync_job_async(
        self,
        request: main_models.CreateContextDatabaseSyncJobRequest,
    ) -> main_models.CreateContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return await self.create_context_database_sync_job_with_options_async(request, runtime)

    def create_context_database_sync_source_with_options(
        self,
        tmp_req: main_models.CreateContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseSyncSourceResponse:
        tmp_req.validate()
        request = main_models.CreateContextDatabaseSyncSourceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_config):
            request.source_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_config, 'SourceConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.source_config_shrink):
            query['SourceConfig'] = request.source_config_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseSyncSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_database_sync_source_with_options_async(
        self,
        tmp_req: main_models.CreateContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseSyncSourceResponse:
        tmp_req.validate()
        request = main_models.CreateContextDatabaseSyncSourceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_config):
            request.source_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_config, 'SourceConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.source_config_shrink):
            query['SourceConfig'] = request.source_config_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseSyncSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_database_sync_source(
        self,
        request: main_models.CreateContextDatabaseSyncSourceRequest,
    ) -> main_models.CreateContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return self.create_context_database_sync_source_with_options(request, runtime)

    async def create_context_database_sync_source_async(
        self,
        request: main_models.CreateContextDatabaseSyncSourceRequest,
    ) -> main_models.CreateContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return await self.create_context_database_sync_source_with_options_async(request, runtime)

    def create_context_database_workspace_with_options(
        self,
        request: main_models.CreateContextDatabaseWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cluster_id):
            query['ClusterId'] = request.cluster_id
        if not DaraCore.is_null(request.generate_initial_key):
            query['GenerateInitialKey'] = request.generate_initial_key
        if not DaraCore.is_null(request.member_name):
            query['MemberName'] = request.member_name
        if not DaraCore.is_null(request.permission_mode):
            query['PermissionMode'] = request.permission_mode
        if not DaraCore.is_null(request.workspace_name):
            query['WorkspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseWorkspace',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_context_database_workspace_with_options_async(
        self,
        request: main_models.CreateContextDatabaseWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextDatabaseWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cluster_id):
            query['ClusterId'] = request.cluster_id
        if not DaraCore.is_null(request.generate_initial_key):
            query['GenerateInitialKey'] = request.generate_initial_key
        if not DaraCore.is_null(request.member_name):
            query['MemberName'] = request.member_name
        if not DaraCore.is_null(request.permission_mode):
            query['PermissionMode'] = request.permission_mode
        if not DaraCore.is_null(request.workspace_name):
            query['WorkspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextDatabaseWorkspace',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateContextDatabaseWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_context_database_workspace(
        self,
        request: main_models.CreateContextDatabaseWorkspaceRequest,
    ) -> main_models.CreateContextDatabaseWorkspaceResponse:
        runtime = RuntimeOptions()
        return self.create_context_database_workspace_with_options(request, runtime)

    async def create_context_database_workspace_async(
        self,
        request: main_models.CreateContextDatabaseWorkspaceRequest,
    ) -> main_models.CreateContextDatabaseWorkspaceResponse:
        runtime = RuntimeOptions()
        return await self.create_context_database_workspace_with_options_async(request, runtime)

    def create_custom_agent_with_options(
        self,
        tmp_req: main_models.CreateCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCustomAgentResponse:
        tmp_req.validate()
        request = main_models.CreateCustomAgentShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.skill_ids):
            request.skill_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.skill_ids, 'SkillIds', 'json')
        if not DaraCore.is_null(tmp_req.tools):
            request.tools_shrink = Utils.array_to_string_with_specified_style(tmp_req.tools, 'Tools', 'json')
        query = {}
        if not DaraCore.is_null(request.enable_tools):
            query['EnableTools'] = request.enable_tools
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.skill_ids_shrink):
            query['SkillIds'] = request.skill_ids_shrink
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools_shrink):
            query['Tools'] = request.tools_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCustomAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_custom_agent_with_options_async(
        self,
        tmp_req: main_models.CreateCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCustomAgentResponse:
        tmp_req.validate()
        request = main_models.CreateCustomAgentShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.skill_ids):
            request.skill_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.skill_ids, 'SkillIds', 'json')
        if not DaraCore.is_null(tmp_req.tools):
            request.tools_shrink = Utils.array_to_string_with_specified_style(tmp_req.tools, 'Tools', 'json')
        query = {}
        if not DaraCore.is_null(request.enable_tools):
            query['EnableTools'] = request.enable_tools
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.skill_ids_shrink):
            query['SkillIds'] = request.skill_ids_shrink
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools_shrink):
            query['Tools'] = request.tools_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCustomAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_custom_agent(
        self,
        request: main_models.CreateCustomAgentRequest,
    ) -> main_models.CreateCustomAgentResponse:
        runtime = RuntimeOptions()
        return self.create_custom_agent_with_options(request, runtime)

    async def create_custom_agent_async(
        self,
        request: main_models.CreateCustomAgentRequest,
    ) -> main_models.CreateCustomAgentResponse:
        runtime = RuntimeOptions()
        return await self.create_custom_agent_with_options_async(request, runtime)

    def create_inspection_task_with_options(
        self,
        request: main_models.CreateInspectionTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInspectionTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.inspection_items):
            query['InspectionItems'] = request.inspection_items
        if not DaraCore.is_null(request.instance_ids):
            query['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.report_language):
            query['ReportLanguage'] = request.report_language
        if not DaraCore.is_null(request.report_region_id):
            query['ReportRegionId'] = request.report_region_id
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateInspectionTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInspectionTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_inspection_task_with_options_async(
        self,
        request: main_models.CreateInspectionTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInspectionTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.inspection_items):
            query['InspectionItems'] = request.inspection_items
        if not DaraCore.is_null(request.instance_ids):
            query['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.report_language):
            query['ReportLanguage'] = request.report_language
        if not DaraCore.is_null(request.report_region_id):
            query['ReportRegionId'] = request.report_region_id
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateInspectionTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInspectionTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_inspection_task(
        self,
        request: main_models.CreateInspectionTaskRequest,
    ) -> main_models.CreateInspectionTaskResponse:
        runtime = RuntimeOptions()
        return self.create_inspection_task_with_options(request, runtime)

    async def create_inspection_task_async(
        self,
        request: main_models.CreateInspectionTaskRequest,
    ) -> main_models.CreateInspectionTaskResponse:
        runtime = RuntimeOptions()
        return await self.create_inspection_task_with_options_async(request, runtime)

    def create_mousage_detail_export_with_options(
        self,
        request: main_models.CreateMOUsageDetailExportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateMOUsageDetailExportResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.usage_type):
            query['UsageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateMOUsageDetailExport',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMOUsageDetailExportResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_mousage_detail_export_with_options_async(
        self,
        request: main_models.CreateMOUsageDetailExportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateMOUsageDetailExportResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.usage_type):
            query['UsageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateMOUsageDetailExport',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMOUsageDetailExportResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_mousage_detail_export(
        self,
        request: main_models.CreateMOUsageDetailExportRequest,
    ) -> main_models.CreateMOUsageDetailExportResponse:
        runtime = RuntimeOptions()
        return self.create_mousage_detail_export_with_options(request, runtime)

    async def create_mousage_detail_export_async(
        self,
        request: main_models.CreateMOUsageDetailExportRequest,
    ) -> main_models.CreateMOUsageDetailExportResponse:
        runtime = RuntimeOptions()
        return await self.create_mousage_detail_export_with_options_async(request, runtime)

    def create_sandbox_template_with_options(
        self,
        tmp_req: main_models.CreateSandboxTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSandboxTemplateResponse:
        tmp_req.validate()
        request = main_models.CreateSandboxTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = {}
        if not DaraCore.is_null(request.default_cpu):
            query['DefaultCpu'] = request.default_cpu
        if not DaraCore.is_null(request.default_disk):
            query['DefaultDisk'] = request.default_disk
        if not DaraCore.is_null(request.default_memory):
            query['DefaultMemory'] = request.default_memory
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.image):
            query['Image'] = request.image
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.replicas):
            query['Replicas'] = request.replicas
        if not DaraCore.is_null(request.tags_shrink):
            query['Tags'] = request.tags_shrink
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSandboxTemplate',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSandboxTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_sandbox_template_with_options_async(
        self,
        tmp_req: main_models.CreateSandboxTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSandboxTemplateResponse:
        tmp_req.validate()
        request = main_models.CreateSandboxTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = {}
        if not DaraCore.is_null(request.default_cpu):
            query['DefaultCpu'] = request.default_cpu
        if not DaraCore.is_null(request.default_disk):
            query['DefaultDisk'] = request.default_disk
        if not DaraCore.is_null(request.default_memory):
            query['DefaultMemory'] = request.default_memory
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.image):
            query['Image'] = request.image
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.replicas):
            query['Replicas'] = request.replicas
        if not DaraCore.is_null(request.tags_shrink):
            query['Tags'] = request.tags_shrink
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSandboxTemplate',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSandboxTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_sandbox_template(
        self,
        request: main_models.CreateSandboxTemplateRequest,
    ) -> main_models.CreateSandboxTemplateResponse:
        runtime = RuntimeOptions()
        return self.create_sandbox_template_with_options(request, runtime)

    async def create_sandbox_template_async(
        self,
        request: main_models.CreateSandboxTemplateRequest,
    ) -> main_models.CreateSandboxTemplateResponse:
        runtime = RuntimeOptions()
        return await self.create_sandbox_template_with_options_async(request, runtime)

    def create_scheduled_task_with_options(
        self,
        request: main_models.CreateScheduledTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateScheduledTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.inspection_items):
            query['InspectionItems'] = request.inspection_items
        if not DaraCore.is_null(request.instance_ids):
            query['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.report_language):
            query['ReportLanguage'] = request.report_language
        if not DaraCore.is_null(request.report_region_id):
            query['ReportRegionId'] = request.report_region_id
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.time_range):
            query['TimeRange'] = request.time_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateScheduledTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateScheduledTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_scheduled_task_with_options_async(
        self,
        request: main_models.CreateScheduledTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateScheduledTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.inspection_items):
            query['InspectionItems'] = request.inspection_items
        if not DaraCore.is_null(request.instance_ids):
            query['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.report_language):
            query['ReportLanguage'] = request.report_language
        if not DaraCore.is_null(request.report_region_id):
            query['ReportRegionId'] = request.report_region_id
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.time_range):
            query['TimeRange'] = request.time_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateScheduledTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateScheduledTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_scheduled_task(
        self,
        request: main_models.CreateScheduledTaskRequest,
    ) -> main_models.CreateScheduledTaskResponse:
        runtime = RuntimeOptions()
        return self.create_scheduled_task_with_options(request, runtime)

    async def create_scheduled_task_async(
        self,
        request: main_models.CreateScheduledTaskRequest,
    ) -> main_models.CreateScheduledTaskResponse:
        runtime = RuntimeOptions()
        return await self.create_scheduled_task_with_options_async(request, runtime)

    def create_skill_with_options(
        self,
        tmp_req: main_models.CreateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSkillResponse:
        tmp_req.validate()
        request = main_models.CreateSkillShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.content):
            request.content_shrink = Utils.array_to_string_with_specified_style(tmp_req.content, 'Content', 'json')
        if not DaraCore.is_null(tmp_req.dbtypes):
            request.dbtypes_shrink = Utils.array_to_string_with_specified_style(tmp_req.dbtypes, 'Dbtypes', 'json')
        query = {}
        if not DaraCore.is_null(request.content_shrink):
            query['Content'] = request.content_shrink
        if not DaraCore.is_null(request.dbtypes_shrink):
            query['Dbtypes'] = request.dbtypes_shrink
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.update_note):
            query['UpdateNote'] = request.update_note
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.upload_token):
            query['UploadToken'] = request.upload_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_skill_with_options_async(
        self,
        tmp_req: main_models.CreateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSkillResponse:
        tmp_req.validate()
        request = main_models.CreateSkillShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.content):
            request.content_shrink = Utils.array_to_string_with_specified_style(tmp_req.content, 'Content', 'json')
        if not DaraCore.is_null(tmp_req.dbtypes):
            request.dbtypes_shrink = Utils.array_to_string_with_specified_style(tmp_req.dbtypes, 'Dbtypes', 'json')
        query = {}
        if not DaraCore.is_null(request.content_shrink):
            query['Content'] = request.content_shrink
        if not DaraCore.is_null(request.dbtypes_shrink):
            query['Dbtypes'] = request.dbtypes_shrink
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.update_note):
            query['UpdateNote'] = request.update_note
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.upload_token):
            query['UploadToken'] = request.upload_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_skill(
        self,
        request: main_models.CreateSkillRequest,
    ) -> main_models.CreateSkillResponse:
        runtime = RuntimeOptions()
        return self.create_skill_with_options(request, runtime)

    async def create_skill_async(
        self,
        request: main_models.CreateSkillRequest,
    ) -> main_models.CreateSkillResponse:
        runtime = RuntimeOptions()
        return await self.create_skill_with_options_async(request, runtime)

    def delete_api_key_with_options(
        self,
        request: main_models.DeleteApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_api_key_with_options_async(
        self,
        request: main_models.DeleteApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_api_key(
        self,
        request: main_models.DeleteApiKeyRequest,
    ) -> main_models.DeleteApiKeyResponse:
        runtime = RuntimeOptions()
        return self.delete_api_key_with_options(request, runtime)

    async def delete_api_key_async(
        self,
        request: main_models.DeleteApiKeyRequest,
    ) -> main_models.DeleteApiKeyResponse:
        runtime = RuntimeOptions()
        return await self.delete_api_key_with_options_async(request, runtime)

    def delete_app_instance_with_options(
        self,
        request: main_models.DeleteAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archive_to_oss):
            query['ArchiveToOss'] = request.archive_to_oss
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.delete_dbinstance):
            query['DeleteDBInstance'] = request.delete_dbinstance
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_app_instance_with_options_async(
        self,
        request: main_models.DeleteAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archive_to_oss):
            query['ArchiveToOss'] = request.archive_to_oss
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.delete_dbinstance):
            query['DeleteDBInstance'] = request.delete_dbinstance
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_app_instance(
        self,
        request: main_models.DeleteAppInstanceRequest,
    ) -> main_models.DeleteAppInstanceResponse:
        runtime = RuntimeOptions()
        return self.delete_app_instance_with_options(request, runtime)

    async def delete_app_instance_async(
        self,
        request: main_models.DeleteAppInstanceRequest,
    ) -> main_models.DeleteAppInstanceResponse:
        runtime = RuntimeOptions()
        return await self.delete_app_instance_with_options_async(request, runtime)

    def delete_context_database_member_with_options(
        self,
        request: main_models.DeleteContextDatabaseMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseMemberResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_database_member_with_options_async(
        self,
        request: main_models.DeleteContextDatabaseMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseMemberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context_database_member(
        self,
        request: main_models.DeleteContextDatabaseMemberRequest,
    ) -> main_models.DeleteContextDatabaseMemberResponse:
        runtime = RuntimeOptions()
        return self.delete_context_database_member_with_options(request, runtime)

    async def delete_context_database_member_async(
        self,
        request: main_models.DeleteContextDatabaseMemberRequest,
    ) -> main_models.DeleteContextDatabaseMemberResponse:
        runtime = RuntimeOptions()
        return await self.delete_context_database_member_with_options_async(request, runtime)

    def delete_context_database_sync_connection_with_options(
        self,
        request: main_models.DeleteContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseSyncConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseSyncConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_database_sync_connection_with_options_async(
        self,
        request: main_models.DeleteContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseSyncConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseSyncConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context_database_sync_connection(
        self,
        request: main_models.DeleteContextDatabaseSyncConnectionRequest,
    ) -> main_models.DeleteContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return self.delete_context_database_sync_connection_with_options(request, runtime)

    async def delete_context_database_sync_connection_async(
        self,
        request: main_models.DeleteContextDatabaseSyncConnectionRequest,
    ) -> main_models.DeleteContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return await self.delete_context_database_sync_connection_with_options_async(request, runtime)

    def delete_context_database_sync_job_with_options(
        self,
        request: main_models.DeleteContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseSyncJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseSyncJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_database_sync_job_with_options_async(
        self,
        request: main_models.DeleteContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseSyncJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseSyncJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context_database_sync_job(
        self,
        request: main_models.DeleteContextDatabaseSyncJobRequest,
    ) -> main_models.DeleteContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return self.delete_context_database_sync_job_with_options(request, runtime)

    async def delete_context_database_sync_job_async(
        self,
        request: main_models.DeleteContextDatabaseSyncJobRequest,
    ) -> main_models.DeleteContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return await self.delete_context_database_sync_job_with_options_async(request, runtime)

    def delete_context_database_sync_source_with_options(
        self,
        request: main_models.DeleteContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseSyncSourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseSyncSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_database_sync_source_with_options_async(
        self,
        request: main_models.DeleteContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseSyncSourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseSyncSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context_database_sync_source(
        self,
        request: main_models.DeleteContextDatabaseSyncSourceRequest,
    ) -> main_models.DeleteContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return self.delete_context_database_sync_source_with_options(request, runtime)

    async def delete_context_database_sync_source_async(
        self,
        request: main_models.DeleteContextDatabaseSyncSourceRequest,
    ) -> main_models.DeleteContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return await self.delete_context_database_sync_source_with_options_async(request, runtime)

    def delete_context_database_workspace_with_options(
        self,
        request: main_models.DeleteContextDatabaseWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseWorkspace',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_context_database_workspace_with_options_async(
        self,
        request: main_models.DeleteContextDatabaseWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextDatabaseWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextDatabaseWorkspace',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteContextDatabaseWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_context_database_workspace(
        self,
        request: main_models.DeleteContextDatabaseWorkspaceRequest,
    ) -> main_models.DeleteContextDatabaseWorkspaceResponse:
        runtime = RuntimeOptions()
        return self.delete_context_database_workspace_with_options(request, runtime)

    async def delete_context_database_workspace_async(
        self,
        request: main_models.DeleteContextDatabaseWorkspaceRequest,
    ) -> main_models.DeleteContextDatabaseWorkspaceResponse:
        runtime = RuntimeOptions()
        return await self.delete_context_database_workspace_with_options_async(request, runtime)

    def delete_custom_agent_with_options(
        self,
        request: main_models.DeleteCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCustomAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.custom_agent_id):
            query['CustomAgentId'] = request.custom_agent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCustomAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_custom_agent_with_options_async(
        self,
        request: main_models.DeleteCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCustomAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.custom_agent_id):
            query['CustomAgentId'] = request.custom_agent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCustomAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_custom_agent(
        self,
        request: main_models.DeleteCustomAgentRequest,
    ) -> main_models.DeleteCustomAgentResponse:
        runtime = RuntimeOptions()
        return self.delete_custom_agent_with_options(request, runtime)

    async def delete_custom_agent_async(
        self,
        request: main_models.DeleteCustomAgentRequest,
    ) -> main_models.DeleteCustomAgentResponse:
        runtime = RuntimeOptions()
        return await self.delete_custom_agent_with_options_async(request, runtime)

    def delete_sandbox_template_with_options(
        self,
        request: main_models.DeleteSandboxTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSandboxTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSandboxTemplate',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSandboxTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_sandbox_template_with_options_async(
        self,
        request: main_models.DeleteSandboxTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSandboxTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSandboxTemplate',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSandboxTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_sandbox_template(
        self,
        request: main_models.DeleteSandboxTemplateRequest,
    ) -> main_models.DeleteSandboxTemplateResponse:
        runtime = RuntimeOptions()
        return self.delete_sandbox_template_with_options(request, runtime)

    async def delete_sandbox_template_async(
        self,
        request: main_models.DeleteSandboxTemplateRequest,
    ) -> main_models.DeleteSandboxTemplateResponse:
        runtime = RuntimeOptions()
        return await self.delete_sandbox_template_with_options_async(request, runtime)

    def delete_scheduled_task_with_options(
        self,
        request: main_models.DeleteScheduledTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteScheduledTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteScheduledTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteScheduledTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_scheduled_task_with_options_async(
        self,
        request: main_models.DeleteScheduledTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteScheduledTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteScheduledTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteScheduledTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_scheduled_task(
        self,
        request: main_models.DeleteScheduledTaskRequest,
    ) -> main_models.DeleteScheduledTaskResponse:
        runtime = RuntimeOptions()
        return self.delete_scheduled_task_with_options(request, runtime)

    async def delete_scheduled_task_async(
        self,
        request: main_models.DeleteScheduledTaskRequest,
    ) -> main_models.DeleteScheduledTaskResponse:
        runtime = RuntimeOptions()
        return await self.delete_scheduled_task_with_options_async(request, runtime)

    def delete_skill_with_options(
        self,
        request: main_models.DeleteSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.skill_id):
            query['SkillId'] = request.skill_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_skill_with_options_async(
        self,
        request: main_models.DeleteSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.skill_id):
            query['SkillId'] = request.skill_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_skill(
        self,
        request: main_models.DeleteSkillRequest,
    ) -> main_models.DeleteSkillResponse:
        runtime = RuntimeOptions()
        return self.delete_skill_with_options(request, runtime)

    async def delete_skill_async(
        self,
        request: main_models.DeleteSkillRequest,
    ) -> main_models.DeleteSkillResponse:
        runtime = RuntimeOptions()
        return await self.delete_skill_with_options_async(request, runtime)

    def describe_app_instance_attribute_with_options(
        self,
        request: main_models.DescribeAppInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAppInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAppInstanceAttribute',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAppInstanceAttributeResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_app_instance_attribute_with_options_async(
        self,
        request: main_models.DescribeAppInstanceAttributeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAppInstanceAttributeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAppInstanceAttribute',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAppInstanceAttributeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_app_instance_attribute(
        self,
        request: main_models.DescribeAppInstanceAttributeRequest,
    ) -> main_models.DescribeAppInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return self.describe_app_instance_attribute_with_options(request, runtime)

    async def describe_app_instance_attribute_async(
        self,
        request: main_models.DescribeAppInstanceAttributeRequest,
    ) -> main_models.DescribeAppInstanceAttributeResponse:
        runtime = RuntimeOptions()
        return await self.describe_app_instance_attribute_with_options_async(request, runtime)

    def describe_app_instances_with_options(
        self,
        request: main_models.DescribeAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAppInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_type):
            query['AppType'] = request.app_type
        if not DaraCore.is_null(request.dbinstance_name):
            query['DBInstanceName'] = request.dbinstance_name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAppInstances',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAppInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_app_instances_with_options_async(
        self,
        request: main_models.DescribeAppInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAppInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_type):
            query['AppType'] = request.app_type
        if not DaraCore.is_null(request.dbinstance_name):
            query['DBInstanceName'] = request.dbinstance_name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAppInstances',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAppInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_app_instances(
        self,
        request: main_models.DescribeAppInstancesRequest,
    ) -> main_models.DescribeAppInstancesResponse:
        runtime = RuntimeOptions()
        return self.describe_app_instances_with_options(request, runtime)

    async def describe_app_instances_async(
        self,
        request: main_models.DescribeAppInstancesRequest,
    ) -> main_models.DescribeAppInstancesResponse:
        runtime = RuntimeOptions()
        return await self.describe_app_instances_with_options_async(request, runtime)

    def describe_common_sandbox_templates_with_options(
        self,
        request: main_models.DescribeCommonSandboxTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCommonSandboxTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCommonSandboxTemplates',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCommonSandboxTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_common_sandbox_templates_with_options_async(
        self,
        request: main_models.DescribeCommonSandboxTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCommonSandboxTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCommonSandboxTemplates',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCommonSandboxTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_common_sandbox_templates(
        self,
        request: main_models.DescribeCommonSandboxTemplatesRequest,
    ) -> main_models.DescribeCommonSandboxTemplatesResponse:
        runtime = RuntimeOptions()
        return self.describe_common_sandbox_templates_with_options(request, runtime)

    async def describe_common_sandbox_templates_async(
        self,
        request: main_models.DescribeCommonSandboxTemplatesRequest,
    ) -> main_models.DescribeCommonSandboxTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.describe_common_sandbox_templates_with_options_async(request, runtime)

    def describe_events_list_with_options(
        self,
        request: main_models.DescribeEventsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeEventsListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id_list):
            query['InstanceIdList'] = request.instance_id_list
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeEventsList',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeEventsListResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_events_list_with_options_async(
        self,
        request: main_models.DescribeEventsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeEventsListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id_list):
            query['InstanceIdList'] = request.instance_id_list
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeEventsList',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeEventsListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_events_list(
        self,
        request: main_models.DescribeEventsListRequest,
    ) -> main_models.DescribeEventsListResponse:
        runtime = RuntimeOptions()
        return self.describe_events_list_with_options(request, runtime)

    async def describe_events_list_async(
        self,
        request: main_models.DescribeEventsListRequest,
    ) -> main_models.DescribeEventsListResponse:
        runtime = RuntimeOptions()
        return await self.describe_events_list_with_options_async(request, runtime)

    def describe_instance_auth_info_with_options(
        self,
        request: main_models.DescribeInstanceAuthInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceAuthInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceAuthInfo',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceAuthInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_auth_info_with_options_async(
        self,
        request: main_models.DescribeInstanceAuthInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceAuthInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceAuthInfo',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceAuthInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_auth_info(
        self,
        request: main_models.DescribeInstanceAuthInfoRequest,
    ) -> main_models.DescribeInstanceAuthInfoResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_auth_info_with_options(request, runtime)

    async def describe_instance_auth_info_async(
        self,
        request: main_models.DescribeInstanceAuthInfoRequest,
    ) -> main_models.DescribeInstanceAuthInfoResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_auth_info_with_options_async(request, runtime)

    def describe_instance_endpoints_with_options(
        self,
        request: main_models.DescribeInstanceEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceEndpoints',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceEndpointsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_endpoints_with_options_async(
        self,
        request: main_models.DescribeInstanceEndpointsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceEndpointsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceEndpoints',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceEndpointsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_endpoints(
        self,
        request: main_models.DescribeInstanceEndpointsRequest,
    ) -> main_models.DescribeInstanceEndpointsResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_endpoints_with_options(request, runtime)

    async def describe_instance_endpoints_async(
        self,
        request: main_models.DescribeInstanceEndpointsRequest,
    ) -> main_models.DescribeInstanceEndpointsResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_endpoints_with_options_async(request, runtime)

    def describe_instance_ip_whitelist_with_options(
        self,
        request: main_models.DescribeInstanceIpWhitelistRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceIpWhitelistResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceIpWhitelist',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceIpWhitelistResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_ip_whitelist_with_options_async(
        self,
        request: main_models.DescribeInstanceIpWhitelistRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceIpWhitelistResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceIpWhitelist',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceIpWhitelistResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_ip_whitelist(
        self,
        request: main_models.DescribeInstanceIpWhitelistRequest,
    ) -> main_models.DescribeInstanceIpWhitelistResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_ip_whitelist_with_options(request, runtime)

    async def describe_instance_ip_whitelist_async(
        self,
        request: main_models.DescribeInstanceIpWhitelistRequest,
    ) -> main_models.DescribeInstanceIpWhitelistResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_ip_whitelist_with_options_async(request, runtime)

    def describe_instance_ragconfig_with_options(
        self,
        request: main_models.DescribeInstanceRAGConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceRAGConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceRAGConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceRAGConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_ragconfig_with_options_async(
        self,
        request: main_models.DescribeInstanceRAGConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceRAGConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceRAGConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceRAGConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_ragconfig(
        self,
        request: main_models.DescribeInstanceRAGConfigRequest,
    ) -> main_models.DescribeInstanceRAGConfigResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_ragconfig_with_options(request, runtime)

    async def describe_instance_ragconfig_async(
        self,
        request: main_models.DescribeInstanceRAGConfigRequest,
    ) -> main_models.DescribeInstanceRAGConfigResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_ragconfig_with_options_async(request, runtime)

    def describe_instance_sslwith_options(
        self,
        request: main_models.DescribeInstanceSSLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceSSLResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceSSL',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceSSLResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_sslwith_options_async(
        self,
        request: main_models.DescribeInstanceSSLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceSSLResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceSSL',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceSSLResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_ssl(
        self,
        request: main_models.DescribeInstanceSSLRequest,
    ) -> main_models.DescribeInstanceSSLResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_sslwith_options(request, runtime)

    async def describe_instance_ssl_async(
        self,
        request: main_models.DescribeInstanceSSLRequest,
    ) -> main_models.DescribeInstanceSSLResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_sslwith_options_async(request, runtime)

    def describe_instance_storage_config_with_options(
        self,
        request: main_models.DescribeInstanceStorageConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceStorageConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceStorageConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceStorageConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_instance_storage_config_with_options_async(
        self,
        request: main_models.DescribeInstanceStorageConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeInstanceStorageConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeInstanceStorageConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeInstanceStorageConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_instance_storage_config(
        self,
        request: main_models.DescribeInstanceStorageConfigRequest,
    ) -> main_models.DescribeInstanceStorageConfigResponse:
        runtime = RuntimeOptions()
        return self.describe_instance_storage_config_with_options(request, runtime)

    async def describe_instance_storage_config_async(
        self,
        request: main_models.DescribeInstanceStorageConfigRequest,
    ) -> main_models.DescribeInstanceStorageConfigResponse:
        runtime = RuntimeOptions()
        return await self.describe_instance_storage_config_with_options_async(request, runtime)

    def describe_motoken_usage_detail_with_options(
        self,
        request: main_models.DescribeMOTokenUsageDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMOTokenUsageDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.consumer_name):
            query['ConsumerName'] = request.consumer_name
        if not DaraCore.is_null(request.cursor):
            query['Cursor'] = request.cursor
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.usage_type):
            query['UsageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMOTokenUsageDetail',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMOTokenUsageDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_motoken_usage_detail_with_options_async(
        self,
        request: main_models.DescribeMOTokenUsageDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMOTokenUsageDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.consumer_name):
            query['ConsumerName'] = request.consumer_name
        if not DaraCore.is_null(request.cursor):
            query['Cursor'] = request.cursor
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.usage_type):
            query['UsageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMOTokenUsageDetail',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMOTokenUsageDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_motoken_usage_detail(
        self,
        request: main_models.DescribeMOTokenUsageDetailRequest,
    ) -> main_models.DescribeMOTokenUsageDetailResponse:
        runtime = RuntimeOptions()
        return self.describe_motoken_usage_detail_with_options(request, runtime)

    async def describe_motoken_usage_detail_async(
        self,
        request: main_models.DescribeMOTokenUsageDetailRequest,
    ) -> main_models.DescribeMOTokenUsageDetailResponse:
        runtime = RuntimeOptions()
        return await self.describe_motoken_usage_detail_with_options_async(request, runtime)

    def describe_motoken_usage_summary_with_options(
        self,
        request: main_models.DescribeMOTokenUsageSummaryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMOTokenUsageSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.usage_type):
            query['UsageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMOTokenUsageSummary',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMOTokenUsageSummaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_motoken_usage_summary_with_options_async(
        self,
        request: main_models.DescribeMOTokenUsageSummaryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMOTokenUsageSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.usage_type):
            query['UsageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMOTokenUsageSummary',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMOTokenUsageSummaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_motoken_usage_summary(
        self,
        request: main_models.DescribeMOTokenUsageSummaryRequest,
    ) -> main_models.DescribeMOTokenUsageSummaryResponse:
        runtime = RuntimeOptions()
        return self.describe_motoken_usage_summary_with_options(request, runtime)

    async def describe_motoken_usage_summary_async(
        self,
        request: main_models.DescribeMOTokenUsageSummaryRequest,
    ) -> main_models.DescribeMOTokenUsageSummaryResponse:
        runtime = RuntimeOptions()
        return await self.describe_motoken_usage_summary_with_options_async(request, runtime)

    def describe_mousage_detail_export_with_options(
        self,
        request: main_models.DescribeMOUsageDetailExportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMOUsageDetailExportResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMOUsageDetailExport',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMOUsageDetailExportResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_mousage_detail_export_with_options_async(
        self,
        request: main_models.DescribeMOUsageDetailExportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMOUsageDetailExportResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMOUsageDetailExport',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMOUsageDetailExportResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_mousage_detail_export(
        self,
        request: main_models.DescribeMOUsageDetailExportRequest,
    ) -> main_models.DescribeMOUsageDetailExportResponse:
        runtime = RuntimeOptions()
        return self.describe_mousage_detail_export_with_options(request, runtime)

    async def describe_mousage_detail_export_async(
        self,
        request: main_models.DescribeMOUsageDetailExportRequest,
    ) -> main_models.DescribeMOUsageDetailExportResponse:
        runtime = RuntimeOptions()
        return await self.describe_mousage_detail_export_with_options_async(request, runtime)

    def describe_model_operator_with_options(
        self,
        request: main_models.DescribeModelOperatorRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeModelOperatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeModelOperator',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeModelOperatorResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_model_operator_with_options_async(
        self,
        request: main_models.DescribeModelOperatorRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeModelOperatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeModelOperator',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeModelOperatorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_model_operator(
        self,
        request: main_models.DescribeModelOperatorRequest,
    ) -> main_models.DescribeModelOperatorResponse:
        runtime = RuntimeOptions()
        return self.describe_model_operator_with_options(request, runtime)

    async def describe_model_operator_async(
        self,
        request: main_models.DescribeModelOperatorRequest,
    ) -> main_models.DescribeModelOperatorResponse:
        runtime = RuntimeOptions()
        return await self.describe_model_operator_with_options_async(request, runtime)

    def describe_monitor_data_with_options(
        self,
        tmp_req: main_models.DescribeMonitorDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMonitorDataResponse:
        tmp_req.validate()
        request = main_models.DescribeMonitorDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.api_key_name):
            request.api_key_name_shrink = Utils.array_to_string_with_specified_style(tmp_req.api_key_name, 'ApiKeyName', 'json')
        query = {}
        if not DaraCore.is_null(request.api_key_name_shrink):
            query['ApiKeyName'] = request.api_key_name_shrink
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.interval):
            query['Interval'] = request.interval
        if not DaraCore.is_null(request.metric):
            query['Metric'] = request.metric
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMonitorData',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMonitorDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_monitor_data_with_options_async(
        self,
        tmp_req: main_models.DescribeMonitorDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeMonitorDataResponse:
        tmp_req.validate()
        request = main_models.DescribeMonitorDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.api_key_name):
            request.api_key_name_shrink = Utils.array_to_string_with_specified_style(tmp_req.api_key_name, 'ApiKeyName', 'json')
        query = {}
        if not DaraCore.is_null(request.api_key_name_shrink):
            query['ApiKeyName'] = request.api_key_name_shrink
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.interval):
            query['Interval'] = request.interval
        if not DaraCore.is_null(request.metric):
            query['Metric'] = request.metric
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeMonitorData',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeMonitorDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_monitor_data(
        self,
        request: main_models.DescribeMonitorDataRequest,
    ) -> main_models.DescribeMonitorDataResponse:
        runtime = RuntimeOptions()
        return self.describe_monitor_data_with_options(request, runtime)

    async def describe_monitor_data_async(
        self,
        request: main_models.DescribeMonitorDataRequest,
    ) -> main_models.DescribeMonitorDataResponse:
        runtime = RuntimeOptions()
        return await self.describe_monitor_data_with_options_async(request, runtime)

    def describe_sandbox_templates_with_options(
        self,
        request: main_models.DescribeSandboxTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSandboxTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSandboxTemplates',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSandboxTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_sandbox_templates_with_options_async(
        self,
        request: main_models.DescribeSandboxTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeSandboxTemplatesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.template_name):
            query['TemplateName'] = request.template_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeSandboxTemplates',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeSandboxTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_sandbox_templates(
        self,
        request: main_models.DescribeSandboxTemplatesRequest,
    ) -> main_models.DescribeSandboxTemplatesResponse:
        runtime = RuntimeOptions()
        return self.describe_sandbox_templates_with_options(request, runtime)

    async def describe_sandbox_templates_async(
        self,
        request: main_models.DescribeSandboxTemplatesRequest,
    ) -> main_models.DescribeSandboxTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.describe_sandbox_templates_with_options_async(request, runtime)

    def describe_whitelist_ips_with_options(
        self,
        request: main_models.DescribeWhitelistIpsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWhitelistIpsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWhitelistIps',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWhitelistIpsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_whitelist_ips_with_options_async(
        self,
        request: main_models.DescribeWhitelistIpsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWhitelistIpsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeWhitelistIps',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWhitelistIpsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_whitelist_ips(
        self,
        request: main_models.DescribeWhitelistIpsRequest,
    ) -> main_models.DescribeWhitelistIpsResponse:
        runtime = RuntimeOptions()
        return self.describe_whitelist_ips_with_options(request, runtime)

    async def describe_whitelist_ips_async(
        self,
        request: main_models.DescribeWhitelistIpsRequest,
    ) -> main_models.DescribeWhitelistIpsResponse:
        runtime = RuntimeOptions()
        return await self.describe_whitelist_ips_with_options_async(request, runtime)

    def disable_agent_runtime_with_options(
        self,
        request: main_models.DisableAgentRuntimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableAgentRuntimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableAgentRuntime',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableAgentRuntimeResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_agent_runtime_with_options_async(
        self,
        request: main_models.DisableAgentRuntimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableAgentRuntimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableAgentRuntime',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableAgentRuntimeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_agent_runtime(
        self,
        request: main_models.DisableAgentRuntimeRequest,
    ) -> main_models.DisableAgentRuntimeResponse:
        runtime = RuntimeOptions()
        return self.disable_agent_runtime_with_options(request, runtime)

    async def disable_agent_runtime_async(
        self,
        request: main_models.DisableAgentRuntimeRequest,
    ) -> main_models.DisableAgentRuntimeResponse:
        runtime = RuntimeOptions()
        return await self.disable_agent_runtime_with_options_async(request, runtime)

    def enable_agent_runtime_with_options(
        self,
        request: main_models.EnableAgentRuntimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EnableAgentRuntimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_group_id):
            query['SecurityGroupId'] = request.security_group_id
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableAgentRuntime',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableAgentRuntimeResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_agent_runtime_with_options_async(
        self,
        request: main_models.EnableAgentRuntimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EnableAgentRuntimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.security_group_id):
            query['SecurityGroupId'] = request.security_group_id
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableAgentRuntime',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableAgentRuntimeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_agent_runtime(
        self,
        request: main_models.EnableAgentRuntimeRequest,
    ) -> main_models.EnableAgentRuntimeResponse:
        runtime = RuntimeOptions()
        return self.enable_agent_runtime_with_options(request, runtime)

    async def enable_agent_runtime_async(
        self,
        request: main_models.EnableAgentRuntimeRequest,
    ) -> main_models.EnableAgentRuntimeResponse:
        runtime = RuntimeOptions()
        return await self.enable_agent_runtime_with_options_async(request, runtime)

    def get_agent_usage_entitlement_with_options(
        self,
        request: main_models.GetAgentUsageEntitlementRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentUsageEntitlementResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetAgentUsageEntitlement',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentUsageEntitlementResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_usage_entitlement_with_options_async(
        self,
        request: main_models.GetAgentUsageEntitlementRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentUsageEntitlementResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetAgentUsageEntitlement',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentUsageEntitlementResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_usage_entitlement(
        self,
        request: main_models.GetAgentUsageEntitlementRequest,
    ) -> main_models.GetAgentUsageEntitlementResponse:
        runtime = RuntimeOptions()
        return self.get_agent_usage_entitlement_with_options(request, runtime)

    async def get_agent_usage_entitlement_async(
        self,
        request: main_models.GetAgentUsageEntitlementRequest,
    ) -> main_models.GetAgentUsageEntitlementResponse:
        runtime = RuntimeOptions()
        return await self.get_agent_usage_entitlement_with_options_async(request, runtime)

    def get_agent_usage_overview_with_options(
        self,
        request: main_models.GetAgentUsageOverviewRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentUsageOverviewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.group_by):
            query['GroupBy'] = request.group_by
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentUsageOverview',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentUsageOverviewResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_usage_overview_with_options_async(
        self,
        request: main_models.GetAgentUsageOverviewRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentUsageOverviewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.group_by):
            query['GroupBy'] = request.group_by
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentUsageOverview',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentUsageOverviewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_usage_overview(
        self,
        request: main_models.GetAgentUsageOverviewRequest,
    ) -> main_models.GetAgentUsageOverviewResponse:
        runtime = RuntimeOptions()
        return self.get_agent_usage_overview_with_options(request, runtime)

    async def get_agent_usage_overview_async(
        self,
        request: main_models.GetAgentUsageOverviewRequest,
    ) -> main_models.GetAgentUsageOverviewResponse:
        runtime = RuntimeOptions()
        return await self.get_agent_usage_overview_with_options_async(request, runtime)

    def get_available_llmmodels_with_options(
        self,
        request: main_models.GetAvailableLLMModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAvailableLLMModelsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAvailableLLMModels',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAvailableLLMModelsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_available_llmmodels_with_options_async(
        self,
        request: main_models.GetAvailableLLMModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAvailableLLMModelsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAvailableLLMModels',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAvailableLLMModelsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_available_llmmodels(
        self,
        request: main_models.GetAvailableLLMModelsRequest,
    ) -> main_models.GetAvailableLLMModelsResponse:
        runtime = RuntimeOptions()
        return self.get_available_llmmodels_with_options(request, runtime)

    async def get_available_llmmodels_async(
        self,
        request: main_models.GetAvailableLLMModelsRequest,
    ) -> main_models.GetAvailableLLMModelsResponse:
        runtime = RuntimeOptions()
        return await self.get_available_llmmodels_with_options_async(request, runtime)

    def get_chat_model_with_options(
        self,
        request: main_models.GetChatModelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetChatModelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetChatModel',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetChatModelResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_chat_model_with_options_async(
        self,
        request: main_models.GetChatModelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetChatModelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetChatModel',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetChatModelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_chat_model(
        self,
        request: main_models.GetChatModelRequest,
    ) -> main_models.GetChatModelResponse:
        runtime = RuntimeOptions()
        return self.get_chat_model_with_options(request, runtime)

    async def get_chat_model_async(
        self,
        request: main_models.GetChatModelRequest,
    ) -> main_models.GetChatModelResponse:
        runtime = RuntimeOptions()
        return await self.get_chat_model_with_options_async(request, runtime)

    def get_context_database_credit_usage_summary_with_options(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.interval):
            query['Interval'] = request.interval
        if not DaraCore.is_null(request.item):
            query['Item'] = request.item
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.sub_item):
            query['SubItem'] = request.sub_item
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseCreditUsageSummary',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseCreditUsageSummaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_credit_usage_summary_with_options_async(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.interval):
            query['Interval'] = request.interval
        if not DaraCore.is_null(request.item):
            query['Item'] = request.item
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.sub_item):
            query['SubItem'] = request.sub_item
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseCreditUsageSummary',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseCreditUsageSummaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_credit_usage_summary(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryRequest,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_credit_usage_summary_with_options(request, runtime)

    async def get_context_database_credit_usage_summary_async(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryRequest,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_credit_usage_summary_with_options_async(request, runtime)

    def get_context_database_credit_usage_summary_by_member_with_options(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryByMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryByMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.item):
            query['Item'] = request.item
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseCreditUsageSummaryByMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseCreditUsageSummaryByMemberResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_credit_usage_summary_by_member_with_options_async(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryByMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryByMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.item):
            query['Item'] = request.item
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseCreditUsageSummaryByMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseCreditUsageSummaryByMemberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_credit_usage_summary_by_member(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryByMemberRequest,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryByMemberResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_credit_usage_summary_by_member_with_options(request, runtime)

    async def get_context_database_credit_usage_summary_by_member_async(
        self,
        request: main_models.GetContextDatabaseCreditUsageSummaryByMemberRequest,
    ) -> main_models.GetContextDatabaseCreditUsageSummaryByMemberResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_credit_usage_summary_by_member_with_options_async(request, runtime)

    def get_context_database_sync_connection_with_options(
        self,
        request: main_models.GetContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_connection_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_connection(
        self,
        request: main_models.GetContextDatabaseSyncConnectionRequest,
    ) -> main_models.GetContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_connection_with_options(request, runtime)

    async def get_context_database_sync_connection_async(
        self,
        request: main_models.GetContextDatabaseSyncConnectionRequest,
    ) -> main_models.GetContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_connection_with_options_async(request, runtime)

    def get_context_database_sync_connection_authorization_with_options(
        self,
        request: main_models.GetContextDatabaseSyncConnectionAuthorizationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncConnectionAuthorizationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncConnectionAuthorization',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncConnectionAuthorizationResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_connection_authorization_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncConnectionAuthorizationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncConnectionAuthorizationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncConnectionAuthorization',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncConnectionAuthorizationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_connection_authorization(
        self,
        request: main_models.GetContextDatabaseSyncConnectionAuthorizationRequest,
    ) -> main_models.GetContextDatabaseSyncConnectionAuthorizationResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_connection_authorization_with_options(request, runtime)

    async def get_context_database_sync_connection_authorization_async(
        self,
        request: main_models.GetContextDatabaseSyncConnectionAuthorizationRequest,
    ) -> main_models.GetContextDatabaseSyncConnectionAuthorizationResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_connection_authorization_with_options_async(request, runtime)

    def get_context_database_sync_discovery_task_with_options(
        self,
        request: main_models.GetContextDatabaseSyncDiscoveryTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncDiscoveryTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncDiscoveryTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncDiscoveryTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_discovery_task_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncDiscoveryTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncDiscoveryTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncDiscoveryTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncDiscoveryTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_discovery_task(
        self,
        request: main_models.GetContextDatabaseSyncDiscoveryTaskRequest,
    ) -> main_models.GetContextDatabaseSyncDiscoveryTaskResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_discovery_task_with_options(request, runtime)

    async def get_context_database_sync_discovery_task_async(
        self,
        request: main_models.GetContextDatabaseSyncDiscoveryTaskRequest,
    ) -> main_models.GetContextDatabaseSyncDiscoveryTaskResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_discovery_task_with_options_async(request, runtime)

    def get_context_database_sync_job_with_options(
        self,
        request: main_models.GetContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_job_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_job(
        self,
        request: main_models.GetContextDatabaseSyncJobRequest,
    ) -> main_models.GetContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_job_with_options(request, runtime)

    async def get_context_database_sync_job_async(
        self,
        request: main_models.GetContextDatabaseSyncJobRequest,
    ) -> main_models.GetContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_job_with_options_async(request, runtime)

    def get_context_database_sync_job_readiness_with_options(
        self,
        request: main_models.GetContextDatabaseSyncJobReadinessRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncJobReadinessResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncJobReadiness',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncJobReadinessResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_job_readiness_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncJobReadinessRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncJobReadinessResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncJobReadiness',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncJobReadinessResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_job_readiness(
        self,
        request: main_models.GetContextDatabaseSyncJobReadinessRequest,
    ) -> main_models.GetContextDatabaseSyncJobReadinessResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_job_readiness_with_options(request, runtime)

    async def get_context_database_sync_job_readiness_async(
        self,
        request: main_models.GetContextDatabaseSyncJobReadinessRequest,
    ) -> main_models.GetContextDatabaseSyncJobReadinessResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_job_readiness_with_options_async(request, runtime)

    def get_context_database_sync_job_schedule_with_options(
        self,
        request: main_models.GetContextDatabaseSyncJobScheduleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncJobScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncJobSchedule',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncJobScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_job_schedule_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncJobScheduleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncJobScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncJobSchedule',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncJobScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_job_schedule(
        self,
        request: main_models.GetContextDatabaseSyncJobScheduleRequest,
    ) -> main_models.GetContextDatabaseSyncJobScheduleResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_job_schedule_with_options(request, runtime)

    async def get_context_database_sync_job_schedule_async(
        self,
        request: main_models.GetContextDatabaseSyncJobScheduleRequest,
    ) -> main_models.GetContextDatabaseSyncJobScheduleResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_job_schedule_with_options_async(request, runtime)

    def get_context_database_sync_run_with_options(
        self,
        request: main_models.GetContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_run_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_run(
        self,
        request: main_models.GetContextDatabaseSyncRunRequest,
    ) -> main_models.GetContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_run_with_options(request, runtime)

    async def get_context_database_sync_run_async(
        self,
        request: main_models.GetContextDatabaseSyncRunRequest,
    ) -> main_models.GetContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_run_with_options_async(request, runtime)

    def get_context_database_sync_source_with_options(
        self,
        request: main_models.GetContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncSourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_source_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncSourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_source(
        self,
        request: main_models.GetContextDatabaseSyncSourceRequest,
    ) -> main_models.GetContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_source_with_options(request, runtime)

    async def get_context_database_sync_source_async(
        self,
        request: main_models.GetContextDatabaseSyncSourceRequest,
    ) -> main_models.GetContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_source_with_options_async(request, runtime)

    def get_context_database_sync_source_selection_with_options(
        self,
        request: main_models.GetContextDatabaseSyncSourceSelectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncSourceSelectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncSourceSelection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncSourceSelectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_sync_source_selection_with_options_async(
        self,
        request: main_models.GetContextDatabaseSyncSourceSelectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseSyncSourceSelectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseSyncSourceSelection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseSyncSourceSelectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_sync_source_selection(
        self,
        request: main_models.GetContextDatabaseSyncSourceSelectionRequest,
    ) -> main_models.GetContextDatabaseSyncSourceSelectionResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_sync_source_selection_with_options(request, runtime)

    async def get_context_database_sync_source_selection_async(
        self,
        request: main_models.GetContextDatabaseSyncSourceSelectionRequest,
    ) -> main_models.GetContextDatabaseSyncSourceSelectionResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_sync_source_selection_with_options_async(request, runtime)

    def get_context_database_usage_with_options(
        self,
        request: main_models.GetContextDatabaseUsageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseUsage',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_database_usage_with_options_async(
        self,
        request: main_models.GetContextDatabaseUsageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetContextDatabaseUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetContextDatabaseUsage',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextDatabaseUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_database_usage(
        self,
        request: main_models.GetContextDatabaseUsageRequest,
    ) -> main_models.GetContextDatabaseUsageResponse:
        runtime = RuntimeOptions()
        return self.get_context_database_usage_with_options(request, runtime)

    async def get_context_database_usage_async(
        self,
        request: main_models.GetContextDatabaseUsageRequest,
    ) -> main_models.GetContextDatabaseUsageResponse:
        runtime = RuntimeOptions()
        return await self.get_context_database_usage_with_options_async(request, runtime)

    def get_conversations_with_options(
        self,
        request: main_models.GetConversationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetConversationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.flow_id):
            query['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.last_id):
            query['LastId'] = request.last_id
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.pinned):
            query['Pinned'] = request.pinned
        if not DaraCore.is_null(request.schedule_id):
            query['ScheduleId'] = request.schedule_id
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetConversations',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetConversationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_conversations_with_options_async(
        self,
        request: main_models.GetConversationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetConversationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.flow_id):
            query['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.last_id):
            query['LastId'] = request.last_id
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.pinned):
            query['Pinned'] = request.pinned
        if not DaraCore.is_null(request.schedule_id):
            query['ScheduleId'] = request.schedule_id
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetConversations',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetConversationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_conversations(
        self,
        request: main_models.GetConversationsRequest,
    ) -> main_models.GetConversationsResponse:
        runtime = RuntimeOptions()
        return self.get_conversations_with_options(request, runtime)

    async def get_conversations_async(
        self,
        request: main_models.GetConversationsRequest,
    ) -> main_models.GetConversationsResponse:
        runtime = RuntimeOptions()
        return await self.get_conversations_with_options_async(request, runtime)

    def get_custom_agent_with_options(
        self,
        request: main_models.GetCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.custom_agent_id):
            query['CustomAgentId'] = request.custom_agent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_custom_agent_with_options_async(
        self,
        request: main_models.GetCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.custom_agent_id):
            query['CustomAgentId'] = request.custom_agent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_custom_agent(
        self,
        request: main_models.GetCustomAgentRequest,
    ) -> main_models.GetCustomAgentResponse:
        runtime = RuntimeOptions()
        return self.get_custom_agent_with_options(request, runtime)

    async def get_custom_agent_async(
        self,
        request: main_models.GetCustomAgentRequest,
    ) -> main_models.GetCustomAgentResponse:
        runtime = RuntimeOptions()
        return await self.get_custom_agent_with_options_async(request, runtime)

    def get_inspection_report_with_options(
        self,
        request: main_models.GetInspectionReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetInspectionReportResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetInspectionReport',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetInspectionReportResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_inspection_report_with_options_async(
        self,
        request: main_models.GetInspectionReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetInspectionReportResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetInspectionReport',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetInspectionReportResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_inspection_report(
        self,
        request: main_models.GetInspectionReportRequest,
    ) -> main_models.GetInspectionReportResponse:
        runtime = RuntimeOptions()
        return self.get_inspection_report_with_options(request, runtime)

    async def get_inspection_report_async(
        self,
        request: main_models.GetInspectionReportRequest,
    ) -> main_models.GetInspectionReportResponse:
        runtime = RuntimeOptions()
        return await self.get_inspection_report_with_options_async(request, runtime)

    def get_messages_with_options(
        self,
        request: main_models.GetMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.event_mode):
            query['EventMode'] = request.event_mode
        if not DaraCore.is_null(request.first_id):
            query['FirstId'] = request.first_id
        if not DaraCore.is_null(request.flow_id):
            query['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.schedule_id):
            query['ScheduleId'] = request.schedule_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMessagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_messages_with_options_async(
        self,
        request: main_models.GetMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.event_mode):
            query['EventMode'] = request.event_mode
        if not DaraCore.is_null(request.first_id):
            query['FirstId'] = request.first_id
        if not DaraCore.is_null(request.flow_id):
            query['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.schedule_id):
            query['ScheduleId'] = request.schedule_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMessagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_messages(
        self,
        request: main_models.GetMessagesRequest,
    ) -> main_models.GetMessagesResponse:
        runtime = RuntimeOptions()
        return self.get_messages_with_options(request, runtime)

    async def get_messages_async(
        self,
        request: main_models.GetMessagesRequest,
    ) -> main_models.GetMessagesResponse:
        runtime = RuntimeOptions()
        return await self.get_messages_with_options_async(request, runtime)

    def get_model_operator_order_with_options(
        self,
        request: main_models.GetModelOperatorOrderRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetModelOperatorOrderResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetModelOperatorOrder',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetModelOperatorOrderResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_model_operator_order_with_options_async(
        self,
        request: main_models.GetModelOperatorOrderRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetModelOperatorOrderResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['Region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetModelOperatorOrder',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetModelOperatorOrderResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_model_operator_order(
        self,
        request: main_models.GetModelOperatorOrderRequest,
    ) -> main_models.GetModelOperatorOrderResponse:
        runtime = RuntimeOptions()
        return self.get_model_operator_order_with_options(request, runtime)

    async def get_model_operator_order_async(
        self,
        request: main_models.GetModelOperatorOrderRequest,
    ) -> main_models.GetModelOperatorOrderResponse:
        runtime = RuntimeOptions()
        return await self.get_model_operator_order_with_options_async(request, runtime)

    def get_scheduled_instances_with_options(
        self,
        request: main_models.GetScheduledInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScheduledInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScheduledInstances',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScheduledInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_scheduled_instances_with_options_async(
        self,
        request: main_models.GetScheduledInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScheduledInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScheduledInstances',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScheduledInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_scheduled_instances(
        self,
        request: main_models.GetScheduledInstancesRequest,
    ) -> main_models.GetScheduledInstancesResponse:
        runtime = RuntimeOptions()
        return self.get_scheduled_instances_with_options(request, runtime)

    async def get_scheduled_instances_async(
        self,
        request: main_models.GetScheduledInstancesRequest,
    ) -> main_models.GetScheduledInstancesResponse:
        runtime = RuntimeOptions()
        return await self.get_scheduled_instances_with_options_async(request, runtime)

    def get_scheduled_reports_with_options(
        self,
        request: main_models.GetScheduledReportsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScheduledReportsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScheduledReports',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScheduledReportsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_scheduled_reports_with_options_async(
        self,
        request: main_models.GetScheduledReportsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScheduledReportsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScheduledReports',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScheduledReportsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_scheduled_reports(
        self,
        request: main_models.GetScheduledReportsRequest,
    ) -> main_models.GetScheduledReportsResponse:
        runtime = RuntimeOptions()
        return self.get_scheduled_reports_with_options(request, runtime)

    async def get_scheduled_reports_async(
        self,
        request: main_models.GetScheduledReportsRequest,
    ) -> main_models.GetScheduledReportsResponse:
        runtime = RuntimeOptions()
        return await self.get_scheduled_reports_with_options_async(request, runtime)

    def get_skill_with_options(
        self,
        request: main_models.GetSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.download):
            query['Download'] = request.download
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.path):
            query['Path'] = request.path
        if not DaraCore.is_null(request.skill_id):
            query['SkillId'] = request.skill_id
        if not DaraCore.is_null(request.version_id):
            query['VersionId'] = request.version_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_skill_with_options_async(
        self,
        request: main_models.GetSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.download):
            query['Download'] = request.download
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.path):
            query['Path'] = request.path
        if not DaraCore.is_null(request.skill_id):
            query['SkillId'] = request.skill_id
        if not DaraCore.is_null(request.version_id):
            query['VersionId'] = request.version_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_skill(
        self,
        request: main_models.GetSkillRequest,
    ) -> main_models.GetSkillResponse:
        runtime = RuntimeOptions()
        return self.get_skill_with_options(request, runtime)

    async def get_skill_async(
        self,
        request: main_models.GetSkillRequest,
    ) -> main_models.GetSkillResponse:
        runtime = RuntimeOptions()
        return await self.get_skill_with_options_async(request, runtime)

    def get_stand_alone_reports_with_options(
        self,
        request: main_models.GetStandAloneReportsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStandAloneReportsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStandAloneReports',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStandAloneReportsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_stand_alone_reports_with_options_async(
        self,
        request: main_models.GetStandAloneReportsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStandAloneReportsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStandAloneReports',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStandAloneReportsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_stand_alone_reports(
        self,
        request: main_models.GetStandAloneReportsRequest,
    ) -> main_models.GetStandAloneReportsResponse:
        runtime = RuntimeOptions()
        return self.get_stand_alone_reports_with_options(request, runtime)

    async def get_stand_alone_reports_async(
        self,
        request: main_models.GetStandAloneReportsRequest,
    ) -> main_models.GetStandAloneReportsResponse:
        runtime = RuntimeOptions()
        return await self.get_stand_alone_reports_with_options_async(request, runtime)

    def list_agent_usage_conversations_with_options(
        self,
        request: main_models.ListAgentUsageConversationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentUsageConversationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_ids):
            query['ChannelIds'] = request.channel_ids
        if not DaraCore.is_null(request.cursor):
            query['Cursor'] = request.cursor
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.model_ids):
            query['ModelIds'] = request.model_ids
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.sources):
            query['Sources'] = request.sources
        if not DaraCore.is_null(request.usage_types):
            query['UsageTypes'] = request.usage_types
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentUsageConversations',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentUsageConversationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_usage_conversations_with_options_async(
        self,
        request: main_models.ListAgentUsageConversationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentUsageConversationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_ids):
            query['ChannelIds'] = request.channel_ids
        if not DaraCore.is_null(request.cursor):
            query['Cursor'] = request.cursor
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.model_ids):
            query['ModelIds'] = request.model_ids
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.sources):
            query['Sources'] = request.sources
        if not DaraCore.is_null(request.usage_types):
            query['UsageTypes'] = request.usage_types
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentUsageConversations',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentUsageConversationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_usage_conversations(
        self,
        request: main_models.ListAgentUsageConversationsRequest,
    ) -> main_models.ListAgentUsageConversationsResponse:
        runtime = RuntimeOptions()
        return self.list_agent_usage_conversations_with_options(request, runtime)

    async def list_agent_usage_conversations_async(
        self,
        request: main_models.ListAgentUsageConversationsRequest,
    ) -> main_models.ListAgentUsageConversationsResponse:
        runtime = RuntimeOptions()
        return await self.list_agent_usage_conversations_with_options_async(request, runtime)

    def list_agent_usage_messages_with_options(
        self,
        request: main_models.ListAgentUsageMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentUsageMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.cursor):
            query['Cursor'] = request.cursor
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.model_ids):
            query['ModelIds'] = request.model_ids
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentUsageMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentUsageMessagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_usage_messages_with_options_async(
        self,
        request: main_models.ListAgentUsageMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentUsageMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.conversation_id):
            query['ConversationId'] = request.conversation_id
        if not DaraCore.is_null(request.cursor):
            query['Cursor'] = request.cursor
        if not DaraCore.is_null(request.limit):
            query['Limit'] = request.limit
        if not DaraCore.is_null(request.model_ids):
            query['ModelIds'] = request.model_ids
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentUsageMessages',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentUsageMessagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_usage_messages(
        self,
        request: main_models.ListAgentUsageMessagesRequest,
    ) -> main_models.ListAgentUsageMessagesResponse:
        runtime = RuntimeOptions()
        return self.list_agent_usage_messages_with_options(request, runtime)

    async def list_agent_usage_messages_async(
        self,
        request: main_models.ListAgentUsageMessagesRequest,
    ) -> main_models.ListAgentUsageMessagesResponse:
        runtime = RuntimeOptions()
        return await self.list_agent_usage_messages_with_options_async(request, runtime)

    def list_api_keys_with_options(
        self,
        request: main_models.ListApiKeysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListApiKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApiKeys',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListApiKeysResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_api_keys_with_options_async(
        self,
        request: main_models.ListApiKeysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListApiKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApiKeys',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListApiKeysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_api_keys(
        self,
        request: main_models.ListApiKeysRequest,
    ) -> main_models.ListApiKeysResponse:
        runtime = RuntimeOptions()
        return self.list_api_keys_with_options(request, runtime)

    async def list_api_keys_async(
        self,
        request: main_models.ListApiKeysRequest,
    ) -> main_models.ListApiKeysResponse:
        runtime = RuntimeOptions()
        return await self.list_api_keys_with_options_async(request, runtime)

    def list_context_database_api_keys_with_options(
        self,
        request: main_models.ListContextDatabaseApiKeysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseApiKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseApiKeys',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseApiKeysResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_api_keys_with_options_async(
        self,
        request: main_models.ListContextDatabaseApiKeysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseApiKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseApiKeys',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseApiKeysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_api_keys(
        self,
        request: main_models.ListContextDatabaseApiKeysRequest,
    ) -> main_models.ListContextDatabaseApiKeysResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_api_keys_with_options(request, runtime)

    async def list_context_database_api_keys_async(
        self,
        request: main_models.ListContextDatabaseApiKeysRequest,
    ) -> main_models.ListContextDatabaseApiKeysResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_api_keys_with_options_async(request, runtime)

    def list_context_database_credit_usage_records_with_options(
        self,
        request: main_models.ListContextDatabaseCreditUsageRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseCreditUsageRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.item):
            query['Item'] = request.item
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.sub_item):
            query['SubItem'] = request.sub_item
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseCreditUsageRecords',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseCreditUsageRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_credit_usage_records_with_options_async(
        self,
        request: main_models.ListContextDatabaseCreditUsageRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseCreditUsageRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.item):
            query['Item'] = request.item
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.sub_item):
            query['SubItem'] = request.sub_item
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseCreditUsageRecords',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseCreditUsageRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_credit_usage_records(
        self,
        request: main_models.ListContextDatabaseCreditUsageRecordsRequest,
    ) -> main_models.ListContextDatabaseCreditUsageRecordsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_credit_usage_records_with_options(request, runtime)

    async def list_context_database_credit_usage_records_async(
        self,
        request: main_models.ListContextDatabaseCreditUsageRecordsRequest,
    ) -> main_models.ListContextDatabaseCreditUsageRecordsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_credit_usage_records_with_options_async(request, runtime)

    def list_context_database_members_with_options(
        self,
        request: main_models.ListContextDatabaseMembersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseMembers',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseMembersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_members_with_options_async(
        self,
        request: main_models.ListContextDatabaseMembersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseMembers',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseMembersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_members(
        self,
        request: main_models.ListContextDatabaseMembersRequest,
    ) -> main_models.ListContextDatabaseMembersResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_members_with_options(request, runtime)

    async def list_context_database_members_async(
        self,
        request: main_models.ListContextDatabaseMembersRequest,
    ) -> main_models.ListContextDatabaseMembersResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_members_with_options_async(request, runtime)

    def list_context_database_sync_connections_with_options(
        self,
        request: main_models.ListContextDatabaseSyncConnectionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncConnectionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.plugin_id):
            query['PluginId'] = request.plugin_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncConnections',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncConnectionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_connections_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncConnectionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncConnectionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.plugin_id):
            query['PluginId'] = request.plugin_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncConnections',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncConnectionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_connections(
        self,
        request: main_models.ListContextDatabaseSyncConnectionsRequest,
    ) -> main_models.ListContextDatabaseSyncConnectionsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_connections_with_options(request, runtime)

    async def list_context_database_sync_connections_async(
        self,
        request: main_models.ListContextDatabaseSyncConnectionsRequest,
    ) -> main_models.ListContextDatabaseSyncConnectionsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_connections_with_options_async(request, runtime)

    def list_context_database_sync_job_documents_with_options(
        self,
        request: main_models.ListContextDatabaseSyncJobDocumentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncJobDocumentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncJobDocuments',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncJobDocumentsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_job_documents_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncJobDocumentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncJobDocumentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncJobDocuments',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncJobDocumentsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_job_documents(
        self,
        request: main_models.ListContextDatabaseSyncJobDocumentsRequest,
    ) -> main_models.ListContextDatabaseSyncJobDocumentsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_job_documents_with_options(request, runtime)

    async def list_context_database_sync_job_documents_async(
        self,
        request: main_models.ListContextDatabaseSyncJobDocumentsRequest,
    ) -> main_models.ListContextDatabaseSyncJobDocumentsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_job_documents_with_options_async(request, runtime)

    def list_context_database_sync_job_exclusions_with_options(
        self,
        request: main_models.ListContextDatabaseSyncJobExclusionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncJobExclusionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncJobExclusions',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncJobExclusionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_job_exclusions_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncJobExclusionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncJobExclusionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncJobExclusions',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncJobExclusionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_job_exclusions(
        self,
        request: main_models.ListContextDatabaseSyncJobExclusionsRequest,
    ) -> main_models.ListContextDatabaseSyncJobExclusionsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_job_exclusions_with_options(request, runtime)

    async def list_context_database_sync_job_exclusions_async(
        self,
        request: main_models.ListContextDatabaseSyncJobExclusionsRequest,
    ) -> main_models.ListContextDatabaseSyncJobExclusionsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_job_exclusions_with_options_async(request, runtime)

    def list_context_database_sync_jobs_with_options(
        self,
        request: main_models.ListContextDatabaseSyncJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncJobs',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_jobs_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncJobs',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_jobs(
        self,
        request: main_models.ListContextDatabaseSyncJobsRequest,
    ) -> main_models.ListContextDatabaseSyncJobsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_jobs_with_options(request, runtime)

    async def list_context_database_sync_jobs_async(
        self,
        request: main_models.ListContextDatabaseSyncJobsRequest,
    ) -> main_models.ListContextDatabaseSyncJobsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_jobs_with_options_async(request, runtime)

    def list_context_database_sync_plugins_with_options(
        self,
        request: main_models.ListContextDatabaseSyncPluginsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncPluginsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncPlugins',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncPluginsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_plugins_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncPluginsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncPluginsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncPlugins',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncPluginsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_plugins(
        self,
        request: main_models.ListContextDatabaseSyncPluginsRequest,
    ) -> main_models.ListContextDatabaseSyncPluginsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_plugins_with_options(request, runtime)

    async def list_context_database_sync_plugins_async(
        self,
        request: main_models.ListContextDatabaseSyncPluginsRequest,
    ) -> main_models.ListContextDatabaseSyncPluginsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_plugins_with_options_async(request, runtime)

    def list_context_database_sync_run_items_with_options(
        self,
        request: main_models.ListContextDatabaseSyncRunItemsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncRunItemsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncRunItems',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncRunItemsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_run_items_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncRunItemsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncRunItemsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncRunItems',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncRunItemsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_run_items(
        self,
        request: main_models.ListContextDatabaseSyncRunItemsRequest,
    ) -> main_models.ListContextDatabaseSyncRunItemsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_run_items_with_options(request, runtime)

    async def list_context_database_sync_run_items_async(
        self,
        request: main_models.ListContextDatabaseSyncRunItemsRequest,
    ) -> main_models.ListContextDatabaseSyncRunItemsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_run_items_with_options_async(request, runtime)

    def list_context_database_sync_run_logs_with_options(
        self,
        request: main_models.ListContextDatabaseSyncRunLogsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncRunLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncRunLogs',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncRunLogsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_run_logs_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncRunLogsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncRunLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncRunLogs',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncRunLogsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_run_logs(
        self,
        request: main_models.ListContextDatabaseSyncRunLogsRequest,
    ) -> main_models.ListContextDatabaseSyncRunLogsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_run_logs_with_options(request, runtime)

    async def list_context_database_sync_run_logs_async(
        self,
        request: main_models.ListContextDatabaseSyncRunLogsRequest,
    ) -> main_models.ListContextDatabaseSyncRunLogsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_run_logs_with_options_async(request, runtime)

    def list_context_database_sync_runs_with_options(
        self,
        request: main_models.ListContextDatabaseSyncRunsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncRuns',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncRunsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_runs_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncRunsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncRuns',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncRunsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_runs(
        self,
        request: main_models.ListContextDatabaseSyncRunsRequest,
    ) -> main_models.ListContextDatabaseSyncRunsResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_runs_with_options(request, runtime)

    async def list_context_database_sync_runs_async(
        self,
        request: main_models.ListContextDatabaseSyncRunsRequest,
    ) -> main_models.ListContextDatabaseSyncRunsResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_runs_with_options_async(request, runtime)

    def list_context_database_sync_source_tree_nodes_with_options(
        self,
        request: main_models.ListContextDatabaseSyncSourceTreeNodesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncSourceTreeNodesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.discovery_scope):
            query['DiscoveryScope'] = request.discovery_scope
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.parent_key):
            query['ParentKey'] = request.parent_key
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncSourceTreeNodes',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncSourceTreeNodesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_source_tree_nodes_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncSourceTreeNodesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncSourceTreeNodesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.discovery_scope):
            query['DiscoveryScope'] = request.discovery_scope
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.parent_key):
            query['ParentKey'] = request.parent_key
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncSourceTreeNodes',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncSourceTreeNodesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_source_tree_nodes(
        self,
        request: main_models.ListContextDatabaseSyncSourceTreeNodesRequest,
    ) -> main_models.ListContextDatabaseSyncSourceTreeNodesResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_source_tree_nodes_with_options(request, runtime)

    async def list_context_database_sync_source_tree_nodes_async(
        self,
        request: main_models.ListContextDatabaseSyncSourceTreeNodesRequest,
    ) -> main_models.ListContextDatabaseSyncSourceTreeNodesResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_source_tree_nodes_with_options_async(request, runtime)

    def list_context_database_sync_sources_with_options(
        self,
        request: main_models.ListContextDatabaseSyncSourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncSourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncSources',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncSourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_sync_sources_with_options_async(
        self,
        request: main_models.ListContextDatabaseSyncSourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseSyncSourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseSyncSources',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseSyncSourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_sync_sources(
        self,
        request: main_models.ListContextDatabaseSyncSourcesRequest,
    ) -> main_models.ListContextDatabaseSyncSourcesResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_sync_sources_with_options(request, runtime)

    async def list_context_database_sync_sources_async(
        self,
        request: main_models.ListContextDatabaseSyncSourcesRequest,
    ) -> main_models.ListContextDatabaseSyncSourcesResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_sync_sources_with_options_async(request, runtime)

    def list_context_database_workspaces_with_options(
        self,
        request: main_models.ListContextDatabaseWorkspacesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseWorkspacesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseWorkspaces',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseWorkspacesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_context_database_workspaces_with_options_async(
        self,
        request: main_models.ListContextDatabaseWorkspacesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListContextDatabaseWorkspacesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextDatabaseWorkspaces',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListContextDatabaseWorkspacesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_context_database_workspaces(
        self,
        request: main_models.ListContextDatabaseWorkspacesRequest,
    ) -> main_models.ListContextDatabaseWorkspacesResponse:
        runtime = RuntimeOptions()
        return self.list_context_database_workspaces_with_options(request, runtime)

    async def list_context_database_workspaces_async(
        self,
        request: main_models.ListContextDatabaseWorkspacesRequest,
    ) -> main_models.ListContextDatabaseWorkspacesResponse:
        runtime = RuntimeOptions()
        return await self.list_context_database_workspaces_with_options_async(request, runtime)

    def list_custom_agent_with_options(
        self,
        request: main_models.ListCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCustomAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCustomAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_custom_agent_with_options_async(
        self,
        request: main_models.ListCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCustomAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCustomAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_custom_agent(
        self,
        request: main_models.ListCustomAgentRequest,
    ) -> main_models.ListCustomAgentResponse:
        runtime = RuntimeOptions()
        return self.list_custom_agent_with_options(request, runtime)

    async def list_custom_agent_async(
        self,
        request: main_models.ListCustomAgentRequest,
    ) -> main_models.ListCustomAgentResponse:
        runtime = RuntimeOptions()
        return await self.list_custom_agent_with_options_async(request, runtime)

    def list_custom_agent_tools_with_options(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.ListCustomAgentToolsResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListCustomAgentTools',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCustomAgentToolsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_custom_agent_tools_with_options_async(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.ListCustomAgentToolsResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListCustomAgentTools',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCustomAgentToolsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_custom_agent_tools(self) -> main_models.ListCustomAgentToolsResponse:
        runtime = RuntimeOptions()
        return self.list_custom_agent_tools_with_options(runtime)

    async def list_custom_agent_tools_async(self) -> main_models.ListCustomAgentToolsResponse:
        runtime = RuntimeOptions()
        return await self.list_custom_agent_tools_with_options_async(runtime)

    def list_llmgateway_metrics_with_options(
        self,
        request: main_models.ListLLMGatewayMetricsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLLMGatewayMetricsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['Granularity'] = request.granularity
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.metric_type):
            query['MetricType'] = request.metric_type
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLLMGatewayMetrics',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLLMGatewayMetricsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_llmgateway_metrics_with_options_async(
        self,
        request: main_models.ListLLMGatewayMetricsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLLMGatewayMetricsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['Granularity'] = request.granularity
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.metric_type):
            query['MetricType'] = request.metric_type
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLLMGatewayMetrics',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLLMGatewayMetricsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_llmgateway_metrics(
        self,
        request: main_models.ListLLMGatewayMetricsRequest,
    ) -> main_models.ListLLMGatewayMetricsResponse:
        runtime = RuntimeOptions()
        return self.list_llmgateway_metrics_with_options(request, runtime)

    async def list_llmgateway_metrics_async(
        self,
        request: main_models.ListLLMGatewayMetricsRequest,
    ) -> main_models.ListLLMGatewayMetricsResponse:
        runtime = RuntimeOptions()
        return await self.list_llmgateway_metrics_with_options_async(request, runtime)

    def list_llmtoken_usage_with_options(
        self,
        request: main_models.ListLLMTokenUsageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLLMTokenUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLLMTokenUsage',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLLMTokenUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_llmtoken_usage_with_options_async(
        self,
        request: main_models.ListLLMTokenUsageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLLMTokenUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLLMTokenUsage',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLLMTokenUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_llmtoken_usage(
        self,
        request: main_models.ListLLMTokenUsageRequest,
    ) -> main_models.ListLLMTokenUsageResponse:
        runtime = RuntimeOptions()
        return self.list_llmtoken_usage_with_options(request, runtime)

    async def list_llmtoken_usage_async(
        self,
        request: main_models.ListLLMTokenUsageRequest,
    ) -> main_models.ListLLMTokenUsageResponse:
        runtime = RuntimeOptions()
        return await self.list_llmtoken_usage_with_options_async(request, runtime)

    def list_scheduled_tasks_with_options(
        self,
        request: main_models.ListScheduledTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScheduledTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListScheduledTasks',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScheduledTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_scheduled_tasks_with_options_async(
        self,
        request: main_models.ListScheduledTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScheduledTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListScheduledTasks',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScheduledTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_scheduled_tasks(
        self,
        request: main_models.ListScheduledTasksRequest,
    ) -> main_models.ListScheduledTasksResponse:
        runtime = RuntimeOptions()
        return self.list_scheduled_tasks_with_options(request, runtime)

    async def list_scheduled_tasks_async(
        self,
        request: main_models.ListScheduledTasksRequest,
    ) -> main_models.ListScheduledTasksResponse:
        runtime = RuntimeOptions()
        return await self.list_scheduled_tasks_with_options_async(request, runtime)

    def list_skill_with_options(
        self,
        request: main_models.ListSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.scope):
            query['Scope'] = request.scope
        if not DaraCore.is_null(request.sort):
            query['Sort'] = request.sort
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_skill_with_options_async(
        self,
        request: main_models.ListSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.scope):
            query['Scope'] = request.scope
        if not DaraCore.is_null(request.sort):
            query['Sort'] = request.sort
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_skill(
        self,
        request: main_models.ListSkillRequest,
    ) -> main_models.ListSkillResponse:
        runtime = RuntimeOptions()
        return self.list_skill_with_options(request, runtime)

    async def list_skill_async(
        self,
        request: main_models.ListSkillRequest,
    ) -> main_models.ListSkillResponse:
        runtime = RuntimeOptions()
        return await self.list_skill_with_options_async(request, runtime)

    def modify_app_instance_with_options(
        self,
        tmp_req: main_models.ModifyAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInstanceResponse:
        tmp_req.validate()
        request = main_models.ModifyAppInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.components):
            request.components_shrink = Utils.array_to_string_with_specified_style(tmp_req.components, 'Components', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.components_shrink):
            query['Components'] = request.components_shrink
        if not DaraCore.is_null(request.dbinstance_name):
            query['DBInstanceName'] = request.dbinstance_name
        if not DaraCore.is_null(request.instance_class):
            query['InstanceClass'] = request.instance_class
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.migration_mode):
            query['MigrationMode'] = request.migration_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_app_instance_with_options_async(
        self,
        tmp_req: main_models.ModifyAppInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInstanceResponse:
        tmp_req.validate()
        request = main_models.ModifyAppInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.components):
            request.components_shrink = Utils.array_to_string_with_specified_style(tmp_req.components, 'Components', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.components_shrink):
            query['Components'] = request.components_shrink
        if not DaraCore.is_null(request.dbinstance_name):
            query['DBInstanceName'] = request.dbinstance_name
        if not DaraCore.is_null(request.instance_class):
            query['InstanceClass'] = request.instance_class
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.migration_mode):
            query['MigrationMode'] = request.migration_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_app_instance(
        self,
        request: main_models.ModifyAppInstanceRequest,
    ) -> main_models.ModifyAppInstanceResponse:
        runtime = RuntimeOptions()
        return self.modify_app_instance_with_options(request, runtime)

    async def modify_app_instance_async(
        self,
        request: main_models.ModifyAppInstanceRequest,
    ) -> main_models.ModifyAppInstanceResponse:
        runtime = RuntimeOptions()
        return await self.modify_app_instance_with_options_async(request, runtime)

    def modify_instance_auth_config_with_options(
        self,
        tmp_req: main_models.ModifyInstanceAuthConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceAuthConfigResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceAuthConfigShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config_list):
            request.config_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.config_list, 'ConfigList', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.config_list_shrink):
            query['ConfigList'] = request.config_list_shrink
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceAuthConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceAuthConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_auth_config_with_options_async(
        self,
        tmp_req: main_models.ModifyInstanceAuthConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceAuthConfigResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceAuthConfigShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config_list):
            request.config_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.config_list, 'ConfigList', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.config_list_shrink):
            query['ConfigList'] = request.config_list_shrink
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceAuthConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceAuthConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_auth_config(
        self,
        request: main_models.ModifyInstanceAuthConfigRequest,
    ) -> main_models.ModifyInstanceAuthConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_auth_config_with_options(request, runtime)

    async def modify_instance_auth_config_async(
        self,
        request: main_models.ModifyInstanceAuthConfigRequest,
    ) -> main_models.ModifyInstanceAuthConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_auth_config_with_options_async(request, runtime)

    def modify_instance_config_with_options(
        self,
        request: main_models.ModifyInstanceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.config_name):
            query['ConfigName'] = request.config_name
        if not DaraCore.is_null(request.config_value):
            query['ConfigValue'] = request.config_value
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_config_with_options_async(
        self,
        request: main_models.ModifyInstanceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.config_name):
            query['ConfigName'] = request.config_name
        if not DaraCore.is_null(request.config_value):
            query['ConfigValue'] = request.config_value
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_config(
        self,
        request: main_models.ModifyInstanceConfigRequest,
    ) -> main_models.ModifyInstanceConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_config_with_options(request, runtime)

    async def modify_instance_config_async(
        self,
        request: main_models.ModifyInstanceConfigRequest,
    ) -> main_models.ModifyInstanceConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_config_with_options_async(request, runtime)

    def modify_instance_ip_whitelist_with_options(
        self,
        request: main_models.ModifyInstanceIpWhitelistRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceIpWhitelistResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.ip_whitelist):
            query['IpWhitelist'] = request.ip_whitelist
        if not DaraCore.is_null(request.modify_mode):
            query['ModifyMode'] = request.modify_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceIpWhitelist',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceIpWhitelistResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_ip_whitelist_with_options_async(
        self,
        request: main_models.ModifyInstanceIpWhitelistRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceIpWhitelistResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.group_name):
            query['GroupName'] = request.group_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.ip_whitelist):
            query['IpWhitelist'] = request.ip_whitelist
        if not DaraCore.is_null(request.modify_mode):
            query['ModifyMode'] = request.modify_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceIpWhitelist',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceIpWhitelistResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_ip_whitelist(
        self,
        request: main_models.ModifyInstanceIpWhitelistRequest,
    ) -> main_models.ModifyInstanceIpWhitelistResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_ip_whitelist_with_options(request, runtime)

    async def modify_instance_ip_whitelist_async(
        self,
        request: main_models.ModifyInstanceIpWhitelistRequest,
    ) -> main_models.ModifyInstanceIpWhitelistResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_ip_whitelist_with_options_async(request, runtime)

    def modify_instance_ragconfig_with_options(
        self,
        tmp_req: main_models.ModifyInstanceRAGConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceRAGConfigResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceRAGConfigShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config_list):
            request.config_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.config_list, 'ConfigList', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.config_list_shrink):
            query['ConfigList'] = request.config_list_shrink
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceRAGConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceRAGConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_ragconfig_with_options_async(
        self,
        tmp_req: main_models.ModifyInstanceRAGConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceRAGConfigResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceRAGConfigShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config_list):
            request.config_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.config_list, 'ConfigList', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.config_list_shrink):
            query['ConfigList'] = request.config_list_shrink
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceRAGConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceRAGConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_ragconfig(
        self,
        request: main_models.ModifyInstanceRAGConfigRequest,
    ) -> main_models.ModifyInstanceRAGConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_ragconfig_with_options(request, runtime)

    async def modify_instance_ragconfig_async(
        self,
        request: main_models.ModifyInstanceRAGConfigRequest,
    ) -> main_models.ModifyInstanceRAGConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_ragconfig_with_options_async(request, runtime)

    def modify_instance_sslwith_options(
        self,
        request: main_models.ModifyInstanceSSLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceSSLResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.catype):
            query['CAType'] = request.catype
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sslenabled):
            query['SSLEnabled'] = request.sslenabled
        if not DaraCore.is_null(request.server_cert):
            query['ServerCert'] = request.server_cert
        if not DaraCore.is_null(request.server_key):
            query['ServerKey'] = request.server_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceSSL',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceSSLResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_sslwith_options_async(
        self,
        request: main_models.ModifyInstanceSSLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceSSLResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.catype):
            query['CAType'] = request.catype
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sslenabled):
            query['SSLEnabled'] = request.sslenabled
        if not DaraCore.is_null(request.server_cert):
            query['ServerCert'] = request.server_cert
        if not DaraCore.is_null(request.server_key):
            query['ServerKey'] = request.server_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceSSL',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceSSLResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_ssl(
        self,
        request: main_models.ModifyInstanceSSLRequest,
    ) -> main_models.ModifyInstanceSSLResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_sslwith_options(request, runtime)

    async def modify_instance_ssl_async(
        self,
        request: main_models.ModifyInstanceSSLRequest,
    ) -> main_models.ModifyInstanceSSLResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_sslwith_options_async(request, runtime)

    def modify_instance_storage_config_with_options(
        self,
        tmp_req: main_models.ModifyInstanceStorageConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceStorageConfigResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceStorageConfigShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config_list):
            request.config_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.config_list, 'ConfigList', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.config_list_shrink):
            query['ConfigList'] = request.config_list_shrink
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceStorageConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceStorageConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instance_storage_config_with_options_async(
        self,
        tmp_req: main_models.ModifyInstanceStorageConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstanceStorageConfigResponse:
        tmp_req.validate()
        request = main_models.ModifyInstanceStorageConfigShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config_list):
            request.config_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.config_list, 'ConfigList', 'json')
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.config_list_shrink):
            query['ConfigList'] = request.config_list_shrink
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstanceStorageConfig',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstanceStorageConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instance_storage_config(
        self,
        request: main_models.ModifyInstanceStorageConfigRequest,
    ) -> main_models.ModifyInstanceStorageConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_instance_storage_config_with_options(request, runtime)

    async def modify_instance_storage_config_async(
        self,
        request: main_models.ModifyInstanceStorageConfigRequest,
    ) -> main_models.ModifyInstanceStorageConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_instance_storage_config_with_options_async(request, runtime)

    def modify_instances_sslwith_options(
        self,
        tmp_req: main_models.ModifyInstancesSSLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstancesSSLResponse:
        tmp_req.validate()
        request = main_models.ModifyInstancesSSLShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.instance_names):
            request.instance_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.instance_names, 'InstanceNames', 'json')
        query = {}
        if not DaraCore.is_null(request.catype):
            query['CAType'] = request.catype
        if not DaraCore.is_null(request.instance_names_shrink):
            query['InstanceNames'] = request.instance_names_shrink
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sslenabled):
            query['SSLEnabled'] = request.sslenabled
        if not DaraCore.is_null(request.server_cert):
            query['ServerCert'] = request.server_cert
        if not DaraCore.is_null(request.server_key):
            query['ServerKey'] = request.server_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstancesSSL',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstancesSSLResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_instances_sslwith_options_async(
        self,
        tmp_req: main_models.ModifyInstancesSSLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyInstancesSSLResponse:
        tmp_req.validate()
        request = main_models.ModifyInstancesSSLShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.instance_names):
            request.instance_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.instance_names, 'InstanceNames', 'json')
        query = {}
        if not DaraCore.is_null(request.catype):
            query['CAType'] = request.catype
        if not DaraCore.is_null(request.instance_names_shrink):
            query['InstanceNames'] = request.instance_names_shrink
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sslenabled):
            query['SSLEnabled'] = request.sslenabled
        if not DaraCore.is_null(request.server_cert):
            query['ServerCert'] = request.server_cert
        if not DaraCore.is_null(request.server_key):
            query['ServerKey'] = request.server_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyInstancesSSL',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyInstancesSSLResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_instances_ssl(
        self,
        request: main_models.ModifyInstancesSSLRequest,
    ) -> main_models.ModifyInstancesSSLResponse:
        runtime = RuntimeOptions()
        return self.modify_instances_sslwith_options(request, runtime)

    async def modify_instances_ssl_async(
        self,
        request: main_models.ModifyInstancesSSLRequest,
    ) -> main_models.ModifyInstancesSSLResponse:
        runtime = RuntimeOptions()
        return await self.modify_instances_sslwith_options_async(request, runtime)

    def modify_messages_feedbacks_with_options(
        self,
        request: main_models.ModifyMessagesFeedbacksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyMessagesFeedbacksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.content):
            query['Content'] = request.content
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        if not DaraCore.is_null(request.rating):
            query['Rating'] = request.rating
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyMessagesFeedbacks',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyMessagesFeedbacksResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_messages_feedbacks_with_options_async(
        self,
        request: main_models.ModifyMessagesFeedbacksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyMessagesFeedbacksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.content):
            query['Content'] = request.content
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        if not DaraCore.is_null(request.rating):
            query['Rating'] = request.rating
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyMessagesFeedbacks',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyMessagesFeedbacksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_messages_feedbacks(
        self,
        request: main_models.ModifyMessagesFeedbacksRequest,
    ) -> main_models.ModifyMessagesFeedbacksResponse:
        runtime = RuntimeOptions()
        return self.modify_messages_feedbacks_with_options(request, runtime)

    async def modify_messages_feedbacks_async(
        self,
        request: main_models.ModifyMessagesFeedbacksRequest,
    ) -> main_models.ModifyMessagesFeedbacksResponse:
        runtime = RuntimeOptions()
        return await self.modify_messages_feedbacks_with_options_async(request, runtime)

    def modify_sandbox_template_with_options(
        self,
        tmp_req: main_models.ModifySandboxTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifySandboxTemplateResponse:
        tmp_req.validate()
        request = main_models.ModifySandboxTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = {}
        if not DaraCore.is_null(request.default_cpu):
            query['DefaultCpu'] = request.default_cpu
        if not DaraCore.is_null(request.default_disk):
            query['DefaultDisk'] = request.default_disk
        if not DaraCore.is_null(request.default_memory):
            query['DefaultMemory'] = request.default_memory
        if not DaraCore.is_null(request.image):
            query['Image'] = request.image
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.replicas):
            query['Replicas'] = request.replicas
        if not DaraCore.is_null(request.tags_shrink):
            query['Tags'] = request.tags_shrink
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifySandboxTemplate',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifySandboxTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_sandbox_template_with_options_async(
        self,
        tmp_req: main_models.ModifySandboxTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifySandboxTemplateResponse:
        tmp_req.validate()
        request = main_models.ModifySandboxTemplateShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'Tags', 'json')
        query = {}
        if not DaraCore.is_null(request.default_cpu):
            query['DefaultCpu'] = request.default_cpu
        if not DaraCore.is_null(request.default_disk):
            query['DefaultDisk'] = request.default_disk
        if not DaraCore.is_null(request.default_memory):
            query['DefaultMemory'] = request.default_memory
        if not DaraCore.is_null(request.image):
            query['Image'] = request.image
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.replicas):
            query['Replicas'] = request.replicas
        if not DaraCore.is_null(request.tags_shrink):
            query['Tags'] = request.tags_shrink
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifySandboxTemplate',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifySandboxTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_sandbox_template(
        self,
        request: main_models.ModifySandboxTemplateRequest,
    ) -> main_models.ModifySandboxTemplateResponse:
        runtime = RuntimeOptions()
        return self.modify_sandbox_template_with_options(request, runtime)

    async def modify_sandbox_template_async(
        self,
        request: main_models.ModifySandboxTemplateRequest,
    ) -> main_models.ModifySandboxTemplateResponse:
        runtime = RuntimeOptions()
        return await self.modify_sandbox_template_with_options_async(request, runtime)

    def modify_scheduled_task_with_options(
        self,
        request: main_models.ModifyScheduledTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyScheduledTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.inspection_items):
            query['InspectionItems'] = request.inspection_items
        if not DaraCore.is_null(request.instance_ids):
            query['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.report_language):
            query['ReportLanguage'] = request.report_language
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.time_range):
            query['TimeRange'] = request.time_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyScheduledTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyScheduledTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_scheduled_task_with_options_async(
        self,
        request: main_models.ModifyScheduledTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyScheduledTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.frequency):
            query['Frequency'] = request.frequency
        if not DaraCore.is_null(request.inspection_items):
            query['InspectionItems'] = request.inspection_items
        if not DaraCore.is_null(request.instance_ids):
            query['InstanceIds'] = request.instance_ids
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.report_language):
            query['ReportLanguage'] = request.report_language
        if not DaraCore.is_null(request.scheduled_id):
            query['ScheduledId'] = request.scheduled_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.template_id):
            query['TemplateId'] = request.template_id
        if not DaraCore.is_null(request.time_range):
            query['TimeRange'] = request.time_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyScheduledTask',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyScheduledTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_scheduled_task(
        self,
        request: main_models.ModifyScheduledTaskRequest,
    ) -> main_models.ModifyScheduledTaskResponse:
        runtime = RuntimeOptions()
        return self.modify_scheduled_task_with_options(request, runtime)

    async def modify_scheduled_task_async(
        self,
        request: main_models.ModifyScheduledTaskRequest,
    ) -> main_models.ModifyScheduledTaskResponse:
        runtime = RuntimeOptions()
        return await self.modify_scheduled_task_with_options_async(request, runtime)

    def modify_whitelist_ips_with_options(
        self,
        request: main_models.ModifyWhitelistIpsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWhitelistIpsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.ip_whitelist):
            query['IpWhitelist'] = request.ip_whitelist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWhitelistIps',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWhitelistIpsResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_whitelist_ips_with_options_async(
        self,
        request: main_models.ModifyWhitelistIpsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyWhitelistIpsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.ip_whitelist):
            query['IpWhitelist'] = request.ip_whitelist
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyWhitelistIps',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyWhitelistIpsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_whitelist_ips(
        self,
        request: main_models.ModifyWhitelistIpsRequest,
    ) -> main_models.ModifyWhitelistIpsResponse:
        runtime = RuntimeOptions()
        return self.modify_whitelist_ips_with_options(request, runtime)

    async def modify_whitelist_ips_async(
        self,
        request: main_models.ModifyWhitelistIpsRequest,
    ) -> main_models.ModifyWhitelistIpsResponse:
        runtime = RuntimeOptions()
        return await self.modify_whitelist_ips_with_options_async(request, runtime)

    def remove_context_database_sync_job_exclusion_with_options(
        self,
        request: main_models.RemoveContextDatabaseSyncJobExclusionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveContextDatabaseSyncJobExclusionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.document_id):
            query['DocumentId'] = request.document_id
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveContextDatabaseSyncJobExclusion',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveContextDatabaseSyncJobExclusionResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_context_database_sync_job_exclusion_with_options_async(
        self,
        request: main_models.RemoveContextDatabaseSyncJobExclusionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveContextDatabaseSyncJobExclusionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.document_id):
            query['DocumentId'] = request.document_id
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveContextDatabaseSyncJobExclusion',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveContextDatabaseSyncJobExclusionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_context_database_sync_job_exclusion(
        self,
        request: main_models.RemoveContextDatabaseSyncJobExclusionRequest,
    ) -> main_models.RemoveContextDatabaseSyncJobExclusionResponse:
        runtime = RuntimeOptions()
        return self.remove_context_database_sync_job_exclusion_with_options(request, runtime)

    async def remove_context_database_sync_job_exclusion_async(
        self,
        request: main_models.RemoveContextDatabaseSyncJobExclusionRequest,
    ) -> main_models.RemoveContextDatabaseSyncJobExclusionResponse:
        runtime = RuntimeOptions()
        return await self.remove_context_database_sync_job_exclusion_with_options_async(request, runtime)

    def rename_api_key_with_options(
        self,
        request: main_models.RenameApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenameApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.key_name):
            query['KeyName'] = request.key_name
        if not DaraCore.is_null(request.role_arn):
            query['RoleArn'] = request.role_arn
        if not DaraCore.is_null(request.role_name):
            query['RoleName'] = request.role_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RenameApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenameApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def rename_api_key_with_options_async(
        self,
        request: main_models.RenameApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RenameApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.key_name):
            query['KeyName'] = request.key_name
        if not DaraCore.is_null(request.role_arn):
            query['RoleArn'] = request.role_arn
        if not DaraCore.is_null(request.role_name):
            query['RoleName'] = request.role_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RenameApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RenameApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def rename_api_key(
        self,
        request: main_models.RenameApiKeyRequest,
    ) -> main_models.RenameApiKeyResponse:
        runtime = RuntimeOptions()
        return self.rename_api_key_with_options(request, runtime)

    async def rename_api_key_async(
        self,
        request: main_models.RenameApiKeyRequest,
    ) -> main_models.RenameApiKeyResponse:
        runtime = RuntimeOptions()
        return await self.rename_api_key_with_options_async(request, runtime)

    def reset_api_key_with_options(
        self,
        request: main_models.ResetApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def reset_api_key_with_options_async(
        self,
        request: main_models.ResetApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reset_api_key(
        self,
        request: main_models.ResetApiKeyRequest,
    ) -> main_models.ResetApiKeyResponse:
        runtime = RuntimeOptions()
        return self.reset_api_key_with_options(request, runtime)

    async def reset_api_key_async(
        self,
        request: main_models.ResetApiKeyRequest,
    ) -> main_models.ResetApiKeyResponse:
        runtime = RuntimeOptions()
        return await self.reset_api_key_with_options_async(request, runtime)

    def reset_instance_keys_with_options(
        self,
        request: main_models.ResetInstanceKeysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetInstanceKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetInstanceKeys',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetInstanceKeysResponse(),
            self.call_api(params, req, runtime)
        )

    async def reset_instance_keys_with_options_async(
        self,
        request: main_models.ResetInstanceKeysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetInstanceKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetInstanceKeys',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetInstanceKeysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reset_instance_keys(
        self,
        request: main_models.ResetInstanceKeysRequest,
    ) -> main_models.ResetInstanceKeysResponse:
        runtime = RuntimeOptions()
        return self.reset_instance_keys_with_options(request, runtime)

    async def reset_instance_keys_async(
        self,
        request: main_models.ResetInstanceKeysRequest,
    ) -> main_models.ResetInstanceKeysResponse:
        runtime = RuntimeOptions()
        return await self.reset_instance_keys_with_options_async(request, runtime)

    def reset_instance_password_with_options(
        self,
        request: main_models.ResetInstancePasswordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetInstancePasswordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.dashboard_password):
            query['DashboardPassword'] = request.dashboard_password
        if not DaraCore.is_null(request.database_password):
            query['DatabasePassword'] = request.database_password
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetInstancePassword',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetInstancePasswordResponse(),
            self.call_api(params, req, runtime)
        )

    async def reset_instance_password_with_options_async(
        self,
        request: main_models.ResetInstancePasswordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResetInstancePasswordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.dashboard_password):
            query['DashboardPassword'] = request.dashboard_password
        if not DaraCore.is_null(request.database_password):
            query['DatabasePassword'] = request.database_password
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResetInstancePassword',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetInstancePasswordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reset_instance_password(
        self,
        request: main_models.ResetInstancePasswordRequest,
    ) -> main_models.ResetInstancePasswordResponse:
        runtime = RuntimeOptions()
        return self.reset_instance_password_with_options(request, runtime)

    async def reset_instance_password_async(
        self,
        request: main_models.ResetInstancePasswordRequest,
    ) -> main_models.ResetInstancePasswordResponse:
        runtime = RuntimeOptions()
        return await self.reset_instance_password_with_options_async(request, runtime)

    def restart_instance_with_options(
        self,
        request: main_models.RestartInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RestartInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def restart_instance_with_options_async(
        self,
        request: main_models.RestartInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RestartInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def restart_instance(
        self,
        request: main_models.RestartInstanceRequest,
    ) -> main_models.RestartInstanceResponse:
        runtime = RuntimeOptions()
        return self.restart_instance_with_options(request, runtime)

    async def restart_instance_async(
        self,
        request: main_models.RestartInstanceRequest,
    ) -> main_models.RestartInstanceResponse:
        runtime = RuntimeOptions()
        return await self.restart_instance_with_options_async(request, runtime)

    def retry_failed_context_database_sync_run_with_options(
        self,
        request: main_models.RetryFailedContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RetryFailedContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RetryFailedContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryFailedContextDatabaseSyncRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def retry_failed_context_database_sync_run_with_options_async(
        self,
        request: main_models.RetryFailedContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RetryFailedContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RetryFailedContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryFailedContextDatabaseSyncRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def retry_failed_context_database_sync_run(
        self,
        request: main_models.RetryFailedContextDatabaseSyncRunRequest,
    ) -> main_models.RetryFailedContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return self.retry_failed_context_database_sync_run_with_options(request, runtime)

    async def retry_failed_context_database_sync_run_async(
        self,
        request: main_models.RetryFailedContextDatabaseSyncRunRequest,
    ) -> main_models.RetryFailedContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return await self.retry_failed_context_database_sync_run_with_options_async(request, runtime)

    def revoke_context_database_api_key_with_options(
        self,
        request: main_models.RevokeContextDatabaseApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RevokeContextDatabaseApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key_id):
            query['KeyId'] = request.key_id
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RevokeContextDatabaseApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RevokeContextDatabaseApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def revoke_context_database_api_key_with_options_async(
        self,
        request: main_models.RevokeContextDatabaseApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RevokeContextDatabaseApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key_id):
            query['KeyId'] = request.key_id
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RevokeContextDatabaseApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RevokeContextDatabaseApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def revoke_context_database_api_key(
        self,
        request: main_models.RevokeContextDatabaseApiKeyRequest,
    ) -> main_models.RevokeContextDatabaseApiKeyResponse:
        runtime = RuntimeOptions()
        return self.revoke_context_database_api_key_with_options(request, runtime)

    async def revoke_context_database_api_key_async(
        self,
        request: main_models.RevokeContextDatabaseApiKeyRequest,
    ) -> main_models.RevokeContextDatabaseApiKeyResponse:
        runtime = RuntimeOptions()
        return await self.revoke_context_database_api_key_with_options_async(request, runtime)

    def start_context_database_sync_run_with_options(
        self,
        request: main_models.StartContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.dry_run):
            query['DryRun'] = request.dry_run
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartContextDatabaseSyncRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_context_database_sync_run_with_options_async(
        self,
        request: main_models.StartContextDatabaseSyncRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartContextDatabaseSyncRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.dry_run):
            query['DryRun'] = request.dry_run
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartContextDatabaseSyncRun',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartContextDatabaseSyncRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_context_database_sync_run(
        self,
        request: main_models.StartContextDatabaseSyncRunRequest,
    ) -> main_models.StartContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return self.start_context_database_sync_run_with_options(request, runtime)

    async def start_context_database_sync_run_async(
        self,
        request: main_models.StartContextDatabaseSyncRunRequest,
    ) -> main_models.StartContextDatabaseSyncRunResponse:
        runtime = RuntimeOptions()
        return await self.start_context_database_sync_run_with_options_async(request, runtime)

    def start_context_database_sync_source_discovery_with_options(
        self,
        request: main_models.StartContextDatabaseSyncSourceDiscoveryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartContextDatabaseSyncSourceDiscoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.discovery_scope):
            query['DiscoveryScope'] = request.discovery_scope
        if not DaraCore.is_null(request.parent_key):
            query['ParentKey'] = request.parent_key
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartContextDatabaseSyncSourceDiscovery',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartContextDatabaseSyncSourceDiscoveryResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_context_database_sync_source_discovery_with_options_async(
        self,
        request: main_models.StartContextDatabaseSyncSourceDiscoveryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartContextDatabaseSyncSourceDiscoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.discovery_scope):
            query['DiscoveryScope'] = request.discovery_scope
        if not DaraCore.is_null(request.parent_key):
            query['ParentKey'] = request.parent_key
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartContextDatabaseSyncSourceDiscovery',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartContextDatabaseSyncSourceDiscoveryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_context_database_sync_source_discovery(
        self,
        request: main_models.StartContextDatabaseSyncSourceDiscoveryRequest,
    ) -> main_models.StartContextDatabaseSyncSourceDiscoveryResponse:
        runtime = RuntimeOptions()
        return self.start_context_database_sync_source_discovery_with_options(request, runtime)

    async def start_context_database_sync_source_discovery_async(
        self,
        request: main_models.StartContextDatabaseSyncSourceDiscoveryRequest,
    ) -> main_models.StartContextDatabaseSyncSourceDiscoveryResponse:
        runtime = RuntimeOptions()
        return await self.start_context_database_sync_source_discovery_with_options_async(request, runtime)

    def start_instance_with_options(
        self,
        request: main_models.StartInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_instance_with_options_async(
        self,
        request: main_models.StartInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_instance(
        self,
        request: main_models.StartInstanceRequest,
    ) -> main_models.StartInstanceResponse:
        runtime = RuntimeOptions()
        return self.start_instance_with_options(request, runtime)

    async def start_instance_async(
        self,
        request: main_models.StartInstanceRequest,
    ) -> main_models.StartInstanceResponse:
        runtime = RuntimeOptions()
        return await self.start_instance_with_options_async(request, runtime)

    def stop_instance_with_options(
        self,
        request: main_models.StopInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_instance_with_options_async(
        self,
        request: main_models.StopInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.branch_name):
            query['BranchName'] = request.branch_name
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.instance_name):
            query['InstanceName'] = request.instance_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopInstance',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_instance(
        self,
        request: main_models.StopInstanceRequest,
    ) -> main_models.StopInstanceResponse:
        runtime = RuntimeOptions()
        return self.stop_instance_with_options(request, runtime)

    async def stop_instance_async(
        self,
        request: main_models.StopInstanceRequest,
    ) -> main_models.StopInstanceResponse:
        runtime = RuntimeOptions()
        return await self.stop_instance_with_options_async(request, runtime)

    def update_api_key_quota_with_options(
        self,
        tmp_req: main_models.UpdateApiKeyQuotaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateApiKeyQuotaResponse:
        tmp_req.validate()
        request = main_models.UpdateApiKeyQuotaShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.keys):
            request.keys_shrink = Utils.array_to_string_with_specified_style(tmp_req.keys, 'Keys', 'json')
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.keys_shrink):
            query['Keys'] = request.keys_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateApiKeyQuota',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateApiKeyQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_api_key_quota_with_options_async(
        self,
        tmp_req: main_models.UpdateApiKeyQuotaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateApiKeyQuotaResponse:
        tmp_req.validate()
        request = main_models.UpdateApiKeyQuotaShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.keys):
            request.keys_shrink = Utils.array_to_string_with_specified_style(tmp_req.keys, 'Keys', 'json')
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.keys_shrink):
            query['Keys'] = request.keys_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateApiKeyQuota',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateApiKeyQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_api_key_quota(
        self,
        request: main_models.UpdateApiKeyQuotaRequest,
    ) -> main_models.UpdateApiKeyQuotaResponse:
        runtime = RuntimeOptions()
        return self.update_api_key_quota_with_options(request, runtime)

    async def update_api_key_quota_async(
        self,
        request: main_models.UpdateApiKeyQuotaRequest,
    ) -> main_models.UpdateApiKeyQuotaResponse:
        runtime = RuntimeOptions()
        return await self.update_api_key_quota_with_options_async(request, runtime)

    def update_context_database_api_key_with_options(
        self,
        request: main_models.UpdateContextDatabaseApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.key_id):
            query['KeyId'] = request.key_id
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_api_key_with_options_async(
        self,
        request: main_models.UpdateContextDatabaseApiKeyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseApiKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.key_id):
            query['KeyId'] = request.key_id
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseApiKey',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_api_key(
        self,
        request: main_models.UpdateContextDatabaseApiKeyRequest,
    ) -> main_models.UpdateContextDatabaseApiKeyResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_api_key_with_options(request, runtime)

    async def update_context_database_api_key_async(
        self,
        request: main_models.UpdateContextDatabaseApiKeyRequest,
    ) -> main_models.UpdateContextDatabaseApiKeyResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_api_key_with_options_async(request, runtime)

    def update_context_database_member_with_options(
        self,
        request: main_models.UpdateContextDatabaseMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseMemberResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_member_with_options_async(
        self,
        request: main_models.UpdateContextDatabaseMemberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_id):
            query['MemberId'] = request.member_id
        if not DaraCore.is_null(request.role):
            query['Role'] = request.role
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseMember',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseMemberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_member(
        self,
        request: main_models.UpdateContextDatabaseMemberRequest,
    ) -> main_models.UpdateContextDatabaseMemberResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_member_with_options(request, runtime)

    async def update_context_database_member_async(
        self,
        request: main_models.UpdateContextDatabaseMemberRequest,
    ) -> main_models.UpdateContextDatabaseMemberResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_member_with_options_async(request, runtime)

    def update_context_database_sync_connection_with_options(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncConnectionResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncConnectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.egress_allowlist):
            request.egress_allowlist_shrink = Utils.array_to_string_with_specified_style(tmp_req.egress_allowlist, 'EgressAllowlist', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.display_name):
            query['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.egress_allowlist_shrink):
            query['EgressAllowlist'] = request.egress_allowlist_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_sync_connection_with_options_async(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncConnectionResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncConnectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.egress_allowlist):
            request.egress_allowlist_shrink = Utils.array_to_string_with_specified_style(tmp_req.egress_allowlist, 'EgressAllowlist', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.display_name):
            query['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.egress_allowlist_shrink):
            query['EgressAllowlist'] = request.egress_allowlist_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_sync_connection(
        self,
        request: main_models.UpdateContextDatabaseSyncConnectionRequest,
    ) -> main_models.UpdateContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_sync_connection_with_options(request, runtime)

    async def update_context_database_sync_connection_async(
        self,
        request: main_models.UpdateContextDatabaseSyncConnectionRequest,
    ) -> main_models.UpdateContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_sync_connection_with_options_async(request, runtime)

    def update_context_database_sync_connection_credential_with_options(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncConnectionCredentialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncConnectionCredentialResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncConnectionCredentialShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.credentials):
            request.credentials_shrink = Utils.array_to_string_with_specified_style(tmp_req.credentials, 'Credentials', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.credentials_shrink):
            query['Credentials'] = request.credentials_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncConnectionCredential',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncConnectionCredentialResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_sync_connection_credential_with_options_async(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncConnectionCredentialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncConnectionCredentialResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncConnectionCredentialShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.credentials):
            request.credentials_shrink = Utils.array_to_string_with_specified_style(tmp_req.credentials, 'Credentials', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.credentials_shrink):
            query['Credentials'] = request.credentials_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncConnectionCredential',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncConnectionCredentialResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_sync_connection_credential(
        self,
        request: main_models.UpdateContextDatabaseSyncConnectionCredentialRequest,
    ) -> main_models.UpdateContextDatabaseSyncConnectionCredentialResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_sync_connection_credential_with_options(request, runtime)

    async def update_context_database_sync_connection_credential_async(
        self,
        request: main_models.UpdateContextDatabaseSyncConnectionCredentialRequest,
    ) -> main_models.UpdateContextDatabaseSyncConnectionCredentialResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_sync_connection_credential_with_options_async(request, runtime)

    def update_context_database_sync_job_with_options(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncJobResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.custom_metadata_mapping):
            request.custom_metadata_mapping_shrink = Utils.array_to_string_with_specified_style(tmp_req.custom_metadata_mapping, 'CustomMetadataMapping', 'json')
        if not DaraCore.is_null(tmp_req.filters):
            request.filters_shrink = Utils.array_to_string_with_specified_style(tmp_req.filters, 'Filters', 'json')
        if not DaraCore.is_null(tmp_req.job_config):
            request.job_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_config, 'JobConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.custom_metadata_mapping_shrink):
            query['CustomMetadataMapping'] = request.custom_metadata_mapping_shrink
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.filters_shrink):
            query['Filters'] = request.filters_shrink
        if not DaraCore.is_null(request.job_config_shrink):
            query['JobConfig'] = request.job_config_shrink
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.target_knowledge_base_id):
            query['TargetKnowledgeBaseId'] = request.target_knowledge_base_id
        if not DaraCore.is_null(request.target_knowledge_base_name):
            query['TargetKnowledgeBaseName'] = request.target_knowledge_base_name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_sync_job_with_options_async(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncJobResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.custom_metadata_mapping):
            request.custom_metadata_mapping_shrink = Utils.array_to_string_with_specified_style(tmp_req.custom_metadata_mapping, 'CustomMetadataMapping', 'json')
        if not DaraCore.is_null(tmp_req.filters):
            request.filters_shrink = Utils.array_to_string_with_specified_style(tmp_req.filters, 'Filters', 'json')
        if not DaraCore.is_null(tmp_req.job_config):
            request.job_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_config, 'JobConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.custom_metadata_mapping_shrink):
            query['CustomMetadataMapping'] = request.custom_metadata_mapping_shrink
        if not DaraCore.is_null(request.enabled):
            query['Enabled'] = request.enabled
        if not DaraCore.is_null(request.filters_shrink):
            query['Filters'] = request.filters_shrink
        if not DaraCore.is_null(request.job_config_shrink):
            query['JobConfig'] = request.job_config_shrink
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.target_knowledge_base_id):
            query['TargetKnowledgeBaseId'] = request.target_knowledge_base_id
        if not DaraCore.is_null(request.target_knowledge_base_name):
            query['TargetKnowledgeBaseName'] = request.target_knowledge_base_name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncJob',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_sync_job(
        self,
        request: main_models.UpdateContextDatabaseSyncJobRequest,
    ) -> main_models.UpdateContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_sync_job_with_options(request, runtime)

    async def update_context_database_sync_job_async(
        self,
        request: main_models.UpdateContextDatabaseSyncJobRequest,
    ) -> main_models.UpdateContextDatabaseSyncJobResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_sync_job_with_options_async(request, runtime)

    def update_context_database_sync_job_schedule_with_options(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncJobScheduleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncJobScheduleResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncJobScheduleShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.daily_times):
            request.daily_times_shrink = Utils.array_to_string_with_specified_style(tmp_req.daily_times, 'DailyTimes', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.daily_times_shrink):
            query['DailyTimes'] = request.daily_times_shrink
        if not DaraCore.is_null(request.interval_minutes):
            query['IntervalMinutes'] = request.interval_minutes
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.missed_policy):
            query['MissedPolicy'] = request.missed_policy
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncJobSchedule',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncJobScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_sync_job_schedule_with_options_async(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncJobScheduleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncJobScheduleResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncJobScheduleShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.daily_times):
            request.daily_times_shrink = Utils.array_to_string_with_specified_style(tmp_req.daily_times, 'DailyTimes', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.daily_times_shrink):
            query['DailyTimes'] = request.daily_times_shrink
        if not DaraCore.is_null(request.interval_minutes):
            query['IntervalMinutes'] = request.interval_minutes
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.missed_policy):
            query['MissedPolicy'] = request.missed_policy
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncJobSchedule',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncJobScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_sync_job_schedule(
        self,
        request: main_models.UpdateContextDatabaseSyncJobScheduleRequest,
    ) -> main_models.UpdateContextDatabaseSyncJobScheduleResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_sync_job_schedule_with_options(request, runtime)

    async def update_context_database_sync_job_schedule_async(
        self,
        request: main_models.UpdateContextDatabaseSyncJobScheduleRequest,
    ) -> main_models.UpdateContextDatabaseSyncJobScheduleResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_sync_job_schedule_with_options_async(request, runtime)

    def update_context_database_sync_source_with_options(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncSourceResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncSourceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_config):
            request.source_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_config, 'SourceConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.source_config_shrink):
            query['SourceConfig'] = request.source_config_shrink
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_sync_source_with_options_async(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncSourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncSourceResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncSourceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.source_config):
            request.source_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.source_config, 'SourceConfig', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.source_config_shrink):
            query['SourceConfig'] = request.source_config_shrink
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncSource',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_sync_source(
        self,
        request: main_models.UpdateContextDatabaseSyncSourceRequest,
    ) -> main_models.UpdateContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_sync_source_with_options(request, runtime)

    async def update_context_database_sync_source_async(
        self,
        request: main_models.UpdateContextDatabaseSyncSourceRequest,
    ) -> main_models.UpdateContextDatabaseSyncSourceResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_sync_source_with_options_async(request, runtime)

    def update_context_database_sync_source_selection_with_options(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncSourceSelectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncSourceSelectionResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncSourceSelectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.selected_node_keys):
            request.selected_node_keys_shrink = Utils.array_to_string_with_specified_style(tmp_req.selected_node_keys, 'SelectedNodeKeys', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.selected_node_keys_shrink):
            query['SelectedNodeKeys'] = request.selected_node_keys_shrink
        if not DaraCore.is_null(request.selection_policy):
            query['SelectionPolicy'] = request.selection_policy
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncSourceSelection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncSourceSelectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_sync_source_selection_with_options_async(
        self,
        tmp_req: main_models.UpdateContextDatabaseSyncSourceSelectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseSyncSourceSelectionResponse:
        tmp_req.validate()
        request = main_models.UpdateContextDatabaseSyncSourceSelectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.selected_node_keys):
            request.selected_node_keys_shrink = Utils.array_to_string_with_specified_style(tmp_req.selected_node_keys, 'SelectedNodeKeys', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.selected_node_keys_shrink):
            query['SelectedNodeKeys'] = request.selected_node_keys_shrink
        if not DaraCore.is_null(request.selection_policy):
            query['SelectionPolicy'] = request.selection_policy
        if not DaraCore.is_null(request.source_id):
            query['SourceId'] = request.source_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseSyncSourceSelection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseSyncSourceSelectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_sync_source_selection(
        self,
        request: main_models.UpdateContextDatabaseSyncSourceSelectionRequest,
    ) -> main_models.UpdateContextDatabaseSyncSourceSelectionResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_sync_source_selection_with_options(request, runtime)

    async def update_context_database_sync_source_selection_async(
        self,
        request: main_models.UpdateContextDatabaseSyncSourceSelectionRequest,
    ) -> main_models.UpdateContextDatabaseSyncSourceSelectionResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_sync_source_selection_with_options_async(request, runtime)

    def update_context_database_workspace_with_options(
        self,
        request: main_models.UpdateContextDatabaseWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_name):
            query['WorkspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseWorkspace',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_context_database_workspace_with_options_async(
        self,
        request: main_models.UpdateContextDatabaseWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextDatabaseWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_name):
            query['WorkspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextDatabaseWorkspace',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateContextDatabaseWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_context_database_workspace(
        self,
        request: main_models.UpdateContextDatabaseWorkspaceRequest,
    ) -> main_models.UpdateContextDatabaseWorkspaceResponse:
        runtime = RuntimeOptions()
        return self.update_context_database_workspace_with_options(request, runtime)

    async def update_context_database_workspace_async(
        self,
        request: main_models.UpdateContextDatabaseWorkspaceRequest,
    ) -> main_models.UpdateContextDatabaseWorkspaceResponse:
        runtime = RuntimeOptions()
        return await self.update_context_database_workspace_with_options_async(request, runtime)

    def update_custom_agent_with_options(
        self,
        tmp_req: main_models.UpdateCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCustomAgentResponse:
        tmp_req.validate()
        request = main_models.UpdateCustomAgentShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.skill_ids):
            request.skill_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.skill_ids, 'SkillIds', 'json')
        if not DaraCore.is_null(tmp_req.tools):
            request.tools_shrink = Utils.array_to_string_with_specified_style(tmp_req.tools, 'Tools', 'json')
        query = {}
        if not DaraCore.is_null(request.custom_agent_id):
            query['CustomAgentId'] = request.custom_agent_id
        if not DaraCore.is_null(request.enable_tools):
            query['EnableTools'] = request.enable_tools
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.skill_ids_shrink):
            query['SkillIds'] = request.skill_ids_shrink
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools_shrink):
            query['Tools'] = request.tools_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCustomAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_custom_agent_with_options_async(
        self,
        tmp_req: main_models.UpdateCustomAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCustomAgentResponse:
        tmp_req.validate()
        request = main_models.UpdateCustomAgentShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.skill_ids):
            request.skill_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.skill_ids, 'SkillIds', 'json')
        if not DaraCore.is_null(tmp_req.tools):
            request.tools_shrink = Utils.array_to_string_with_specified_style(tmp_req.tools, 'Tools', 'json')
        query = {}
        if not DaraCore.is_null(request.custom_agent_id):
            query['CustomAgentId'] = request.custom_agent_id
        if not DaraCore.is_null(request.enable_tools):
            query['EnableTools'] = request.enable_tools
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.skill_ids_shrink):
            query['SkillIds'] = request.skill_ids_shrink
        if not DaraCore.is_null(request.system_prompt):
            query['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools_shrink):
            query['Tools'] = request.tools_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCustomAgent',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCustomAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_custom_agent(
        self,
        request: main_models.UpdateCustomAgentRequest,
    ) -> main_models.UpdateCustomAgentResponse:
        runtime = RuntimeOptions()
        return self.update_custom_agent_with_options(request, runtime)

    async def update_custom_agent_async(
        self,
        request: main_models.UpdateCustomAgentRequest,
    ) -> main_models.UpdateCustomAgentResponse:
        runtime = RuntimeOptions()
        return await self.update_custom_agent_with_options_async(request, runtime)

    def update_moquota_alert_threshold_with_options(
        self,
        tmp_req: main_models.UpdateMOQuotaAlertThresholdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMOQuotaAlertThresholdResponse:
        tmp_req.validate()
        request = main_models.UpdateMOQuotaAlertThresholdShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.apikey):
            request.apikey_shrink = Utils.array_to_string_with_specified_style(tmp_req.apikey, 'Apikey', 'json')
        query = {}
        if not DaraCore.is_null(request.apikey_shrink):
            query['Apikey'] = request.apikey_shrink
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMOQuotaAlertThreshold',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMOQuotaAlertThresholdResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_moquota_alert_threshold_with_options_async(
        self,
        tmp_req: main_models.UpdateMOQuotaAlertThresholdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMOQuotaAlertThresholdResponse:
        tmp_req.validate()
        request = main_models.UpdateMOQuotaAlertThresholdShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.apikey):
            request.apikey_shrink = Utils.array_to_string_with_specified_style(tmp_req.apikey, 'Apikey', 'json')
        query = {}
        if not DaraCore.is_null(request.apikey_shrink):
            query['Apikey'] = request.apikey_shrink
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMOQuotaAlertThreshold',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMOQuotaAlertThresholdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_moquota_alert_threshold(
        self,
        request: main_models.UpdateMOQuotaAlertThresholdRequest,
    ) -> main_models.UpdateMOQuotaAlertThresholdResponse:
        runtime = RuntimeOptions()
        return self.update_moquota_alert_threshold_with_options(request, runtime)

    async def update_moquota_alert_threshold_async(
        self,
        request: main_models.UpdateMOQuotaAlertThresholdRequest,
    ) -> main_models.UpdateMOQuotaAlertThresholdResponse:
        runtime = RuntimeOptions()
        return await self.update_moquota_alert_threshold_with_options_async(request, runtime)

    def update_skill_with_options(
        self,
        tmp_req: main_models.UpdateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSkillResponse:
        tmp_req.validate()
        request = main_models.UpdateSkillShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.content):
            request.content_shrink = Utils.array_to_string_with_specified_style(tmp_req.content, 'Content', 'json')
        if not DaraCore.is_null(tmp_req.dbtypes):
            request.dbtypes_shrink = Utils.array_to_string_with_specified_style(tmp_req.dbtypes, 'Dbtypes', 'json')
        query = {}
        if not DaraCore.is_null(request.content_shrink):
            query['Content'] = request.content_shrink
        if not DaraCore.is_null(request.dbtypes_shrink):
            query['Dbtypes'] = request.dbtypes_shrink
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.skill_id):
            query['SkillId'] = request.skill_id
        if not DaraCore.is_null(request.update_note):
            query['UpdateNote'] = request.update_note
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.upload_token):
            query['UploadToken'] = request.upload_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_skill_with_options_async(
        self,
        tmp_req: main_models.UpdateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSkillResponse:
        tmp_req.validate()
        request = main_models.UpdateSkillShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.content):
            request.content_shrink = Utils.array_to_string_with_specified_style(tmp_req.content, 'Content', 'json')
        if not DaraCore.is_null(tmp_req.dbtypes):
            request.dbtypes_shrink = Utils.array_to_string_with_specified_style(tmp_req.dbtypes, 'Dbtypes', 'json')
        query = {}
        if not DaraCore.is_null(request.content_shrink):
            query['Content'] = request.content_shrink
        if not DaraCore.is_null(request.dbtypes_shrink):
            query['Dbtypes'] = request.dbtypes_shrink
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.skill_id):
            query['SkillId'] = request.skill_id
        if not DaraCore.is_null(request.update_note):
            query['UpdateNote'] = request.update_note
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.upload_token):
            query['UploadToken'] = request.upload_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSkill',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_skill(
        self,
        request: main_models.UpdateSkillRequest,
    ) -> main_models.UpdateSkillResponse:
        runtime = RuntimeOptions()
        return self.update_skill_with_options(request, runtime)

    async def update_skill_async(
        self,
        request: main_models.UpdateSkillRequest,
    ) -> main_models.UpdateSkillResponse:
        runtime = RuntimeOptions()
        return await self.update_skill_with_options_async(request, runtime)

    def verify_context_database_sync_connection_with_options(
        self,
        request: main_models.VerifyContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyContextDatabaseSyncConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyContextDatabaseSyncConnectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def verify_context_database_sync_connection_with_options_async(
        self,
        request: main_models.VerifyContextDatabaseSyncConnectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyContextDatabaseSyncConnectionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.connection_id):
            query['ConnectionId'] = request.connection_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyContextDatabaseSyncConnection',
            version = '2025-05-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyContextDatabaseSyncConnectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def verify_context_database_sync_connection(
        self,
        request: main_models.VerifyContextDatabaseSyncConnectionRequest,
    ) -> main_models.VerifyContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return self.verify_context_database_sync_connection_with_options(request, runtime)

    async def verify_context_database_sync_connection_async(
        self,
        request: main_models.VerifyContextDatabaseSyncConnectionRequest,
    ) -> main_models.VerifyContextDatabaseSyncConnectionResponse:
        runtime = RuntimeOptions()
        return await self.verify_context_database_sync_connection_with_options_async(request, runtime)
