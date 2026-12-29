# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_agentloop20260520 import models as main_models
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
        self._product_id = 'AgentLoop'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('agentloop', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_audit_conversion_source_with_options(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.AddAuditConversionSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddAuditConversionSourceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'AddAuditConversionSource',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/audit/sources/{DaraURL.percent_encode(type)}/{DaraURL.percent_encode(instance_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'none'
        )
        return DaraCore.from_map(
            main_models.AddAuditConversionSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_audit_conversion_source_with_options_async(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.AddAuditConversionSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddAuditConversionSourceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'AddAuditConversionSource',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/audit/sources/{DaraURL.percent_encode(type)}/{DaraURL.percent_encode(instance_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'none'
        )
        return DaraCore.from_map(
            main_models.AddAuditConversionSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_audit_conversion_source(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.AddAuditConversionSourceRequest,
    ) -> main_models.AddAuditConversionSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_audit_conversion_source_with_options(agent_space, type, instance_id, request, headers, runtime)

    async def add_audit_conversion_source_async(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.AddAuditConversionSourceRequest,
    ) -> main_models.AddAuditConversionSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_audit_conversion_source_with_options_async(agent_space, type, instance_id, request, headers, runtime)

    def add_dataset_data_with_options(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.AddDatasetDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddDatasetDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.data_array):
            body['dataArray'] = request.data_array
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddDatasetData',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/rows',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDatasetDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_dataset_data_with_options_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.AddDatasetDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddDatasetDataResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.data_array):
            body['dataArray'] = request.data_array
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddDatasetData',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/rows',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDatasetDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_dataset_data(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.AddDatasetDataRequest,
    ) -> main_models.AddDatasetDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_dataset_data_with_options(agent_space, dataset_name, request, headers, runtime)

    async def add_dataset_data_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.AddDatasetDataRequest,
    ) -> main_models.AddDatasetDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_dataset_data_with_options_async(agent_space, dataset_name, request, headers, runtime)

    def cancel_pipeline_run_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.CancelPipelineRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelPipelineRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CancelPipelineRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/runs/{DaraURL.percent_encode(run_id)}/cancel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelPipelineRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_pipeline_run_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.CancelPipelineRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelPipelineRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CancelPipelineRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/runs/{DaraURL.percent_encode(run_id)}/cancel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelPipelineRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_pipeline_run(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.CancelPipelineRunRequest,
    ) -> main_models.CancelPipelineRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.cancel_pipeline_run_with_options(agent_space, pipeline_name, run_id, request, headers, runtime)

    async def cancel_pipeline_run_async(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.CancelPipelineRunRequest,
    ) -> main_models.CancelPipelineRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.cancel_pipeline_run_with_options_async(agent_space, pipeline_name, run_id, request, headers, runtime)

    def create_agent_space_with_options(
        self,
        request: main_models.CreateAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentSpaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.agent_space):
            body['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.cms_workspace):
            body['cmsWorkspace'] = request.cms_workspace
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.mse_namespace_id):
            body['mseNamespaceId'] = request.mse_namespace_id
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.trajectory_embedding_enabled):
            body['trajectoryEmbeddingEnabled'] = request.trajectory_embedding_enabled
        if not DaraCore.is_null(request.trajectory_store_enabled):
            body['trajectoryStoreEnabled'] = request.trajectory_store_enabled
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAgentSpaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_agent_space_with_options_async(
        self,
        request: main_models.CreateAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentSpaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.agent_space):
            body['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.cms_workspace):
            body['cmsWorkspace'] = request.cms_workspace
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.mse_namespace_id):
            body['mseNamespaceId'] = request.mse_namespace_id
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.trajectory_embedding_enabled):
            body['trajectoryEmbeddingEnabled'] = request.trajectory_embedding_enabled
        if not DaraCore.is_null(request.trajectory_store_enabled):
            body['trajectoryStoreEnabled'] = request.trajectory_store_enabled
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAgentSpaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_agent_space(
        self,
        request: main_models.CreateAgentSpaceRequest,
    ) -> main_models.CreateAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_agent_space_with_options(request, headers, runtime)

    async def create_agent_space_async(
        self,
        request: main_models.CreateAgentSpaceRequest,
    ) -> main_models.CreateAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_agent_space_with_options_async(request, headers, runtime)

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
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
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
            version = '2026-05-20',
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
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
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
            version = '2026-05-20',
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
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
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
            version = '2026-05-20',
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
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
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
            version = '2026-05-20',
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

    def create_context_store_with_options(
        self,
        agent_space: str,
        request: main_models.CreateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_store_name):
            body['contextStoreName'] = request.context_store_name
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStore',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore',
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
        agent_space: str,
        request: main_models.CreateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_store_name):
            body['contextStoreName'] = request.context_store_name
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStore',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore',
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
        agent_space: str,
        request: main_models.CreateContextStoreRequest,
    ) -> main_models.CreateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_context_store_with_options(agent_space, request, headers, runtime)

    async def create_context_store_async(
        self,
        agent_space: str,
        request: main_models.CreateContextStoreRequest,
    ) -> main_models.CreateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_context_store_with_options_async(agent_space, request, headers, runtime)

    def create_context_store_apikey_with_options(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStoreAPIKey',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateContextStoreAPIKey',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_context_store_apikey_with_options(agent_space, context_store_name, request, headers, runtime)

    async def create_context_store_apikey_async(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.CreateContextStoreAPIKeyRequest,
    ) -> main_models.CreateContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_context_store_apikey_with_options_async(agent_space, context_store_name, request, headers, runtime)

    def create_dataset_with_options(
        self,
        agent_space: str,
        request: main_models.CreateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDatasetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.dataset_name):
            body['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.schema):
            body['schema'] = request.schema
        if not DaraCore.is_null(request.ttl_days):
            body['ttlDays'] = request.ttl_days
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDataset',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset',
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
        agent_space: str,
        request: main_models.CreateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDatasetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.dataset_name):
            body['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.schema):
            body['schema'] = request.schema
        if not DaraCore.is_null(request.ttl_days):
            body['ttlDays'] = request.ttl_days
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDataset',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset',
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
        agent_space: str,
        request: main_models.CreateDatasetRequest,
    ) -> main_models.CreateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_dataset_with_options(agent_space, request, headers, runtime)

    async def create_dataset_async(
        self,
        agent_space: str,
        request: main_models.CreateDatasetRequest,
    ) -> main_models.CreateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_dataset_with_options_async(agent_space, request, headers, runtime)

    def create_dataset_version_with_options(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.CreateDatasetVersionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDatasetVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDatasetVersion',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/version',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDatasetVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_dataset_version_with_options_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.CreateDatasetVersionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDatasetVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDatasetVersion',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/version',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDatasetVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_dataset_version(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.CreateDatasetVersionRequest,
    ) -> main_models.CreateDatasetVersionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_dataset_version_with_options(agent_space, dataset_name, request, headers, runtime)

    async def create_dataset_version_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.CreateDatasetVersionRequest,
    ) -> main_models.CreateDatasetVersionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_dataset_version_with_options_async(agent_space, dataset_name, request, headers, runtime)

    def create_evaluation_task_with_options(
        self,
        agent_space: str,
        request: main_models.CreateEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEvaluationTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.channel):
            body['channel'] = request.channel
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.data_filter):
            body['dataFilter'] = request.data_filter
        if not DaraCore.is_null(request.data_type):
            body['dataType'] = request.data_type
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.run_strategies):
            body['runStrategies'] = request.run_strategies
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.task_mode):
            body['taskMode'] = request.task_mode
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEvaluationTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_evaluation_task_with_options_async(
        self,
        agent_space: str,
        request: main_models.CreateEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEvaluationTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.channel):
            body['channel'] = request.channel
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.data_filter):
            body['dataFilter'] = request.data_filter
        if not DaraCore.is_null(request.data_type):
            body['dataType'] = request.data_type
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.run_strategies):
            body['runStrategies'] = request.run_strategies
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.task_mode):
            body['taskMode'] = request.task_mode
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEvaluationTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_evaluation_task(
        self,
        agent_space: str,
        request: main_models.CreateEvaluationTaskRequest,
    ) -> main_models.CreateEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_evaluation_task_with_options(agent_space, request, headers, runtime)

    async def create_evaluation_task_async(
        self,
        agent_space: str,
        request: main_models.CreateEvaluationTaskRequest,
    ) -> main_models.CreateEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_evaluation_task_with_options_async(agent_space, request, headers, runtime)

    def create_evaluator_with_options(
        self,
        agent_space: str,
        request: main_models.CreateEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.annotations):
            body['annotations'] = request.annotations
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.metric_name):
            body['metricName'] = request.metric_name
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.properties):
            body['properties'] = request.properties
        if not DaraCore.is_null(request.skills):
            body['skills'] = request.skills
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.version_description):
            body['versionDescription'] = request.version_description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEvaluatorResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_evaluator_with_options_async(
        self,
        agent_space: str,
        request: main_models.CreateEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.annotations):
            body['annotations'] = request.annotations
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.metric_name):
            body['metricName'] = request.metric_name
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.properties):
            body['properties'] = request.properties
        if not DaraCore.is_null(request.skills):
            body['skills'] = request.skills
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.version_description):
            body['versionDescription'] = request.version_description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEvaluatorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_evaluator(
        self,
        agent_space: str,
        request: main_models.CreateEvaluatorRequest,
    ) -> main_models.CreateEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_evaluator_with_options(agent_space, request, headers, runtime)

    async def create_evaluator_async(
        self,
        agent_space: str,
        request: main_models.CreateEvaluatorRequest,
    ) -> main_models.CreateEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_evaluator_with_options_async(agent_space, request, headers, runtime)

    def create_evaluator_skill_with_options(
        self,
        name: str,
        request: main_models.CreateEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.evaluator_version):
            body['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        if not DaraCore.is_null(request.skill_name):
            body['skillName'] = request.skill_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEvaluatorSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_evaluator_skill_with_options_async(
        self,
        name: str,
        request: main_models.CreateEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.evaluator_version):
            body['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        if not DaraCore.is_null(request.skill_name):
            body['skillName'] = request.skill_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateEvaluatorSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_evaluator_skill(
        self,
        name: str,
        request: main_models.CreateEvaluatorSkillRequest,
    ) -> main_models.CreateEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_evaluator_skill_with_options(name, request, headers, runtime)

    async def create_evaluator_skill_async(
        self,
        name: str,
        request: main_models.CreateEvaluatorSkillRequest,
    ) -> main_models.CreateEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_evaluator_skill_with_options_async(name, request, headers, runtime)

    def create_experiment_plan_with_options(
        self,
        agent_space: str,
        request: main_models.CreateExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateExperimentPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.dataset_id):
            body['datasetId'] = request.dataset_id
        if not DaraCore.is_null(request.dataset_version):
            body['datasetVersion'] = request.dataset_version
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.experiment_type):
            body['experimentType'] = request.experiment_type
        if not DaraCore.is_null(request.experiments):
            body['experiments'] = request.experiments
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.plan_name):
            body['planName'] = request.plan_name
        if not DaraCore.is_null(request.query_sql):
            body['querySql'] = request.query_sql
        if not DaraCore.is_null(request.selected_item_ids):
            body['selectedItemIds'] = request.selected_item_ids
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExperimentPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_experiment_plan_with_options_async(
        self,
        agent_space: str,
        request: main_models.CreateExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateExperimentPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.dataset_id):
            body['datasetId'] = request.dataset_id
        if not DaraCore.is_null(request.dataset_version):
            body['datasetVersion'] = request.dataset_version
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.experiment_type):
            body['experimentType'] = request.experiment_type
        if not DaraCore.is_null(request.experiments):
            body['experiments'] = request.experiments
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.plan_name):
            body['planName'] = request.plan_name
        if not DaraCore.is_null(request.query_sql):
            body['querySql'] = request.query_sql
        if not DaraCore.is_null(request.selected_item_ids):
            body['selectedItemIds'] = request.selected_item_ids
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExperimentPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_experiment_plan(
        self,
        agent_space: str,
        request: main_models.CreateExperimentPlanRequest,
    ) -> main_models.CreateExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_experiment_plan_with_options(agent_space, request, headers, runtime)

    async def create_experiment_plan_async(
        self,
        agent_space: str,
        request: main_models.CreateExperimentPlanRequest,
    ) -> main_models.CreateExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_experiment_plan_with_options_async(agent_space, request, headers, runtime)

    def create_experiment_run_with_options(
        self,
        agent_space: str,
        request: main_models.CreateExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateExperimentRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.completed_at):
            body['completedAt'] = request.completed_at
        if not DaraCore.is_null(request.completed_tasks):
            body['completedTasks'] = request.completed_tasks
        if not DaraCore.is_null(request.executed_at):
            body['executedAt'] = request.executed_at
        if not DaraCore.is_null(request.experiment_plan_id):
            body['experimentPlanId'] = request.experiment_plan_id
        if not DaraCore.is_null(request.failed_tasks):
            body['failedTasks'] = request.failed_tasks
        if not DaraCore.is_null(request.offline_experiments):
            body['offlineExperiments'] = request.offline_experiments
        if not DaraCore.is_null(request.record_name):
            body['recordName'] = request.record_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.total_tasks):
            body['totalTasks'] = request.total_tasks
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/execute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExperimentRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_experiment_run_with_options_async(
        self,
        agent_space: str,
        request: main_models.CreateExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateExperimentRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.completed_at):
            body['completedAt'] = request.completed_at
        if not DaraCore.is_null(request.completed_tasks):
            body['completedTasks'] = request.completed_tasks
        if not DaraCore.is_null(request.executed_at):
            body['executedAt'] = request.executed_at
        if not DaraCore.is_null(request.experiment_plan_id):
            body['experimentPlanId'] = request.experiment_plan_id
        if not DaraCore.is_null(request.failed_tasks):
            body['failedTasks'] = request.failed_tasks
        if not DaraCore.is_null(request.offline_experiments):
            body['offlineExperiments'] = request.offline_experiments
        if not DaraCore.is_null(request.record_name):
            body['recordName'] = request.record_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.total_tasks):
            body['totalTasks'] = request.total_tasks
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/execute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExperimentRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_experiment_run(
        self,
        agent_space: str,
        request: main_models.CreateExperimentRunRequest,
    ) -> main_models.CreateExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_experiment_run_with_options(agent_space, request, headers, runtime)

    async def create_experiment_run_async(
        self,
        agent_space: str,
        request: main_models.CreateExperimentRunRequest,
    ) -> main_models.CreateExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_experiment_run_with_options_async(agent_space, request, headers, runtime)

    def create_gym_with_options(
        self,
        agent_space: str,
        request: main_models.CreateGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.gym_id):
            body['gymId'] = request.gym_id
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGymResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gym_with_options_async(
        self,
        agent_space: str,
        request: main_models.CreateGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.gym_id):
            body['gymId'] = request.gym_id
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGymResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gym(
        self,
        agent_space: str,
        request: main_models.CreateGymRequest,
    ) -> main_models.CreateGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_gym_with_options(agent_space, request, headers, runtime)

    async def create_gym_async(
        self,
        agent_space: str,
        request: main_models.CreateGymRequest,
    ) -> main_models.CreateGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_gym_with_options_async(agent_space, request, headers, runtime)

    def create_loopie_agent_with_options(
        self,
        request: main_models.CreateLoopieAgentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLoopieAgentResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLoopieAgent',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLoopieAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_loopie_agent_with_options_async(
        self,
        request: main_models.CreateLoopieAgentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLoopieAgentResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLoopieAgent',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLoopieAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_loopie_agent(
        self,
        request: main_models.CreateLoopieAgentRequest,
    ) -> main_models.CreateLoopieAgentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_loopie_agent_with_options(request, headers, runtime)

    async def create_loopie_agent_async(
        self,
        request: main_models.CreateLoopieAgentRequest,
    ) -> main_models.CreateLoopieAgentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_loopie_agent_with_options_async(request, headers, runtime)

    def create_loopie_artifact_upload_token_with_options(
        self,
        request: main_models.CreateLoopieArtifactUploadTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLoopieArtifactUploadTokenResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.artifact_path):
            body['artifactPath'] = request.artifact_path
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLoopieArtifactUploadToken',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/artifact/uploadToken',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLoopieArtifactUploadTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_loopie_artifact_upload_token_with_options_async(
        self,
        request: main_models.CreateLoopieArtifactUploadTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLoopieArtifactUploadTokenResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.artifact_path):
            body['artifactPath'] = request.artifact_path
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLoopieArtifactUploadToken',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/artifact/uploadToken',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLoopieArtifactUploadTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_loopie_artifact_upload_token(
        self,
        request: main_models.CreateLoopieArtifactUploadTokenRequest,
    ) -> main_models.CreateLoopieArtifactUploadTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_loopie_artifact_upload_token_with_options(request, headers, runtime)

    async def create_loopie_artifact_upload_token_async(
        self,
        request: main_models.CreateLoopieArtifactUploadTokenRequest,
    ) -> main_models.CreateLoopieArtifactUploadTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_loopie_artifact_upload_token_with_options_async(request, headers, runtime)

    def create_loopie_thread_with_options(
        self,
        name: str,
        request: main_models.CreateLoopieThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLoopieThreadResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agentspace):
            body['agentspace'] = request.agentspace
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.title):
            body['title'] = request.title
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLoopieThread',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLoopieThreadResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_loopie_thread_with_options_async(
        self,
        name: str,
        request: main_models.CreateLoopieThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLoopieThreadResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agentspace):
            body['agentspace'] = request.agentspace
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.title):
            body['title'] = request.title
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLoopieThread',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLoopieThreadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_loopie_thread(
        self,
        name: str,
        request: main_models.CreateLoopieThreadRequest,
    ) -> main_models.CreateLoopieThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_loopie_thread_with_options(name, request, headers, runtime)

    async def create_loopie_thread_async(
        self,
        name: str,
        request: main_models.CreateLoopieThreadRequest,
    ) -> main_models.CreateLoopieThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_loopie_thread_with_options_async(name, request, headers, runtime)

    def create_multi_modal_task_with_options(
        self,
        request: main_models.CreateMultiModalTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMultiModalTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_space):
            body['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.args):
            body['args'] = request.args
        if not DaraCore.is_null(request.arn):
            body['arn'] = request.arn
        if not DaraCore.is_null(request.evaluator_ref):
            body['evaluatorRef'] = request.evaluator_ref
        if not DaraCore.is_null(request.oss_region):
            body['ossRegion'] = request.oss_region
        if not DaraCore.is_null(request.prompt):
            body['prompt'] = request.prompt
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMultiModalTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/media-processings',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMultiModalTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_multi_modal_task_with_options_async(
        self,
        request: main_models.CreateMultiModalTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMultiModalTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_space):
            body['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.args):
            body['args'] = request.args
        if not DaraCore.is_null(request.arn):
            body['arn'] = request.arn
        if not DaraCore.is_null(request.evaluator_ref):
            body['evaluatorRef'] = request.evaluator_ref
        if not DaraCore.is_null(request.oss_region):
            body['ossRegion'] = request.oss_region
        if not DaraCore.is_null(request.prompt):
            body['prompt'] = request.prompt
        if not DaraCore.is_null(request.task_name):
            body['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMultiModalTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/media-processings',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMultiModalTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_multi_modal_task(
        self,
        request: main_models.CreateMultiModalTaskRequest,
    ) -> main_models.CreateMultiModalTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_multi_modal_task_with_options(request, headers, runtime)

    async def create_multi_modal_task_async(
        self,
        request: main_models.CreateMultiModalTaskRequest,
    ) -> main_models.CreateMultiModalTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_multi_modal_task_with_options_async(request, headers, runtime)

    def create_optimization_project_with_options(
        self,
        agent_space: str,
        request: main_models.CreateOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOptimizationProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOptimizationProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_optimization_project_with_options_async(
        self,
        agent_space: str,
        request: main_models.CreateOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOptimizationProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOptimizationProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_optimization_project(
        self,
        agent_space: str,
        request: main_models.CreateOptimizationProjectRequest,
    ) -> main_models.CreateOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_optimization_project_with_options(agent_space, request, headers, runtime)

    async def create_optimization_project_async(
        self,
        agent_space: str,
        request: main_models.CreateOptimizationProjectRequest,
    ) -> main_models.CreateOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_optimization_project_with_options_async(agent_space, request, headers, runtime)

    def create_optimize_run_with_options(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.CreateOptimizeRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOptimizeRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.preview):
            body['preview'] = request.preview
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOptimizeRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOptimizeRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_optimize_run_with_options_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.CreateOptimizeRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOptimizeRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.preview):
            body['preview'] = request.preview
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOptimizeRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOptimizeRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_optimize_run(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.CreateOptimizeRunRequest,
    ) -> main_models.CreateOptimizeRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_optimize_run_with_options(agent_space, optimize_task_name, request, headers, runtime)

    async def create_optimize_run_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.CreateOptimizeRunRequest,
    ) -> main_models.CreateOptimizeRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_optimize_run_with_options_async(agent_space, optimize_task_name, request, headers, runtime)

    def create_optimize_task_with_options(
        self,
        agent_space: str,
        request: main_models.CreateOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOptimizeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.optimize_task_name):
            body['optimizeTaskName'] = request.optimize_task_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOptimizeTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_optimize_task_with_options_async(
        self,
        agent_space: str,
        request: main_models.CreateOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateOptimizeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.optimize_task_name):
            body['optimizeTaskName'] = request.optimize_task_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOptimizeTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_optimize_task(
        self,
        agent_space: str,
        request: main_models.CreateOptimizeTaskRequest,
    ) -> main_models.CreateOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_optimize_task_with_options(agent_space, request, headers, runtime)

    async def create_optimize_task_async(
        self,
        agent_space: str,
        request: main_models.CreateOptimizeTaskRequest,
    ) -> main_models.CreateOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_optimize_task_with_options_async(agent_space, request, headers, runtime)

    def create_pipeline_with_options(
        self,
        agent_space: str,
        request: main_models.CreatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePipelineResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.execute_policy):
            body['executePolicy'] = request.execute_policy
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.pipeline_kind):
            body['pipelineKind'] = request.pipeline_kind
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.sink):
            body['sink'] = request.sink
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline',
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
        agent_space: str,
        request: main_models.CreatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePipelineResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.execute_policy):
            body['executePolicy'] = request.execute_policy
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.pipeline_kind):
            body['pipelineKind'] = request.pipeline_kind
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.sink):
            body['sink'] = request.sink
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline',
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
        agent_space: str,
        request: main_models.CreatePipelineRequest,
    ) -> main_models.CreatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_pipeline_with_options(agent_space, request, headers, runtime)

    async def create_pipeline_async(
        self,
        agent_space: str,
        request: main_models.CreatePipelineRequest,
    ) -> main_models.CreatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_pipeline_with_options_async(agent_space, request, headers, runtime)

    def delete_agent_space_with_options(
        self,
        agent_space: str,
        request: main_models.DeleteAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentSpaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.delete_cms_workspace):
            query['deleteCmsWorkspace'] = request.delete_cms_workspace
        if not DaraCore.is_null(request.delete_mse_namespace):
            query['deleteMseNamespace'] = request.delete_mse_namespace
        if not DaraCore.is_null(request.delete_sls_project):
            query['deleteSlsProject'] = request.delete_sls_project
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentSpaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_agent_space_with_options_async(
        self,
        agent_space: str,
        request: main_models.DeleteAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentSpaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.delete_cms_workspace):
            query['deleteCmsWorkspace'] = request.delete_cms_workspace
        if not DaraCore.is_null(request.delete_mse_namespace):
            query['deleteMseNamespace'] = request.delete_mse_namespace
        if not DaraCore.is_null(request.delete_sls_project):
            query['deleteSlsProject'] = request.delete_sls_project
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentSpaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_agent_space(
        self,
        agent_space: str,
        request: main_models.DeleteAgentSpaceRequest,
    ) -> main_models.DeleteAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_agent_space_with_options(agent_space, request, headers, runtime)

    async def delete_agent_space_async(
        self,
        agent_space: str,
        request: main_models.DeleteAgentSpaceRequest,
    ) -> main_models.DeleteAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_agent_space_with_options_async(agent_space, request, headers, runtime)

    def delete_context_store_with_options(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.delete_output_dataset):
            query['deleteOutputDataset'] = request.delete_output_dataset
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextStore',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteContextStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.delete_output_dataset):
            query['deleteOutputDataset'] = request.delete_output_dataset
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteContextStore',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
    ) -> main_models.DeleteContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_context_store_with_options(agent_space, context_store_name, request, headers, runtime)

    async def delete_context_store_async(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.DeleteContextStoreRequest,
    ) -> main_models.DeleteContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_context_store_with_options_async(agent_space, context_store_name, request, headers, runtime)

    def delete_context_store_apikey_with_options(
        self,
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey/{DaraURL.percent_encode(name)}',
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
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey/{DaraURL.percent_encode(name)}',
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
        agent_space: str,
        context_store_name: str,
        name: str,
        request: main_models.DeleteContextStoreAPIKeyRequest,
    ) -> main_models.DeleteContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_context_store_apikey_with_options(agent_space, context_store_name, name, request, headers, runtime)

    async def delete_context_store_apikey_async(
        self,
        agent_space: str,
        context_store_name: str,
        name: str,
        request: main_models.DeleteContextStoreAPIKeyRequest,
    ) -> main_models.DeleteContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_context_store_apikey_with_options_async(agent_space, context_store_name, name, request, headers, runtime)

    def delete_dataset_with_options(
        self,
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}',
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
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}',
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
        agent_space: str,
        dataset_name: str,
        request: main_models.DeleteDatasetRequest,
    ) -> main_models.DeleteDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_dataset_with_options(agent_space, dataset_name, request, headers, runtime)

    async def delete_dataset_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.DeleteDatasetRequest,
    ) -> main_models.DeleteDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_dataset_with_options_async(agent_space, dataset_name, request, headers, runtime)

    def delete_dataset_version_with_options(
        self,
        agent_space: str,
        dataset_name: str,
        version: str,
        request: main_models.DeleteDatasetVersionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDatasetVersionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDatasetVersion',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/version/{DaraURL.percent_encode(version)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDatasetVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_dataset_version_with_options_async(
        self,
        agent_space: str,
        dataset_name: str,
        version: str,
        request: main_models.DeleteDatasetVersionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDatasetVersionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDatasetVersion',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/version/{DaraURL.percent_encode(version)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDatasetVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_dataset_version(
        self,
        agent_space: str,
        dataset_name: str,
        version: str,
        request: main_models.DeleteDatasetVersionRequest,
    ) -> main_models.DeleteDatasetVersionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_dataset_version_with_options(agent_space, dataset_name, version, request, headers, runtime)

    async def delete_dataset_version_async(
        self,
        agent_space: str,
        dataset_name: str,
        version: str,
        request: main_models.DeleteDatasetVersionRequest,
    ) -> main_models.DeleteDatasetVersionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_dataset_version_with_options_async(agent_space, dataset_name, version, request, headers, runtime)

    def delete_evaluation_run_with_options(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.DeleteEvaluationRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluationRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluationRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/run/{DaraURL.percent_encode(run_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluationRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_evaluation_run_with_options_async(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.DeleteEvaluationRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluationRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluationRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/run/{DaraURL.percent_encode(run_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluationRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_evaluation_run(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.DeleteEvaluationRunRequest,
    ) -> main_models.DeleteEvaluationRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_evaluation_run_with_options(agent_space, task_id, run_id, request, headers, runtime)

    async def delete_evaluation_run_async(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.DeleteEvaluationRunRequest,
    ) -> main_models.DeleteEvaluationRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_evaluation_run_with_options_async(agent_space, task_id, run_id, request, headers, runtime)

    def delete_evaluation_task_with_options(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.DeleteEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluationTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluationTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_evaluation_task_with_options_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.DeleteEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluationTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluationTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_evaluation_task(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.DeleteEvaluationTaskRequest,
    ) -> main_models.DeleteEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_evaluation_task_with_options(agent_space, task_id, request, headers, runtime)

    async def delete_evaluation_task_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.DeleteEvaluationTaskRequest,
    ) -> main_models.DeleteEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_evaluation_task_with_options_async(agent_space, task_id, request, headers, runtime)

    def delete_evaluator_with_options(
        self,
        agent_space: str,
        name: str,
        request: main_models.DeleteEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluatorResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_evaluator_with_options_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.DeleteEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluatorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_evaluator(
        self,
        agent_space: str,
        name: str,
        request: main_models.DeleteEvaluatorRequest,
    ) -> main_models.DeleteEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_evaluator_with_options(agent_space, name, request, headers, runtime)

    async def delete_evaluator_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.DeleteEvaluatorRequest,
    ) -> main_models.DeleteEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_evaluator_with_options_async(agent_space, name, request, headers, runtime)

    def delete_evaluator_skill_with_options(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.evaluator_version):
            query['evaluatorVersion'] = request.evaluator_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluatorSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_evaluator_skill_with_options_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.evaluator_version):
            query['evaluatorVersion'] = request.evaluator_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteEvaluatorSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_evaluator_skill(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteEvaluatorSkillRequest,
    ) -> main_models.DeleteEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_evaluator_skill_with_options(name, skill_name, request, headers, runtime)

    async def delete_evaluator_skill_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.DeleteEvaluatorSkillRequest,
    ) -> main_models.DeleteEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_evaluator_skill_with_options_async(name, skill_name, request, headers, runtime)

    def delete_experiment_plan_with_options(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.DeleteExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteExperimentPlanResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans/{DaraURL.percent_encode(plan_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteExperimentPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_experiment_plan_with_options_async(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.DeleteExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteExperimentPlanResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans/{DaraURL.percent_encode(plan_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteExperimentPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_experiment_plan(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.DeleteExperimentPlanRequest,
    ) -> main_models.DeleteExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_experiment_plan_with_options(agent_space, plan_id, request, headers, runtime)

    async def delete_experiment_plan_async(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.DeleteExperimentPlanRequest,
    ) -> main_models.DeleteExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_experiment_plan_with_options_async(agent_space, plan_id, request, headers, runtime)

    def delete_experiment_run_with_options(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.DeleteExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteExperimentRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records/{DaraURL.percent_encode(record_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteExperimentRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_experiment_run_with_options_async(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.DeleteExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteExperimentRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records/{DaraURL.percent_encode(record_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteExperimentRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_experiment_run(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.DeleteExperimentRunRequest,
    ) -> main_models.DeleteExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_experiment_run_with_options(agent_space, record_id, request, headers, runtime)

    async def delete_experiment_run_async(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.DeleteExperimentRunRequest,
    ) -> main_models.DeleteExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_experiment_run_with_options_async(agent_space, record_id, request, headers, runtime)

    def delete_gym_with_options(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.DeleteGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['force'] = request.force
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGymResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gym_with_options_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.DeleteGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['force'] = request.force
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGymResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gym(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.DeleteGymRequest,
    ) -> main_models.DeleteGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_gym_with_options(agent_space, gym_id, request, headers, runtime)

    async def delete_gym_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.DeleteGymRequest,
    ) -> main_models.DeleteGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_gym_with_options_async(agent_space, gym_id, request, headers, runtime)

    def delete_optimization_project_with_options(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.DeleteOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOptimizationProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.retain_data):
            query['retainData'] = request.retain_data
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOptimizationProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_optimization_project_with_options_async(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.DeleteOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOptimizationProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.retain_data):
            query['retainData'] = request.retain_data
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOptimizationProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_optimization_project(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.DeleteOptimizationProjectRequest,
    ) -> main_models.DeleteOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_optimization_project_with_options(agent_space, project_name, request, headers, runtime)

    async def delete_optimization_project_async(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.DeleteOptimizationProjectRequest,
    ) -> main_models.DeleteOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_optimization_project_with_options_async(agent_space, project_name, request, headers, runtime)

    def delete_optimize_task_with_options(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.DeleteOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOptimizeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOptimizeTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_optimize_task_with_options_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.DeleteOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOptimizeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOptimizeTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_optimize_task(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.DeleteOptimizeTaskRequest,
    ) -> main_models.DeleteOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_optimize_task_with_options(agent_space, optimize_task_name, request, headers, runtime)

    async def delete_optimize_task_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.DeleteOptimizeTaskRequest,
    ) -> main_models.DeleteOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_optimize_task_with_options_async(agent_space, optimize_task_name, request, headers, runtime)

    def delete_pipeline_with_options(
        self,
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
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
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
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
        agent_space: str,
        pipeline_name: str,
        request: main_models.DeletePipelineRequest,
    ) -> main_models.DeletePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_pipeline_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def delete_pipeline_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.DeletePipelineRequest,
    ) -> main_models.DeletePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_pipeline_with_options_async(agent_space, pipeline_name, request, headers, runtime)

    def delete_pipeline_draft_with_options(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.DeletePipelineDraftRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePipelineDraftResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePipelineDraft',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts/{DaraURL.percent_encode(draft_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePipelineDraftResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_pipeline_draft_with_options_async(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.DeletePipelineDraftRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeletePipelineDraftResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeletePipelineDraft',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts/{DaraURL.percent_encode(draft_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeletePipelineDraftResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_pipeline_draft(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.DeletePipelineDraftRequest,
    ) -> main_models.DeletePipelineDraftResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_pipeline_draft_with_options(agent_space, draft_id, request, headers, runtime)

    async def delete_pipeline_draft_async(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.DeletePipelineDraftRequest,
    ) -> main_models.DeletePipelineDraftResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_pipeline_draft_with_options_async(agent_space, draft_id, request, headers, runtime)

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
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2026-05-20',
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
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2026-05-20',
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

    def execute_query_with_options(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteQueryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.annotation_filter):
            body['annotationFilter'] = request.annotation_filter
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.length):
            body['length'] = request.length
        if not DaraCore.is_null(request.max_output_length):
            body['maxOutputLength'] = request.max_output_length
        if not DaraCore.is_null(request.offset):
            body['offset'] = request.offset
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteQuery',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/query',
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
        agent_space: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteQueryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.annotation_filter):
            body['annotationFilter'] = request.annotation_filter
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.length):
            body['length'] = request.length
        if not DaraCore.is_null(request.max_output_length):
            body['maxOutputLength'] = request.max_output_length
        if not DaraCore.is_null(request.offset):
            body['offset'] = request.offset
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteQuery',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/query',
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
        agent_space: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
    ) -> main_models.ExecuteQueryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.execute_query_with_options(agent_space, dataset_name, request, headers, runtime)

    async def execute_query_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.ExecuteQueryRequest,
    ) -> main_models.ExecuteQueryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.execute_query_with_options_async(agent_space, dataset_name, request, headers, runtime)

    def get_agent_space_with_options(
        self,
        agent_space: str,
        request: main_models.GetAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSpaceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSpaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_space_with_options_async(
        self,
        agent_space: str,
        request: main_models.GetAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSpaceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSpaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_space(
        self,
        agent_space: str,
        request: main_models.GetAgentSpaceRequest,
    ) -> main_models.GetAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_agent_space_with_options(agent_space, request, headers, runtime)

    async def get_agent_space_async(
        self,
        agent_space: str,
        request: main_models.GetAgentSpaceRequest,
    ) -> main_models.GetAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_agent_space_with_options_async(agent_space, request, headers, runtime)

    def get_audit_conversion_source_with_options(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.GetAuditConversionSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAuditConversionSourceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAuditConversionSource',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/audit/sources/{DaraURL.percent_encode(type)}/{DaraURL.percent_encode(instance_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuditConversionSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_audit_conversion_source_with_options_async(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.GetAuditConversionSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAuditConversionSourceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAuditConversionSource',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/audit/sources/{DaraURL.percent_encode(type)}/{DaraURL.percent_encode(instance_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuditConversionSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_audit_conversion_source(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.GetAuditConversionSourceRequest,
    ) -> main_models.GetAuditConversionSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_audit_conversion_source_with_options(agent_space, type, instance_id, request, headers, runtime)

    async def get_audit_conversion_source_async(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.GetAuditConversionSourceRequest,
    ) -> main_models.GetAuditConversionSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_audit_conversion_source_with_options_async(agent_space, type, instance_id, request, headers, runtime)

    def get_context_store_with_options(
        self,
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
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
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.GetContextStoreRequest,
    ) -> main_models.GetContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_context_store_with_options(agent_space, context_store_name, request, headers, runtime)

    async def get_context_store_async(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.GetContextStoreRequest,
    ) -> main_models.GetContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_context_store_with_options_async(agent_space, context_store_name, request, headers, runtime)

    def get_context_store_apikey_with_options(
        self,
        agent_space: str,
        context_store_name: str,
        name: str,
        request: main_models.GetContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetContextStoreAPIKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetContextStoreAPIKey',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextStoreAPIKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_context_store_apikey_with_options_async(
        self,
        agent_space: str,
        context_store_name: str,
        name: str,
        request: main_models.GetContextStoreAPIKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetContextStoreAPIKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetContextStoreAPIKey',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetContextStoreAPIKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_context_store_apikey(
        self,
        agent_space: str,
        context_store_name: str,
        name: str,
        request: main_models.GetContextStoreAPIKeyRequest,
    ) -> main_models.GetContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_context_store_apikey_with_options(agent_space, context_store_name, name, request, headers, runtime)

    async def get_context_store_apikey_async(
        self,
        agent_space: str,
        context_store_name: str,
        name: str,
        request: main_models.GetContextStoreAPIKeyRequest,
    ) -> main_models.GetContextStoreAPIKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_context_store_apikey_with_options_async(agent_space, context_store_name, name, request, headers, runtime)

    def get_dataset_with_options(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDatasetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDataset',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}',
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
        agent_space: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDatasetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDataset',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}',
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
        agent_space: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
    ) -> main_models.GetDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_dataset_with_options(agent_space, dataset_name, request, headers, runtime)

    async def get_dataset_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.GetDatasetRequest,
    ) -> main_models.GetDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_dataset_with_options_async(agent_space, dataset_name, request, headers, runtime)

    def get_evaluation_run_with_options(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.GetEvaluationRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluationRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluationRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/run/{DaraURL.percent_encode(run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluationRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_evaluation_run_with_options_async(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.GetEvaluationRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluationRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluationRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/run/{DaraURL.percent_encode(run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluationRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_evaluation_run(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.GetEvaluationRunRequest,
    ) -> main_models.GetEvaluationRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_evaluation_run_with_options(agent_space, task_id, run_id, request, headers, runtime)

    async def get_evaluation_run_async(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.GetEvaluationRunRequest,
    ) -> main_models.GetEvaluationRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_evaluation_run_with_options_async(agent_space, task_id, run_id, request, headers, runtime)

    def get_evaluation_task_with_options(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.GetEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluationTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluationTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_evaluation_task_with_options_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.GetEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluationTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluationTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_evaluation_task(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.GetEvaluationTaskRequest,
    ) -> main_models.GetEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_evaluation_task_with_options(agent_space, task_id, request, headers, runtime)

    async def get_evaluation_task_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.GetEvaluationTaskRequest,
    ) -> main_models.GetEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_evaluation_task_with_options_async(agent_space, task_id, request, headers, runtime)

    def get_evaluator_with_options(
        self,
        agent_space: str,
        name: str,
        request: main_models.GetEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluatorResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_evaluator_with_options_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.GetEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluatorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_evaluator(
        self,
        agent_space: str,
        name: str,
        request: main_models.GetEvaluatorRequest,
    ) -> main_models.GetEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_evaluator_with_options(agent_space, name, request, headers, runtime)

    async def get_evaluator_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.GetEvaluatorRequest,
    ) -> main_models.GetEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_evaluator_with_options_async(agent_space, name, request, headers, runtime)

    def get_evaluator_skill_with_options(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.evaluator_version):
            query['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluatorSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_evaluator_skill_with_options_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.evaluator_version):
            query['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.version):
            query['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEvaluatorSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_evaluator_skill(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetEvaluatorSkillRequest,
    ) -> main_models.GetEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_evaluator_skill_with_options(name, skill_name, request, headers, runtime)

    async def get_evaluator_skill_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.GetEvaluatorSkillRequest,
    ) -> main_models.GetEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_evaluator_skill_with_options_async(name, skill_name, request, headers, runtime)

    def get_experiment_plan_with_options(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.GetExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetExperimentPlanResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans/{DaraURL.percent_encode(plan_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExperimentPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_experiment_plan_with_options_async(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.GetExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetExperimentPlanResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans/{DaraURL.percent_encode(plan_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExperimentPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_experiment_plan(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.GetExperimentPlanRequest,
    ) -> main_models.GetExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_experiment_plan_with_options(agent_space, plan_id, request, headers, runtime)

    async def get_experiment_plan_async(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.GetExperimentPlanRequest,
    ) -> main_models.GetExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_experiment_plan_with_options_async(agent_space, plan_id, request, headers, runtime)

    def get_experiment_run_with_options(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.GetExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetExperimentRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records/{DaraURL.percent_encode(record_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExperimentRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_experiment_run_with_options_async(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.GetExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetExperimentRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records/{DaraURL.percent_encode(record_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExperimentRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_experiment_run(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.GetExperimentRunRequest,
    ) -> main_models.GetExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_experiment_run_with_options(agent_space, record_id, request, headers, runtime)

    async def get_experiment_run_async(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.GetExperimentRunRequest,
    ) -> main_models.GetExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_experiment_run_with_options_async(agent_space, record_id, request, headers, runtime)

    def get_gym_with_options(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.GetGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.include_assets):
            query['includeAssets'] = request.include_assets
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGymResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_gym_with_options_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.GetGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.include_assets):
            query['includeAssets'] = request.include_assets
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGymResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_gym(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.GetGymRequest,
    ) -> main_models.GetGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_gym_with_options(agent_space, gym_id, request, headers, runtime)

    async def get_gym_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.GetGymRequest,
    ) -> main_models.GetGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_gym_with_options_async(agent_space, gym_id, request, headers, runtime)

    def get_loopie_agent_with_options(
        self,
        name: str,
        request: main_models.GetLoopieAgentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieAgentResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetLoopieAgent',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_loopie_agent_with_options_async(
        self,
        name: str,
        request: main_models.GetLoopieAgentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieAgentResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetLoopieAgent',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_loopie_agent(
        self,
        name: str,
        request: main_models.GetLoopieAgentRequest,
    ) -> main_models.GetLoopieAgentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_loopie_agent_with_options(name, request, headers, runtime)

    async def get_loopie_agent_async(
        self,
        name: str,
        request: main_models.GetLoopieAgentRequest,
    ) -> main_models.GetLoopieAgentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_loopie_agent_with_options_async(name, request, headers, runtime)

    def get_loopie_artifact_download_url_with_options(
        self,
        request: main_models.GetLoopieArtifactDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieArtifactDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLoopieArtifactDownloadUrl',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/artifact/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieArtifactDownloadUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_loopie_artifact_download_url_with_options_async(
        self,
        request: main_models.GetLoopieArtifactDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieArtifactDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLoopieArtifactDownloadUrl',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/artifact/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieArtifactDownloadUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_loopie_artifact_download_url(
        self,
        request: main_models.GetLoopieArtifactDownloadUrlRequest,
    ) -> main_models.GetLoopieArtifactDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_loopie_artifact_download_url_with_options(request, headers, runtime)

    async def get_loopie_artifact_download_url_async(
        self,
        request: main_models.GetLoopieArtifactDownloadUrlRequest,
    ) -> main_models.GetLoopieArtifactDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_loopie_artifact_download_url_with_options_async(request, headers, runtime)

    def get_loopie_thread_with_options(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieThreadResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetLoopieThread',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads/{DaraURL.percent_encode(thread_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieThreadResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_loopie_thread_with_options_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieThreadResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetLoopieThread',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads/{DaraURL.percent_encode(thread_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieThreadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_loopie_thread(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadRequest,
    ) -> main_models.GetLoopieThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_loopie_thread_with_options(name, thread_id, request, headers, runtime)

    async def get_loopie_thread_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadRequest,
    ) -> main_models.GetLoopieThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_loopie_thread_with_options_async(name, thread_id, request, headers, runtime)

    def get_loopie_thread_data_with_options(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieThreadDataResponse:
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
            action = 'GetLoopieThreadData',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads/{DaraURL.percent_encode(thread_id)}/data',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieThreadDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_loopie_thread_data_with_options_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLoopieThreadDataResponse:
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
            action = 'GetLoopieThreadData',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads/{DaraURL.percent_encode(thread_id)}/data',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLoopieThreadDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_loopie_thread_data(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadDataRequest,
    ) -> main_models.GetLoopieThreadDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_loopie_thread_data_with_options(name, thread_id, request, headers, runtime)

    async def get_loopie_thread_data_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetLoopieThreadDataRequest,
    ) -> main_models.GetLoopieThreadDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_loopie_thread_data_with_options_async(name, thread_id, request, headers, runtime)

    def get_optimization_project_with_options(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.GetOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOptimizationProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOptimizationProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_optimization_project_with_options_async(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.GetOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOptimizationProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOptimizationProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_optimization_project(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.GetOptimizationProjectRequest,
    ) -> main_models.GetOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_optimization_project_with_options(agent_space, project_name, request, headers, runtime)

    async def get_optimization_project_async(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.GetOptimizationProjectRequest,
    ) -> main_models.GetOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_optimization_project_with_options_async(agent_space, project_name, request, headers, runtime)

    def get_optimize_run_with_options(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.GetOptimizeRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOptimizeRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOptimizeRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs/{DaraURL.percent_encode(optimize_run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOptimizeRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_optimize_run_with_options_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.GetOptimizeRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOptimizeRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOptimizeRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs/{DaraURL.percent_encode(optimize_run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOptimizeRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_optimize_run(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.GetOptimizeRunRequest,
    ) -> main_models.GetOptimizeRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_optimize_run_with_options(agent_space, optimize_task_name, optimize_run_id, request, headers, runtime)

    async def get_optimize_run_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.GetOptimizeRunRequest,
    ) -> main_models.GetOptimizeRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_optimize_run_with_options_async(agent_space, optimize_task_name, optimize_run_id, request, headers, runtime)

    def get_optimize_task_with_options(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.GetOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOptimizeTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOptimizeTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_optimize_task_with_options_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.GetOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOptimizeTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOptimizeTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_optimize_task(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.GetOptimizeTaskRequest,
    ) -> main_models.GetOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_optimize_task_with_options(agent_space, optimize_task_name, request, headers, runtime)

    async def get_optimize_task_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.GetOptimizeTaskRequest,
    ) -> main_models.GetOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_optimize_task_with_options_async(agent_space, optimize_task_name, request, headers, runtime)

    def get_pipeline_with_options(
        self,
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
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
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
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
        agent_space: str,
        pipeline_name: str,
        request: main_models.GetPipelineRequest,
    ) -> main_models.GetPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_pipeline_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def get_pipeline_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.GetPipelineRequest,
    ) -> main_models.GetPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_pipeline_with_options_async(agent_space, pipeline_name, request, headers, runtime)

    def get_pipeline_draft_with_options(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.GetPipelineDraftRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineDraftResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetPipelineDraft',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts/{DaraURL.percent_encode(draft_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineDraftResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_pipeline_draft_with_options_async(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.GetPipelineDraftRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineDraftResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetPipelineDraft',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts/{DaraURL.percent_encode(draft_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineDraftResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_pipeline_draft(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.GetPipelineDraftRequest,
    ) -> main_models.GetPipelineDraftResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_pipeline_draft_with_options(agent_space, draft_id, request, headers, runtime)

    async def get_pipeline_draft_async(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.GetPipelineDraftRequest,
    ) -> main_models.GetPipelineDraftResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_pipeline_draft_with_options_async(agent_space, draft_id, request, headers, runtime)

    def get_pipeline_run_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.GetPipelineRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetPipelineRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/runs/{DaraURL.percent_encode(run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_pipeline_run_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.GetPipelineRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineRunResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetPipelineRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/runs/{DaraURL.percent_encode(run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_pipeline_run(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.GetPipelineRunRequest,
    ) -> main_models.GetPipelineRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_pipeline_run_with_options(agent_space, pipeline_name, run_id, request, headers, runtime)

    async def get_pipeline_run_async(
        self,
        agent_space: str,
        pipeline_name: str,
        run_id: str,
        request: main_models.GetPipelineRunRequest,
    ) -> main_models.GetPipelineRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_pipeline_run_with_options_async(agent_space, pipeline_name, run_id, request, headers, runtime)

    def get_pipeline_stats_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.GetPipelineStatsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['granularity'] = request.granularity
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPipelineStats',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/stats',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineStatsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_pipeline_stats_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.GetPipelineStatsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPipelineStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['granularity'] = request.granularity
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPipelineStats',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/stats',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPipelineStatsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_pipeline_stats(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.GetPipelineStatsRequest,
    ) -> main_models.GetPipelineStatsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_pipeline_stats_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def get_pipeline_stats_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.GetPipelineStatsRequest,
    ) -> main_models.GetPipelineStatsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_pipeline_stats_with_options_async(agent_space, pipeline_name, request, headers, runtime)

    def invoke_gym_action_with_options(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.InvokeGymActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.InvokeGymActionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.params):
            body['params'] = request.params
        if not DaraCore.is_null(request.trigger_id):
            body['triggerId'] = request.trigger_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'InvokeGymAction',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}/actions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.InvokeGymActionResponse(),
            self.call_api(params, req, runtime)
        )

    async def invoke_gym_action_with_options_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.InvokeGymActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.InvokeGymActionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.params):
            body['params'] = request.params
        if not DaraCore.is_null(request.trigger_id):
            body['triggerId'] = request.trigger_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'InvokeGymAction',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}/actions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.InvokeGymActionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def invoke_gym_action(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.InvokeGymActionRequest,
    ) -> main_models.InvokeGymActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.invoke_gym_action_with_options(agent_space, gym_id, request, headers, runtime)

    async def invoke_gym_action_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.InvokeGymActionRequest,
    ) -> main_models.InvokeGymActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.invoke_gym_action_with_options_async(agent_space, gym_id, request, headers, runtime)

    def list_agent_spaces_with_options(
        self,
        tmp_req: main_models.ListAgentSpacesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSpacesResponse:
        tmp_req.validate()
        request = main_models.ListAgentSpacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSpaces',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentSpacesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_spaces_with_options_async(
        self,
        tmp_req: main_models.ListAgentSpacesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSpacesResponse:
        tmp_req.validate()
        request = main_models.ListAgentSpacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSpaces',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentSpacesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_spaces(
        self,
        request: main_models.ListAgentSpacesRequest,
    ) -> main_models.ListAgentSpacesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_agent_spaces_with_options(request, headers, runtime)

    async def list_agent_spaces_async(
        self,
        request: main_models.ListAgentSpacesRequest,
    ) -> main_models.ListAgentSpacesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_agent_spaces_with_options_async(request, headers, runtime)

    def list_context_store_apikeys_with_options(
        self,
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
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
        agent_space: str,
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/apikey',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.ListContextStoreAPIKeysRequest,
    ) -> main_models.ListContextStoreAPIKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_context_store_apikeys_with_options(agent_space, context_store_name, request, headers, runtime)

    async def list_context_store_apikeys_async(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.ListContextStoreAPIKeysRequest,
    ) -> main_models.ListContextStoreAPIKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_context_store_apikeys_with_options_async(agent_space, context_store_name, request, headers, runtime)

    def list_context_stores_with_options(
        self,
        agent_space: str,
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
        if not DaraCore.is_null(request.source_type):
            query['sourceType'] = request.source_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextStores',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore',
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
        agent_space: str,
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
        if not DaraCore.is_null(request.source_type):
            query['sourceType'] = request.source_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListContextStores',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore',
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
        agent_space: str,
        request: main_models.ListContextStoresRequest,
    ) -> main_models.ListContextStoresResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_context_stores_with_options(agent_space, request, headers, runtime)

    async def list_context_stores_async(
        self,
        agent_space: str,
        request: main_models.ListContextStoresRequest,
    ) -> main_models.ListContextStoresResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_context_stores_with_options_async(agent_space, request, headers, runtime)

    def list_dataset_versions_with_options(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.ListDatasetVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDatasetVersionsResponse:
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
            action = 'ListDatasetVersions',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/version',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDatasetVersionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_dataset_versions_with_options_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.ListDatasetVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDatasetVersionsResponse:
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
            action = 'ListDatasetVersions',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}/version',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDatasetVersionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_dataset_versions(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.ListDatasetVersionsRequest,
    ) -> main_models.ListDatasetVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_dataset_versions_with_options(agent_space, dataset_name, request, headers, runtime)

    async def list_dataset_versions_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.ListDatasetVersionsRequest,
    ) -> main_models.ListDatasetVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_dataset_versions_with_options_async(agent_space, dataset_name, request, headers, runtime)

    def list_datasets_with_options(
        self,
        agent_space: str,
        tmp_req: main_models.ListDatasetsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDatasetsResponse:
        tmp_req.validate()
        request = main_models.ListDatasetsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.labels):
            request.labels_shrink = Utils.array_to_string_with_specified_style(tmp_req.labels, 'labels', 'json')
        query = {}
        if not DaraCore.is_null(request.dataset_name):
            query['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.labels_shrink):
            query['labels'] = request.labels_shrink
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset',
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
        agent_space: str,
        tmp_req: main_models.ListDatasetsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDatasetsResponse:
        tmp_req.validate()
        request = main_models.ListDatasetsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.labels):
            request.labels_shrink = Utils.array_to_string_with_specified_style(tmp_req.labels, 'labels', 'json')
        query = {}
        if not DaraCore.is_null(request.dataset_name):
            query['datasetName'] = request.dataset_name
        if not DaraCore.is_null(request.labels_shrink):
            query['labels'] = request.labels_shrink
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
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset',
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
        agent_space: str,
        request: main_models.ListDatasetsRequest,
    ) -> main_models.ListDatasetsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_datasets_with_options(agent_space, request, headers, runtime)

    async def list_datasets_async(
        self,
        agent_space: str,
        request: main_models.ListDatasetsRequest,
    ) -> main_models.ListDatasetsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_datasets_with_options_async(agent_space, request, headers, runtime)

    def list_evaluation_runs_with_options(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.ListEvaluationRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluationRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.run_type):
            query['runType'] = request.run_type
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluationRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/runs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluationRunsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_evaluation_runs_with_options_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.ListEvaluationRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluationRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.run_type):
            query['runType'] = request.run_type
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluationRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/runs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluationRunsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_evaluation_runs(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.ListEvaluationRunsRequest,
    ) -> main_models.ListEvaluationRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_evaluation_runs_with_options(agent_space, task_id, request, headers, runtime)

    async def list_evaluation_runs_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.ListEvaluationRunsRequest,
    ) -> main_models.ListEvaluationRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_evaluation_runs_with_options_async(agent_space, task_id, request, headers, runtime)

    def list_evaluation_tasks_with_options(
        self,
        request: main_models.ListEvaluationTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluationTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.data_type):
            query['dataType'] = request.data_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.task_mode):
            query['taskMode'] = request.task_mode
        if not DaraCore.is_null(request.task_name):
            query['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluationTasks',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluationTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_evaluation_tasks_with_options_async(
        self,
        request: main_models.ListEvaluationTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluationTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.data_type):
            query['dataType'] = request.data_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.task_mode):
            query['taskMode'] = request.task_mode
        if not DaraCore.is_null(request.task_name):
            query['taskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluationTasks',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluationTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_evaluation_tasks(
        self,
        request: main_models.ListEvaluationTasksRequest,
    ) -> main_models.ListEvaluationTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_evaluation_tasks_with_options(request, headers, runtime)

    async def list_evaluation_tasks_async(
        self,
        request: main_models.ListEvaluationTasksRequest,
    ) -> main_models.ListEvaluationTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_evaluation_tasks_with_options_async(request, headers, runtime)

    def list_evaluator_skills_with_options(
        self,
        name: str,
        request: main_models.ListEvaluatorSkillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluatorSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.evaluator_version):
            query['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluatorSkills',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skills',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluatorSkillsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_evaluator_skills_with_options_async(
        self,
        name: str,
        request: main_models.ListEvaluatorSkillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluatorSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.evaluator_version):
            query['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluatorSkills',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skills',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluatorSkillsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_evaluator_skills(
        self,
        name: str,
        request: main_models.ListEvaluatorSkillsRequest,
    ) -> main_models.ListEvaluatorSkillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_evaluator_skills_with_options(name, request, headers, runtime)

    async def list_evaluator_skills_async(
        self,
        name: str,
        request: main_models.ListEvaluatorSkillsRequest,
    ) -> main_models.ListEvaluatorSkillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_evaluator_skills_with_options_async(name, request, headers, runtime)

    def list_evaluators_with_options(
        self,
        request: main_models.ListEvaluatorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluatorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.source):
            query['source'] = request.source
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluators',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluatorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_evaluators_with_options_async(
        self,
        request: main_models.ListEvaluatorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEvaluatorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.source):
            query['source'] = request.source
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEvaluators',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEvaluatorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_evaluators(
        self,
        request: main_models.ListEvaluatorsRequest,
    ) -> main_models.ListEvaluatorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_evaluators_with_options(request, headers, runtime)

    async def list_evaluators_async(
        self,
        request: main_models.ListEvaluatorsRequest,
    ) -> main_models.ListEvaluatorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_evaluators_with_options_async(request, headers, runtime)

    def list_experiment_plans_with_options(
        self,
        agent_space: str,
        request: main_models.ListExperimentPlansRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListExperimentPlansResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.limit):
            query['limit'] = request.limit
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.offset):
            query['offset'] = request.offset
        if not DaraCore.is_null(request.plan_name):
            query['planName'] = request.plan_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExperimentPlans',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExperimentPlansResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_experiment_plans_with_options_async(
        self,
        agent_space: str,
        request: main_models.ListExperimentPlansRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListExperimentPlansResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.limit):
            query['limit'] = request.limit
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.offset):
            query['offset'] = request.offset
        if not DaraCore.is_null(request.plan_name):
            query['planName'] = request.plan_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExperimentPlans',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExperimentPlansResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_experiment_plans(
        self,
        agent_space: str,
        request: main_models.ListExperimentPlansRequest,
    ) -> main_models.ListExperimentPlansResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_experiment_plans_with_options(agent_space, request, headers, runtime)

    async def list_experiment_plans_async(
        self,
        agent_space: str,
        request: main_models.ListExperimentPlansRequest,
    ) -> main_models.ListExperimentPlansResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_experiment_plans_with_options_async(agent_space, request, headers, runtime)

    def list_experiment_runs_with_options(
        self,
        agent_space: str,
        request: main_models.ListExperimentRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListExperimentRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dataset_id):
            query['datasetId'] = request.dataset_id
        if not DaraCore.is_null(request.experiment_name):
            query['experimentName'] = request.experiment_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.page):
            query['page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.plan_name):
            query['planName'] = request.plan_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExperimentRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExperimentRunsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_experiment_runs_with_options_async(
        self,
        agent_space: str,
        request: main_models.ListExperimentRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListExperimentRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dataset_id):
            query['datasetId'] = request.dataset_id
        if not DaraCore.is_null(request.experiment_name):
            query['experimentName'] = request.experiment_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.page):
            query['page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.plan_name):
            query['planName'] = request.plan_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExperimentRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExperimentRunsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_experiment_runs(
        self,
        agent_space: str,
        request: main_models.ListExperimentRunsRequest,
    ) -> main_models.ListExperimentRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_experiment_runs_with_options(agent_space, request, headers, runtime)

    async def list_experiment_runs_async(
        self,
        agent_space: str,
        request: main_models.ListExperimentRunsRequest,
    ) -> main_models.ListExperimentRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_experiment_runs_with_options_async(agent_space, request, headers, runtime)

    def list_gyms_with_options(
        self,
        agent_space: str,
        request: main_models.ListGymsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListGymsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.desired_state):
            query['desiredState'] = request.desired_state
        if not DaraCore.is_null(request.keyword):
            query['keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListGyms',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListGymsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_gyms_with_options_async(
        self,
        agent_space: str,
        request: main_models.ListGymsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListGymsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.desired_state):
            query['desiredState'] = request.desired_state
        if not DaraCore.is_null(request.keyword):
            query['keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListGyms',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListGymsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_gyms(
        self,
        agent_space: str,
        request: main_models.ListGymsRequest,
    ) -> main_models.ListGymsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_gyms_with_options(agent_space, request, headers, runtime)

    async def list_gyms_async(
        self,
        agent_space: str,
        request: main_models.ListGymsRequest,
    ) -> main_models.ListGymsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_gyms_with_options_async(agent_space, request, headers, runtime)

    def list_loopie_artifacts_with_options(
        self,
        name: str,
        request: main_models.ListLoopieArtifactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLoopieArtifactsResponse:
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
            action = 'ListLoopieArtifacts',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/artifacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLoopieArtifactsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_loopie_artifacts_with_options_async(
        self,
        name: str,
        request: main_models.ListLoopieArtifactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLoopieArtifactsResponse:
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
            action = 'ListLoopieArtifacts',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/artifacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLoopieArtifactsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_loopie_artifacts(
        self,
        name: str,
        request: main_models.ListLoopieArtifactsRequest,
    ) -> main_models.ListLoopieArtifactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_loopie_artifacts_with_options(name, request, headers, runtime)

    async def list_loopie_artifacts_async(
        self,
        name: str,
        request: main_models.ListLoopieArtifactsRequest,
    ) -> main_models.ListLoopieArtifactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_loopie_artifacts_with_options_async(name, request, headers, runtime)

    def list_loopie_threads_with_options(
        self,
        name: str,
        request: main_models.ListLoopieThreadsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLoopieThreadsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agentspace):
            query['agentspace'] = request.agentspace
        if not DaraCore.is_null(request.include_mission):
            query['includeMission'] = request.include_mission
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.object_id):
            query['objectId'] = request.object_id
        if not DaraCore.is_null(request.object_type):
            query['objectType'] = request.object_type
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.thread_id):
            query['threadId'] = request.thread_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLoopieThreads',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLoopieThreadsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_loopie_threads_with_options_async(
        self,
        name: str,
        request: main_models.ListLoopieThreadsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLoopieThreadsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agentspace):
            query['agentspace'] = request.agentspace
        if not DaraCore.is_null(request.include_mission):
            query['includeMission'] = request.include_mission
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.object_id):
            query['objectId'] = request.object_id
        if not DaraCore.is_null(request.object_type):
            query['objectType'] = request.object_type
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.thread_id):
            query['threadId'] = request.thread_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLoopieThreads',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agents/{DaraURL.percent_encode(name)}/threads',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLoopieThreadsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_loopie_threads(
        self,
        name: str,
        request: main_models.ListLoopieThreadsRequest,
    ) -> main_models.ListLoopieThreadsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_loopie_threads_with_options(name, request, headers, runtime)

    async def list_loopie_threads_async(
        self,
        name: str,
        request: main_models.ListLoopieThreadsRequest,
    ) -> main_models.ListLoopieThreadsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_loopie_threads_with_options_async(name, request, headers, runtime)

    def list_optimization_projects_with_options(
        self,
        agent_space: str,
        request: main_models.ListOptimizationProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOptimizationProjectsResponse:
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
            action = 'ListOptimizationProjects',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOptimizationProjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_optimization_projects_with_options_async(
        self,
        agent_space: str,
        request: main_models.ListOptimizationProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOptimizationProjectsResponse:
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
            action = 'ListOptimizationProjects',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOptimizationProjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_optimization_projects(
        self,
        agent_space: str,
        request: main_models.ListOptimizationProjectsRequest,
    ) -> main_models.ListOptimizationProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_optimization_projects_with_options(agent_space, request, headers, runtime)

    async def list_optimization_projects_async(
        self,
        agent_space: str,
        request: main_models.ListOptimizationProjectsRequest,
    ) -> main_models.ListOptimizationProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_optimization_projects_with_options_async(agent_space, request, headers, runtime)

    def list_optimize_runs_with_options(
        self,
        agent_space: str,
        optimize_task_name: str,
        tmp_req: main_models.ListOptimizeRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOptimizeRunsResponse:
        tmp_req.validate()
        request = main_models.ListOptimizeRunsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filters):
            request.filters_shrink = Utils.array_to_string_with_specified_style(tmp_req.filters, 'filters', 'json')
        query = {}
        if not DaraCore.is_null(request.filters_shrink):
            query['filters'] = request.filters_shrink
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.window_start_time_begin):
            query['windowStartTimeBegin'] = request.window_start_time_begin
        if not DaraCore.is_null(request.window_start_time_end):
            query['windowStartTimeEnd'] = request.window_start_time_end
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOptimizeRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOptimizeRunsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_optimize_runs_with_options_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        tmp_req: main_models.ListOptimizeRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOptimizeRunsResponse:
        tmp_req.validate()
        request = main_models.ListOptimizeRunsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filters):
            request.filters_shrink = Utils.array_to_string_with_specified_style(tmp_req.filters, 'filters', 'json')
        query = {}
        if not DaraCore.is_null(request.filters_shrink):
            query['filters'] = request.filters_shrink
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.window_start_time_begin):
            query['windowStartTimeBegin'] = request.window_start_time_begin
        if not DaraCore.is_null(request.window_start_time_end):
            query['windowStartTimeEnd'] = request.window_start_time_end
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOptimizeRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOptimizeRunsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_optimize_runs(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.ListOptimizeRunsRequest,
    ) -> main_models.ListOptimizeRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_optimize_runs_with_options(agent_space, optimize_task_name, request, headers, runtime)

    async def list_optimize_runs_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.ListOptimizeRunsRequest,
    ) -> main_models.ListOptimizeRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_optimize_runs_with_options_async(agent_space, optimize_task_name, request, headers, runtime)

    def list_optimize_tasks_with_options(
        self,
        agent_space: str,
        request: main_models.ListOptimizeTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOptimizeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.has_active_run):
            query['hasActiveRun'] = request.has_active_run
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name_prefix):
            query['namePrefix'] = request.name_prefix
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOptimizeTasks',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOptimizeTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_optimize_tasks_with_options_async(
        self,
        agent_space: str,
        request: main_models.ListOptimizeTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOptimizeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.has_active_run):
            query['hasActiveRun'] = request.has_active_run
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name_prefix):
            query['namePrefix'] = request.name_prefix
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOptimizeTasks',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOptimizeTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_optimize_tasks(
        self,
        agent_space: str,
        request: main_models.ListOptimizeTasksRequest,
    ) -> main_models.ListOptimizeTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_optimize_tasks_with_options(agent_space, request, headers, runtime)

    async def list_optimize_tasks_async(
        self,
        agent_space: str,
        request: main_models.ListOptimizeTasksRequest,
    ) -> main_models.ListOptimizeTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_optimize_tasks_with_options_async(agent_space, request, headers, runtime)

    def list_pipeline_drafts_with_options(
        self,
        agent_space: str,
        request: main_models.ListPipelineDraftsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPipelineDraftsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_type):
            query['draftType'] = request.draft_type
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
            action = 'ListPipelineDrafts',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPipelineDraftsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_pipeline_drafts_with_options_async(
        self,
        agent_space: str,
        request: main_models.ListPipelineDraftsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPipelineDraftsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_type):
            query['draftType'] = request.draft_type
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
            action = 'ListPipelineDrafts',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPipelineDraftsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_pipeline_drafts(
        self,
        agent_space: str,
        request: main_models.ListPipelineDraftsRequest,
    ) -> main_models.ListPipelineDraftsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_pipeline_drafts_with_options(agent_space, request, headers, runtime)

    async def list_pipeline_drafts_async(
        self,
        agent_space: str,
        request: main_models.ListPipelineDraftsRequest,
    ) -> main_models.ListPipelineDraftsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_pipeline_drafts_with_options_async(agent_space, request, headers, runtime)

    def list_pipeline_runs_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ListPipelineRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPipelineRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.trigger_type):
            query['triggerType'] = request.trigger_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPipelineRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/runs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPipelineRunsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_pipeline_runs_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ListPipelineRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPipelineRunsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.trigger_type):
            query['triggerType'] = request.trigger_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPipelineRuns',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/runs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPipelineRunsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_pipeline_runs(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ListPipelineRunsRequest,
    ) -> main_models.ListPipelineRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_pipeline_runs_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def list_pipeline_runs_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ListPipelineRunsRequest,
    ) -> main_models.ListPipelineRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_pipeline_runs_with_options_async(agent_space, pipeline_name, request, headers, runtime)

    def list_pipelines_with_options(
        self,
        agent_space: str,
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
        if not DaraCore.is_null(request.pipeline_kind):
            query['pipelineKind'] = request.pipeline_kind
        if not DaraCore.is_null(request.pipeline_name):
            query['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.schedule_status):
            query['scheduleStatus'] = request.schedule_status
        if not DaraCore.is_null(request.schedule_type):
            query['scheduleType'] = request.schedule_type
        if not DaraCore.is_null(request.sink_name):
            query['sinkName'] = request.sink_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPipelines',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline',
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
        agent_space: str,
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
        if not DaraCore.is_null(request.pipeline_kind):
            query['pipelineKind'] = request.pipeline_kind
        if not DaraCore.is_null(request.pipeline_name):
            query['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.schedule_status):
            query['scheduleStatus'] = request.schedule_status
        if not DaraCore.is_null(request.schedule_type):
            query['scheduleType'] = request.schedule_type
        if not DaraCore.is_null(request.sink_name):
            query['sinkName'] = request.sink_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPipelines',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline',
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
        agent_space: str,
        request: main_models.ListPipelinesRequest,
    ) -> main_models.ListPipelinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_pipelines_with_options(agent_space, request, headers, runtime)

    async def list_pipelines_async(
        self,
        agent_space: str,
        request: main_models.ListPipelinesRequest,
    ) -> main_models.ListPipelinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_pipelines_with_options_async(agent_space, request, headers, runtime)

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
            version = '2026-05-20',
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
            version = '2026-05-20',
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

    def pause_pipeline_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.PausePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PausePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PausePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/pause',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PausePipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def pause_pipeline_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.PausePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PausePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PausePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/pause',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PausePipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def pause_pipeline(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.PausePipelineRequest,
    ) -> main_models.PausePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.pause_pipeline_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def pause_pipeline_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.PausePipelineRequest,
    ) -> main_models.PausePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.pause_pipeline_with_options_async(agent_space, pipeline_name, request, headers, runtime)

    def preview_pipeline_with_options(
        self,
        agent_space: str,
        request: main_models.PreviewPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PreviewPipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/preview',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def preview_pipeline_with_options_async(
        self,
        agent_space: str,
        request: main_models.PreviewPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.pipeline):
            body['pipeline'] = request.pipeline
        if not DaraCore.is_null(request.source):
            body['source'] = request.source
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PreviewPipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/preview',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def preview_pipeline(
        self,
        agent_space: str,
        request: main_models.PreviewPipelineRequest,
    ) -> main_models.PreviewPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.preview_pipeline_with_options(agent_space, request, headers, runtime)

    async def preview_pipeline_async(
        self,
        agent_space: str,
        request: main_models.PreviewPipelineRequest,
    ) -> main_models.PreviewPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.preview_pipeline_with_options_async(agent_space, request, headers, runtime)

    def put_pipeline_draft_with_options(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.PutPipelineDraftRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PutPipelineDraftResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.draft_type):
            body['draftType'] = request.draft_type
        if not DaraCore.is_null(request.payload):
            body['payload'] = request.payload
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.summary):
            body['summary'] = request.summary
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PutPipelineDraft',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts/{DaraURL.percent_encode(draft_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PutPipelineDraftResponse(),
            self.call_api(params, req, runtime)
        )

    async def put_pipeline_draft_with_options_async(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.PutPipelineDraftRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PutPipelineDraftResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.draft_type):
            body['draftType'] = request.draft_type
        if not DaraCore.is_null(request.payload):
            body['payload'] = request.payload
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.summary):
            body['summary'] = request.summary
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PutPipelineDraft',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline-drafts/{DaraURL.percent_encode(draft_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PutPipelineDraftResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def put_pipeline_draft(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.PutPipelineDraftRequest,
    ) -> main_models.PutPipelineDraftResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.put_pipeline_draft_with_options(agent_space, draft_id, request, headers, runtime)

    async def put_pipeline_draft_async(
        self,
        agent_space: str,
        draft_id: str,
        request: main_models.PutPipelineDraftRequest,
    ) -> main_models.PutPipelineDraftResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.put_pipeline_draft_with_options_async(agent_space, draft_id, request, headers, runtime)

    def remove_audit_conversion_source_with_options(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.RemoveAuditConversionSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveAuditConversionSourceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RemoveAuditConversionSource',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/audit/sources/{DaraURL.percent_encode(type)}/{DaraURL.percent_encode(instance_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'none'
        )
        return DaraCore.from_map(
            main_models.RemoveAuditConversionSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_audit_conversion_source_with_options_async(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.RemoveAuditConversionSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveAuditConversionSourceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RemoveAuditConversionSource',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/audit/sources/{DaraURL.percent_encode(type)}/{DaraURL.percent_encode(instance_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'none'
        )
        return DaraCore.from_map(
            main_models.RemoveAuditConversionSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_audit_conversion_source(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.RemoveAuditConversionSourceRequest,
    ) -> main_models.RemoveAuditConversionSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_audit_conversion_source_with_options(agent_space, type, instance_id, request, headers, runtime)

    async def remove_audit_conversion_source_async(
        self,
        agent_space: str,
        type: str,
        instance_id: str,
        request: main_models.RemoveAuditConversionSourceRequest,
    ) -> main_models.RemoveAuditConversionSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_audit_conversion_source_with_options_async(agent_space, type, instance_id, request, headers, runtime)

    def resume_pipeline_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ResumePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResumePipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ResumePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/resume',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResumePipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def resume_pipeline_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ResumePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResumePipelineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ResumePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/resume',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResumePipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def resume_pipeline(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ResumePipelineRequest,
    ) -> main_models.ResumePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.resume_pipeline_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def resume_pipeline_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.ResumePipelineRequest,
    ) -> main_models.ResumePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.resume_pipeline_with_options_async(agent_space, pipeline_name, request, headers, runtime)

    def run_pipeline_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.RunPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RunPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.backfill):
            body['backfill'] = request.backfill
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.output):
            body['output'] = request.output
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RunPipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/run',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RunPipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def run_pipeline_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.RunPipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RunPipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.backfill):
            body['backfill'] = request.backfill
        if not DaraCore.is_null(request.from_time):
            body['fromTime'] = request.from_time
        if not DaraCore.is_null(request.output):
            body['output'] = request.output
        if not DaraCore.is_null(request.to_time):
            body['toTime'] = request.to_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RunPipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/run',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RunPipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def run_pipeline(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.RunPipelineRequest,
    ) -> main_models.RunPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.run_pipeline_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def run_pipeline_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.RunPipelineRequest,
    ) -> main_models.RunPipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.run_pipeline_with_options_async(agent_space, pipeline_name, request, headers, runtime)

    def search_context_with_options(
        self,
        agent_space: str,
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
        if not DaraCore.is_null(request.include_inactive):
            body['includeInactive'] = request.include_inactive
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.retrieval_option):
            body['retrievalOption'] = request.retrieval_option
        if not DaraCore.is_null(request.scope):
            body['scope'] = request.scope
        if not DaraCore.is_null(request.strategy_ids):
            body['strategyIds'] = request.strategy_ids
        if not DaraCore.is_null(request.threshold):
            body['threshold'] = request.threshold
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SearchContext',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/search',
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
        agent_space: str,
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
        if not DaraCore.is_null(request.include_inactive):
            body['includeInactive'] = request.include_inactive
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.retrieval_option):
            body['retrievalOption'] = request.retrieval_option
        if not DaraCore.is_null(request.scope):
            body['scope'] = request.scope
        if not DaraCore.is_null(request.strategy_ids):
            body['strategyIds'] = request.strategy_ids
        if not DaraCore.is_null(request.threshold):
            body['threshold'] = request.threshold
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SearchContext',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}/context/search',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.SearchContextRequest,
    ) -> main_models.SearchContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.search_context_with_options(agent_space, context_store_name, request, headers, runtime)

    async def search_context_async(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.SearchContextRequest,
    ) -> main_models.SearchContextResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.search_context_with_options_async(agent_space, context_store_name, request, headers, runtime)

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
            version = '2026-05-20',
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
            version = '2026-05-20',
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

    def terminate_pipeline_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.TerminatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TerminatePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TerminatePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/terminate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TerminatePipelineResponse(),
            self.call_api(params, req, runtime)
        )

    async def terminate_pipeline_with_options_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.TerminatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TerminatePipelineResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TerminatePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}/terminate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TerminatePipelineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def terminate_pipeline(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.TerminatePipelineRequest,
    ) -> main_models.TerminatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.terminate_pipeline_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def terminate_pipeline_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.TerminatePipelineRequest,
    ) -> main_models.TerminatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.terminate_pipeline_with_options_async(agent_space, pipeline_name, request, headers, runtime)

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
            version = '2026-05-20',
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
            version = '2026-05-20',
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

    def update_agent_space_with_options(
        self,
        agent_space: str,
        request: main_models.UpdateAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAgentSpaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.cms_workspace):
            body['cmsWorkspace'] = request.cms_workspace
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAgentSpaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_agent_space_with_options_async(
        self,
        agent_space: str,
        request: main_models.UpdateAgentSpaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAgentSpaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.cms_workspace):
            body['cmsWorkspace'] = request.cms_workspace
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAgentSpace',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAgentSpaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_agent_space(
        self,
        agent_space: str,
        request: main_models.UpdateAgentSpaceRequest,
    ) -> main_models.UpdateAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_agent_space_with_options(agent_space, request, headers, runtime)

    async def update_agent_space_async(
        self,
        agent_space: str,
        request: main_models.UpdateAgentSpaceRequest,
    ) -> main_models.UpdateAgentSpaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_agent_space_with_options_async(agent_space, request, headers, runtime)

    def update_context_store_with_options(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.change_note):
            body['changeNote'] = request.change_note
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.expected_runtime_recall_revision):
            body['expectedRuntimeRecallRevision'] = request.expected_runtime_recall_revision
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextStore',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateContextStoreResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.change_note):
            body['changeNote'] = request.change_note
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.context_type):
            body['contextType'] = request.context_type
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.expected_runtime_recall_revision):
            body['expectedRuntimeRecallRevision'] = request.expected_runtime_recall_revision
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateContextStore',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/contextstore/{DaraURL.percent_encode(context_store_name)}',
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
        agent_space: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
    ) -> main_models.UpdateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_context_store_with_options(agent_space, context_store_name, request, headers, runtime)

    async def update_context_store_async(
        self,
        agent_space: str,
        context_store_name: str,
        request: main_models.UpdateContextStoreRequest,
    ) -> main_models.UpdateContextStoreResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_context_store_with_options_async(agent_space, context_store_name, request, headers, runtime)

    def update_dataset_with_options(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDatasetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.renames):
            body['renames'] = request.renames
        if not DaraCore.is_null(request.schema):
            body['schema'] = request.schema
        if not DaraCore.is_null(request.ttl_days):
            body['ttlDays'] = request.ttl_days
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDataset',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}',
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
        agent_space: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDatasetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.renames):
            body['renames'] = request.renames
        if not DaraCore.is_null(request.schema):
            body['schema'] = request.schema
        if not DaraCore.is_null(request.ttl_days):
            body['ttlDays'] = request.ttl_days
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDataset',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/dataset/{DaraURL.percent_encode(dataset_name)}',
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
        agent_space: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
    ) -> main_models.UpdateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_dataset_with_options(agent_space, dataset_name, request, headers, runtime)

    async def update_dataset_async(
        self,
        agent_space: str,
        dataset_name: str,
        request: main_models.UpdateDatasetRequest,
    ) -> main_models.UpdateDatasetResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_dataset_with_options_async(agent_space, dataset_name, request, headers, runtime)

    def update_evaluation_run_with_options(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.UpdateEvaluationRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluationRunResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluationRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/run/{DaraURL.percent_encode(run_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluationRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_evaluation_run_with_options_async(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.UpdateEvaluationRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluationRunResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluationRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}/run/{DaraURL.percent_encode(run_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluationRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_evaluation_run(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.UpdateEvaluationRunRequest,
    ) -> main_models.UpdateEvaluationRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_evaluation_run_with_options(agent_space, task_id, run_id, request, headers, runtime)

    async def update_evaluation_run_async(
        self,
        agent_space: str,
        task_id: str,
        run_id: str,
        request: main_models.UpdateEvaluationRunRequest,
    ) -> main_models.UpdateEvaluationRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_evaluation_run_with_options_async(agent_space, task_id, run_id, request, headers, runtime)

    def update_evaluation_task_with_options(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.UpdateEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluationTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.data_filter):
            body['dataFilter'] = request.data_filter
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.run_strategies):
            body['runStrategies'] = request.run_strategies
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluationTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_evaluation_task_with_options_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.UpdateEvaluationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluationTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.data_filter):
            body['dataFilter'] = request.data_filter
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.run_strategies):
            body['runStrategies'] = request.run_strategies
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluationTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluation-task/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(task_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluationTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_evaluation_task(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.UpdateEvaluationTaskRequest,
    ) -> main_models.UpdateEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_evaluation_task_with_options(agent_space, task_id, request, headers, runtime)

    async def update_evaluation_task_async(
        self,
        agent_space: str,
        task_id: str,
        request: main_models.UpdateEvaluationTaskRequest,
    ) -> main_models.UpdateEvaluationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_evaluation_task_with_options_async(agent_space, task_id, request, headers, runtime)

    def update_evaluator_with_options(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.annotations):
            body['annotations'] = request.annotations
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.create_version):
            body['createVersion'] = request.create_version
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.properties):
            body['properties'] = request.properties
        if not DaraCore.is_null(request.skills):
            body['skills'] = request.skills
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.version_description):
            body['versionDescription'] = request.version_description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluatorResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_evaluator_with_options_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluatorResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.annotations):
            body['annotations'] = request.annotations
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.create_version):
            body['createVersion'] = request.create_version
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.properties):
            body['properties'] = request.properties
        if not DaraCore.is_null(request.skills):
            body['skills'] = request.skills
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.version_description):
            body['versionDescription'] = request.version_description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluator',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluatorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_evaluator(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorRequest,
    ) -> main_models.UpdateEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_evaluator_with_options(agent_space, name, request, headers, runtime)

    async def update_evaluator_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorRequest,
    ) -> main_models.UpdateEvaluatorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_evaluator_with_options_async(agent_space, name, request, headers, runtime)

    def update_evaluator_skill_with_options(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.evaluator_version):
            body['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluatorSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_evaluator_skill_with_options_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateEvaluatorSkillRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluatorSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_space):
            query['agentSpace'] = request.agent_space
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.evaluator_version):
            body['evaluatorVersion'] = request.evaluator_version
        if not DaraCore.is_null(request.files):
            body['files'] = request.files
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluatorSkill',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluator/{DaraURL.percent_encode(name)}/skill/{DaraURL.percent_encode(skill_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluatorSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_evaluator_skill(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateEvaluatorSkillRequest,
    ) -> main_models.UpdateEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_evaluator_skill_with_options(name, skill_name, request, headers, runtime)

    async def update_evaluator_skill_async(
        self,
        name: str,
        skill_name: str,
        request: main_models.UpdateEvaluatorSkillRequest,
    ) -> main_models.UpdateEvaluatorSkillResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_evaluator_skill_with_options_async(name, skill_name, request, headers, runtime)

    def update_evaluator_version_status_with_options(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorVersionStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluatorVersionStatusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.expected_status):
            body['expectedStatus'] = request.expected_status
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.version_description):
            body['versionDescription'] = request.version_description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluatorVersionStatus',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}/version-status',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluatorVersionStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_evaluator_version_status_with_options_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorVersionStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEvaluatorVersionStatusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.expected_status):
            body['expectedStatus'] = request.expected_status
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        if not DaraCore.is_null(request.version_description):
            body['versionDescription'] = request.version_description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEvaluatorVersionStatus',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/evaluators/{DaraURL.percent_encode(agent_space)}/{DaraURL.percent_encode(name)}/version-status',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEvaluatorVersionStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_evaluator_version_status(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorVersionStatusRequest,
    ) -> main_models.UpdateEvaluatorVersionStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_evaluator_version_status_with_options(agent_space, name, request, headers, runtime)

    async def update_evaluator_version_status_async(
        self,
        agent_space: str,
        name: str,
        request: main_models.UpdateEvaluatorVersionStatusRequest,
    ) -> main_models.UpdateEvaluatorVersionStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_evaluator_version_status_with_options_async(agent_space, name, request, headers, runtime)

    def update_experiment_plan_with_options(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.UpdateExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateExperimentPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.dataset_id):
            body['datasetId'] = request.dataset_id
        if not DaraCore.is_null(request.dataset_project):
            body['datasetProject'] = request.dataset_project
        if not DaraCore.is_null(request.dataset_version):
            body['datasetVersion'] = request.dataset_version
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.experiment_type):
            body['experimentType'] = request.experiment_type
        if not DaraCore.is_null(request.experiments):
            body['experiments'] = request.experiments
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.plan_name):
            body['planName'] = request.plan_name
        if not DaraCore.is_null(request.query_sql):
            body['querySql'] = request.query_sql
        if not DaraCore.is_null(request.selected_item_ids):
            body['selectedItemIds'] = request.selected_item_ids
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans/{DaraURL.percent_encode(plan_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateExperimentPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_experiment_plan_with_options_async(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.UpdateExperimentPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateExperimentPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.dataset_id):
            body['datasetId'] = request.dataset_id
        if not DaraCore.is_null(request.dataset_project):
            body['datasetProject'] = request.dataset_project
        if not DaraCore.is_null(request.dataset_version):
            body['datasetVersion'] = request.dataset_version
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.evaluators):
            body['evaluators'] = request.evaluators
        if not DaraCore.is_null(request.experiment_type):
            body['experimentType'] = request.experiment_type
        if not DaraCore.is_null(request.experiments):
            body['experiments'] = request.experiments
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.pipeline_name):
            body['pipelineName'] = request.pipeline_name
        if not DaraCore.is_null(request.plan_name):
            body['planName'] = request.plan_name
        if not DaraCore.is_null(request.query_sql):
            body['querySql'] = request.query_sql
        if not DaraCore.is_null(request.selected_item_ids):
            body['selectedItemIds'] = request.selected_item_ids
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateExperimentPlan',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experiments/{DaraURL.percent_encode(agent_space)}/plans/{DaraURL.percent_encode(plan_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateExperimentPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_experiment_plan(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.UpdateExperimentPlanRequest,
    ) -> main_models.UpdateExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_experiment_plan_with_options(agent_space, plan_id, request, headers, runtime)

    async def update_experiment_plan_async(
        self,
        agent_space: str,
        plan_id: str,
        request: main_models.UpdateExperimentPlanRequest,
    ) -> main_models.UpdateExperimentPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_experiment_plan_with_options_async(agent_space, plan_id, request, headers, runtime)

    def update_experiment_run_with_options(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.UpdateExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateExperimentRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.completed_at):
            body['completedAt'] = request.completed_at
        if not DaraCore.is_null(request.completed_tasks):
            body['completedTasks'] = request.completed_tasks
        if not DaraCore.is_null(request.executed_at):
            body['executedAt'] = request.executed_at
        if not DaraCore.is_null(request.failed_tasks):
            body['failedTasks'] = request.failed_tasks
        if not DaraCore.is_null(request.record_name):
            body['recordName'] = request.record_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.total_tasks):
            body['totalTasks'] = request.total_tasks
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records/{DaraURL.percent_encode(record_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateExperimentRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_experiment_run_with_options_async(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.UpdateExperimentRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateExperimentRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.completed_at):
            body['completedAt'] = request.completed_at
        if not DaraCore.is_null(request.completed_tasks):
            body['completedTasks'] = request.completed_tasks
        if not DaraCore.is_null(request.executed_at):
            body['executedAt'] = request.executed_at
        if not DaraCore.is_null(request.failed_tasks):
            body['failedTasks'] = request.failed_tasks
        if not DaraCore.is_null(request.record_name):
            body['recordName'] = request.record_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.total_tasks):
            body['totalTasks'] = request.total_tasks
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateExperimentRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/api/v1/experimentruns/{DaraURL.percent_encode(agent_space)}/records/{DaraURL.percent_encode(record_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateExperimentRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_experiment_run(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.UpdateExperimentRunRequest,
    ) -> main_models.UpdateExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_experiment_run_with_options(agent_space, record_id, request, headers, runtime)

    async def update_experiment_run_async(
        self,
        agent_space: str,
        record_id: str,
        request: main_models.UpdateExperimentRunRequest,
    ) -> main_models.UpdateExperimentRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_experiment_run_with_options_async(agent_space, record_id, request, headers, runtime)

    def update_gym_with_options(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.UpdateGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.desired_state):
            body['desiredState'] = request.desired_state
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateGymResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_gym_with_options_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.UpdateGymRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateGymResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.desired_state):
            body['desiredState'] = request.desired_state
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateGym',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/gyms/{DaraURL.percent_encode(gym_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateGymResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_gym(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.UpdateGymRequest,
    ) -> main_models.UpdateGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_gym_with_options(agent_space, gym_id, request, headers, runtime)

    async def update_gym_async(
        self,
        agent_space: str,
        gym_id: str,
        request: main_models.UpdateGymRequest,
    ) -> main_models.UpdateGymResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_gym_with_options_async(agent_space, gym_id, request, headers, runtime)

    def update_optimization_project_with_options(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.UpdateOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOptimizationProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects/{DaraURL.percent_encode(project_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOptimizationProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_optimization_project_with_options_async(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.UpdateOptimizationProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOptimizationProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOptimizationProject',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizationprojects/{DaraURL.percent_encode(project_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOptimizationProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_optimization_project(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.UpdateOptimizationProjectRequest,
    ) -> main_models.UpdateOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_optimization_project_with_options(agent_space, project_name, request, headers, runtime)

    async def update_optimization_project_async(
        self,
        agent_space: str,
        project_name: str,
        request: main_models.UpdateOptimizationProjectRequest,
    ) -> main_models.UpdateOptimizationProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_optimization_project_with_options_async(agent_space, project_name, request, headers, runtime)

    def update_optimize_run_with_options(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.UpdateOptimizeRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOptimizeRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.extra):
            body['extra'] = request.extra
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOptimizeRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs/{DaraURL.percent_encode(optimize_run_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOptimizeRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_optimize_run_with_options_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.UpdateOptimizeRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOptimizeRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.extra):
            body['extra'] = request.extra
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOptimizeRun',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}/runs/{DaraURL.percent_encode(optimize_run_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOptimizeRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_optimize_run(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.UpdateOptimizeRunRequest,
    ) -> main_models.UpdateOptimizeRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_optimize_run_with_options(agent_space, optimize_task_name, optimize_run_id, request, headers, runtime)

    async def update_optimize_run_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        optimize_run_id: str,
        request: main_models.UpdateOptimizeRunRequest,
    ) -> main_models.UpdateOptimizeRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_optimize_run_with_options_async(agent_space, optimize_task_name, optimize_run_id, request, headers, runtime)

    def update_optimize_task_with_options(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.UpdateOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOptimizeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.expected_update_time):
            body['expectedUpdateTime'] = request.expected_update_time
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOptimizeTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_optimize_task_with_options_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.UpdateOptimizeTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOptimizeTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.expected_update_time):
            body['expectedUpdateTime'] = request.expected_update_time
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOptimizeTask',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/optimizetasks/{DaraURL.percent_encode(optimize_task_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOptimizeTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_optimize_task(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.UpdateOptimizeTaskRequest,
    ) -> main_models.UpdateOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_optimize_task_with_options(agent_space, optimize_task_name, request, headers, runtime)

    async def update_optimize_task_async(
        self,
        agent_space: str,
        optimize_task_name: str,
        request: main_models.UpdateOptimizeTaskRequest,
    ) -> main_models.UpdateOptimizeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_optimize_task_with_options_async(agent_space, optimize_task_name, request, headers, runtime)

    def update_pipeline_with_options(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePipelineResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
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
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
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
        agent_space: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePipelineResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['clientToken'] = request.client_token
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
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdatePipeline',
            version = '2026-05-20',
            protocol = 'HTTPS',
            pathname = f'/agentspace/{DaraURL.percent_encode(agent_space)}/pipeline/{DaraURL.percent_encode(pipeline_name)}',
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
        agent_space: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
    ) -> main_models.UpdatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_pipeline_with_options(agent_space, pipeline_name, request, headers, runtime)

    async def update_pipeline_async(
        self,
        agent_space: str,
        pipeline_name: str,
        request: main_models.UpdatePipelineRequest,
    ) -> main_models.UpdatePipelineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_pipeline_with_options_async(agent_space, pipeline_name, request, headers, runtime)
