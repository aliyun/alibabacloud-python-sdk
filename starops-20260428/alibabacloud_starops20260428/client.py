# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_starops20260428 import models as main_models
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.runtime import RuntimeOptions
from darabonba.url import Url as DaraURL
from darabonba.utils.stream import Stream as DaraStream

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'STAROps'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('starops', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def create_artifact_upload_token_with_options(
        self,
        name: str,
        request: main_models.CreateArtifactUploadTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateArtifactUploadTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateArtifactUploadToken',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifacts/uploadToken',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateArtifactUploadTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_artifact_upload_token_with_options_async(
        self,
        name: str,
        request: main_models.CreateArtifactUploadTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateArtifactUploadTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateArtifactUploadToken',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifacts/uploadToken',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateArtifactUploadTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_artifact_upload_token(
        self,
        name: str,
        request: main_models.CreateArtifactUploadTokenRequest,
    ) -> main_models.CreateArtifactUploadTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_artifact_upload_token_with_options(name, request, headers, runtime)

    async def create_artifact_upload_token_async(
        self,
        name: str,
        request: main_models.CreateArtifactUploadTokenRequest,
    ) -> main_models.CreateArtifactUploadTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_artifact_upload_token_with_options_async(name, request, headers, runtime)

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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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

    def create_digital_employee_with_options(
        self,
        request: main_models.CreateDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDigitalEmployeeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.channel):
            body['channel'] = request.channel
        if not DaraCore.is_null(request.default_rule):
            body['defaultRule'] = request.default_rule
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.knowledges):
            body['knowledges'] = request.knowledges
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.sandbox_network_policy):
            body['sandboxNetworkPolicy'] = request.sandbox_network_policy
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.tool_policy):
            body['toolPolicy'] = request.tool_policy
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDigitalEmployee',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDigitalEmployeeResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_digital_employee_with_options_async(
        self,
        request: main_models.CreateDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDigitalEmployeeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.channel):
            body['channel'] = request.channel
        if not DaraCore.is_null(request.default_rule):
            body['defaultRule'] = request.default_rule
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.knowledges):
            body['knowledges'] = request.knowledges
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.sandbox_network_policy):
            body['sandboxNetworkPolicy'] = request.sandbox_network_policy
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.tool_policy):
            body['toolPolicy'] = request.tool_policy
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDigitalEmployee',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDigitalEmployeeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_digital_employee(
        self,
        request: main_models.CreateDigitalEmployeeRequest,
    ) -> main_models.CreateDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_digital_employee_with_options(request, headers, runtime)

    async def create_digital_employee_async(
        self,
        request: main_models.CreateDigitalEmployeeRequest,
    ) -> main_models.CreateDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_digital_employee_with_options_async(request, headers, runtime)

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
            version = '2026-04-28',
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
            version = '2026-04-28',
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

    def create_mcp_service_with_options(
        self,
        name: str,
        request: main_models.CreateMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMcpServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.connection):
            body['connection'] = request.connection
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.mcp_service_name):
            body['mcpServiceName'] = request.mcp_service_name
        if not DaraCore.is_null(request.network):
            body['network'] = request.network
        if not DaraCore.is_null(request.tools):
            body['tools'] = request.tools
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMcpServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_mcp_service_with_options_async(
        self,
        name: str,
        request: main_models.CreateMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMcpServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.connection):
            body['connection'] = request.connection
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.mcp_service_name):
            body['mcpServiceName'] = request.mcp_service_name
        if not DaraCore.is_null(request.network):
            body['network'] = request.network
        if not DaraCore.is_null(request.tools):
            body['tools'] = request.tools
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMcpServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_mcp_service(
        self,
        name: str,
        request: main_models.CreateMcpServiceRequest,
    ) -> main_models.CreateMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_mcp_service_with_options(name, request, headers, runtime)

    async def create_mcp_service_async(
        self,
        name: str,
        request: main_models.CreateMcpServiceRequest,
    ) -> main_models.CreateMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_mcp_service_with_options_async(name, request, headers, runtime)

    def create_mission_with_options(
        self,
        request: main_models.CreateMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMissionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.blueprint):
            body['blueprint'] = request.blueprint
        if not DaraCore.is_null(request.configuration):
            body['configuration'] = request.configuration
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.notification):
            body['notification'] = request.notification
        if not DaraCore.is_null(request.notification_policy):
            body['notificationPolicy'] = request.notification_policy
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMissionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_mission_with_options_async(
        self,
        request: main_models.CreateMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMissionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.blueprint):
            body['blueprint'] = request.blueprint
        if not DaraCore.is_null(request.configuration):
            body['configuration'] = request.configuration
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.notification):
            body['notification'] = request.notification
        if not DaraCore.is_null(request.notification_policy):
            body['notificationPolicy'] = request.notification_policy
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMissionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_mission(
        self,
        request: main_models.CreateMissionRequest,
    ) -> main_models.CreateMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_mission_with_options(request, headers, runtime)

    async def create_mission_async(
        self,
        request: main_models.CreateMissionRequest,
    ) -> main_models.CreateMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_mission_with_options_async(request, headers, runtime)

    def create_satellite_with_options(
        self,
        name: str,
        request: main_models.CreateSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSatelliteResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.satellite_name):
            body['satelliteName'] = request.satellite_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSatelliteResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_satellite_with_options_async(
        self,
        name: str,
        request: main_models.CreateSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSatelliteResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.satellite_name):
            body['satelliteName'] = request.satellite_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSatelliteResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_satellite(
        self,
        name: str,
        request: main_models.CreateSatelliteRequest,
    ) -> main_models.CreateSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_satellite_with_options(name, request, headers, runtime)

    async def create_satellite_async(
        self,
        name: str,
        request: main_models.CreateSatelliteRequest,
    ) -> main_models.CreateSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_satellite_with_options_async(name, request, headers, runtime)

    def create_satellite_extension_with_options(
        self,
        name: str,
        satellite_id: str,
        request: main_models.CreateSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSatelliteExtensionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.default_tool_mode):
            body['defaultToolMode'] = request.default_tool_mode
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.extension_name):
            body['extensionName'] = request.extension_name
        if not DaraCore.is_null(request.mcp):
            body['mcp'] = request.mcp
        if not DaraCore.is_null(request.tool_policies):
            body['toolPolicies'] = request.tool_policies
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extensions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSatelliteExtensionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_satellite_extension_with_options_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.CreateSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSatelliteExtensionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.default_tool_mode):
            body['defaultToolMode'] = request.default_tool_mode
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.extension_name):
            body['extensionName'] = request.extension_name
        if not DaraCore.is_null(request.mcp):
            body['mcp'] = request.mcp
        if not DaraCore.is_null(request.tool_policies):
            body['toolPolicies'] = request.tool_policies
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extensions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSatelliteExtensionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_satellite_extension(
        self,
        name: str,
        satellite_id: str,
        request: main_models.CreateSatelliteExtensionRequest,
    ) -> main_models.CreateSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_satellite_extension_with_options(name, satellite_id, request, headers, runtime)

    async def create_satellite_extension_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.CreateSatelliteExtensionRequest,
    ) -> main_models.CreateSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_satellite_extension_with_options_async(name, satellite_id, request, headers, runtime)

    def create_thread_with_options(
        self,
        name: str,
        request: main_models.CreateThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateThreadResponse:
        request.validate()
        body = {}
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
            action = 'CreateThread',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateThreadResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_thread_with_options_async(
        self,
        name: str,
        request: main_models.CreateThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateThreadResponse:
        request.validate()
        body = {}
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
            action = 'CreateThread',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateThreadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_thread(
        self,
        name: str,
        request: main_models.CreateThreadRequest,
    ) -> main_models.CreateThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_thread_with_options(name, request, headers, runtime)

    async def create_thread_async(
        self,
        name: str,
        request: main_models.CreateThreadRequest,
    ) -> main_models.CreateThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_thread_with_options_async(name, request, headers, runtime)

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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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

    def delete_digital_employee_umodel_common_schema_ref_with_options(
        self,
        name: str,
        group: str,
        request: main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDigitalEmployeeUmodelCommonSchemaRef',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel/commonSchemaRefs/{DaraURL.percent_encode(group)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_digital_employee_umodel_common_schema_ref_with_options_async(
        self,
        name: str,
        group: str,
        request: main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteDigitalEmployeeUmodelCommonSchemaRef',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel/commonSchemaRefs/{DaraURL.percent_encode(group)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_digital_employee_umodel_common_schema_ref(
        self,
        name: str,
        group: str,
        request: main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefRequest,
    ) -> main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_digital_employee_umodel_common_schema_ref_with_options(name, group, request, headers, runtime)

    async def delete_digital_employee_umodel_common_schema_ref_async(
        self,
        name: str,
        group: str,
        request: main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefRequest,
    ) -> main_models.DeleteDigitalEmployeeUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_digital_employee_umodel_common_schema_ref_with_options_async(name, group, request, headers, runtime)

    def delete_mcp_service_with_options(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.DeleteMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMcpServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService/{DaraURL.percent_encode(mcp_service_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMcpServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_mcp_service_with_options_async(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.DeleteMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMcpServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService/{DaraURL.percent_encode(mcp_service_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMcpServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_mcp_service(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.DeleteMcpServiceRequest,
    ) -> main_models.DeleteMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_mcp_service_with_options(name, mcp_service_name, request, headers, runtime)

    async def delete_mcp_service_async(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.DeleteMcpServiceRequest,
    ) -> main_models.DeleteMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_mcp_service_with_options_async(name, mcp_service_name, request, headers, runtime)

    def delete_mission_with_options(
        self,
        name: str,
        request: main_models.DeleteMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMissionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMissionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_mission_with_options_async(
        self,
        name: str,
        request: main_models.DeleteMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMissionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMissionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_mission(
        self,
        name: str,
        request: main_models.DeleteMissionRequest,
    ) -> main_models.DeleteMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_mission_with_options(name, request, headers, runtime)

    async def delete_mission_async(
        self,
        name: str,
        request: main_models.DeleteMissionRequest,
    ) -> main_models.DeleteMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_mission_with_options_async(name, request, headers, runtime)

    def delete_satellite_with_options(
        self,
        name: str,
        satellite_id: str,
        request: main_models.DeleteSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSatelliteResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSatelliteResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_satellite_with_options_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.DeleteSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSatelliteResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSatelliteResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_satellite(
        self,
        name: str,
        satellite_id: str,
        request: main_models.DeleteSatelliteRequest,
    ) -> main_models.DeleteSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_satellite_with_options(name, satellite_id, request, headers, runtime)

    async def delete_satellite_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.DeleteSatelliteRequest,
    ) -> main_models.DeleteSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_satellite_with_options_async(name, satellite_id, request, headers, runtime)

    def delete_satellite_extension_with_options(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.DeleteSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSatelliteExtensionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSatelliteExtensionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_satellite_extension_with_options_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.DeleteSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSatelliteExtensionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSatelliteExtensionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_satellite_extension(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.DeleteSatelliteExtensionRequest,
    ) -> main_models.DeleteSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_satellite_extension_with_options(name, satellite_id, extension_name, request, headers, runtime)

    async def delete_satellite_extension_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.DeleteSatelliteExtensionRequest,
    ) -> main_models.DeleteSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_satellite_extension_with_options_async(name, satellite_id, extension_name, request, headers, runtime)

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
            version = '2026-04-28',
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
            version = '2026-04-28',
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

    def fetch_remote_mcp_tools_with_options(
        self,
        request: main_models.FetchRemoteMcpToolsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.FetchRemoteMcpToolsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.connection):
            body['connection'] = request.connection
        if not DaraCore.is_null(request.network):
            body['network'] = request.network
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FetchRemoteMcpTools',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mcptools',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FetchRemoteMcpToolsResponse(),
            self.call_api(params, req, runtime)
        )

    async def fetch_remote_mcp_tools_with_options_async(
        self,
        request: main_models.FetchRemoteMcpToolsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.FetchRemoteMcpToolsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.connection):
            body['connection'] = request.connection
        if not DaraCore.is_null(request.network):
            body['network'] = request.network
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FetchRemoteMcpTools',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mcptools',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FetchRemoteMcpToolsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def fetch_remote_mcp_tools(
        self,
        request: main_models.FetchRemoteMcpToolsRequest,
    ) -> main_models.FetchRemoteMcpToolsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.fetch_remote_mcp_tools_with_options(request, headers, runtime)

    async def fetch_remote_mcp_tools_async(
        self,
        request: main_models.FetchRemoteMcpToolsRequest,
    ) -> main_models.FetchRemoteMcpToolsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.fetch_remote_mcp_tools_with_options_async(request, headers, runtime)

    def fetch_satellite_extension_tools_with_options(
        self,
        name: str,
        satellite_id: str,
        request: main_models.FetchSatelliteExtensionToolsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.FetchSatelliteExtensionToolsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.mcp):
            body['mcp'] = request.mcp
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FetchSatelliteExtensionTools',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extensionTools',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FetchSatelliteExtensionToolsResponse(),
            self.call_api(params, req, runtime)
        )

    async def fetch_satellite_extension_tools_with_options_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.FetchSatelliteExtensionToolsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.FetchSatelliteExtensionToolsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.mcp):
            body['mcp'] = request.mcp
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FetchSatelliteExtensionTools',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extensionTools',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FetchSatelliteExtensionToolsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def fetch_satellite_extension_tools(
        self,
        name: str,
        satellite_id: str,
        request: main_models.FetchSatelliteExtensionToolsRequest,
    ) -> main_models.FetchSatelliteExtensionToolsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.fetch_satellite_extension_tools_with_options(name, satellite_id, request, headers, runtime)

    async def fetch_satellite_extension_tools_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.FetchSatelliteExtensionToolsRequest,
    ) -> main_models.FetchSatelliteExtensionToolsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.fetch_satellite_extension_tools_with_options_async(name, satellite_id, request, headers, runtime)

    def get_artifact_with_options(
        self,
        name: str,
        request: main_models.GetArtifactRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetArtifactResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetArtifact',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifact',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'binary'
        )
        res = main_models.GetArtifactResponse()
        tmp = self.call_api(params, req, runtime)
        if not DaraCore.is_null(tmp.get("body")):
            resp_body = DaraStream.to_readable(tmp.get("body"))
            res.body = resp_body
        if not DaraCore.is_null(tmp.get("headers")):
            resp_headers = tmp.get("headers")
            res.headers = Utils.stringify_map_value(resp_headers)
        if not DaraCore.is_null(tmp.get("statusCode")):
            status_code = int(tmp.get("statusCode"))
            res.status_code = status_code
        return res

    async def get_artifact_with_options_async(
        self,
        name: str,
        request: main_models.GetArtifactRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetArtifactResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetArtifact',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifact',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'binary'
        )
        res = main_models.GetArtifactResponse()
        tmp = await self.call_api_async(params, req, runtime)
        if not DaraCore.is_null(tmp.get("body")):
            resp_body = DaraStream.to_readable(tmp.get("body"))
            res.body = resp_body
        if not DaraCore.is_null(tmp.get("headers")):
            resp_headers = tmp.get("headers")
            res.headers = Utils.stringify_map_value(resp_headers)
        if not DaraCore.is_null(tmp.get("statusCode")):
            status_code = int(tmp.get("statusCode"))
            res.status_code = status_code
        return res

    def get_artifact(
        self,
        name: str,
        request: main_models.GetArtifactRequest,
    ) -> main_models.GetArtifactResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_artifact_with_options(name, request, headers, runtime)

    async def get_artifact_async(
        self,
        name: str,
        request: main_models.GetArtifactRequest,
    ) -> main_models.GetArtifactResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_artifact_with_options_async(name, request, headers, runtime)

    def get_artifact_download_url_with_options(
        self,
        name: str,
        request: main_models.GetArtifactDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetArtifactDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetArtifactDownloadUrl',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifacts/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetArtifactDownloadUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_artifact_download_url_with_options_async(
        self,
        name: str,
        request: main_models.GetArtifactDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetArtifactDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.artifact_path):
            query['artifactPath'] = request.artifact_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetArtifactDownloadUrl',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/artifacts/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetArtifactDownloadUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_artifact_download_url(
        self,
        name: str,
        request: main_models.GetArtifactDownloadUrlRequest,
    ) -> main_models.GetArtifactDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_artifact_download_url_with_options(name, request, headers, runtime)

    async def get_artifact_download_url_async(
        self,
        name: str,
        request: main_models.GetArtifactDownloadUrlRequest,
    ) -> main_models.GetArtifactDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_artifact_download_url_with_options_async(name, request, headers, runtime)

    def get_digital_employee_with_options(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployee',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_digital_employee_with_options_async(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployee',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_digital_employee(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeRequest,
    ) -> main_models.GetDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_digital_employee_with_options(name, request, headers, runtime)

    async def get_digital_employee_async(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeRequest,
    ) -> main_models.GetDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_digital_employee_with_options_async(name, request, headers, runtime)

    def get_digital_employee_entity_data_with_options(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeEntityDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeEntityDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployeeEntityData',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/entities/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeEntityDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_digital_employee_entity_data_with_options_async(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeEntityDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeEntityDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployeeEntityData',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/entities/query',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeEntityDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_digital_employee_entity_data(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeEntityDataRequest,
    ) -> main_models.GetDigitalEmployeeEntityDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_digital_employee_entity_data_with_options(name, request, headers, runtime)

    async def get_digital_employee_entity_data_async(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeEntityDataRequest,
    ) -> main_models.GetDigitalEmployeeEntityDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_digital_employee_entity_data_with_options_async(name, request, headers, runtime)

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
            version = '2026-04-28',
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
            version = '2026-04-28',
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

    def get_digital_employee_umodel_with_options(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeUmodelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployeeUmodel',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeUmodelResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_digital_employee_umodel_with_options_async(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDigitalEmployeeUmodelResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetDigitalEmployeeUmodel',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDigitalEmployeeUmodelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_digital_employee_umodel(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeUmodelRequest,
    ) -> main_models.GetDigitalEmployeeUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_digital_employee_umodel_with_options(name, request, headers, runtime)

    async def get_digital_employee_umodel_async(
        self,
        name: str,
        request: main_models.GetDigitalEmployeeUmodelRequest,
    ) -> main_models.GetDigitalEmployeeUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_digital_employee_umodel_with_options_async(name, request, headers, runtime)

    def get_mcp_service_with_options(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.GetMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMcpServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService/{DaraURL.percent_encode(mcp_service_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMcpServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mcp_service_with_options_async(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.GetMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMcpServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService/{DaraURL.percent_encode(mcp_service_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMcpServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mcp_service(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.GetMcpServiceRequest,
    ) -> main_models.GetMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mcp_service_with_options(name, mcp_service_name, request, headers, runtime)

    async def get_mcp_service_async(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.GetMcpServiceRequest,
    ) -> main_models.GetMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mcp_service_with_options_async(name, mcp_service_name, request, headers, runtime)

    def get_mission_with_options(
        self,
        name: str,
        request: main_models.GetMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMissionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMissionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mission_with_options_async(
        self,
        name: str,
        request: main_models.GetMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMissionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMissionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mission(
        self,
        name: str,
        request: main_models.GetMissionRequest,
    ) -> main_models.GetMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mission_with_options(name, request, headers, runtime)

    async def get_mission_async(
        self,
        name: str,
        request: main_models.GetMissionRequest,
    ) -> main_models.GetMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mission_with_options_async(name, request, headers, runtime)

    def get_satellite_with_options(
        self,
        name: str,
        satellite_id: str,
        request: main_models.GetSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSatelliteResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSatelliteResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_satellite_with_options_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.GetSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSatelliteResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSatelliteResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_satellite(
        self,
        name: str,
        satellite_id: str,
        request: main_models.GetSatelliteRequest,
    ) -> main_models.GetSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_satellite_with_options(name, satellite_id, request, headers, runtime)

    async def get_satellite_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.GetSatelliteRequest,
    ) -> main_models.GetSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_satellite_with_options_async(name, satellite_id, request, headers, runtime)

    def get_satellite_extension_with_options(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.GetSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSatelliteExtensionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSatelliteExtensionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_satellite_extension_with_options_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.GetSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSatelliteExtensionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSatelliteExtensionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_satellite_extension(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.GetSatelliteExtensionRequest,
    ) -> main_models.GetSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_satellite_extension_with_options(name, satellite_id, extension_name, request, headers, runtime)

    async def get_satellite_extension_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.GetSatelliteExtensionRequest,
    ) -> main_models.GetSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_satellite_extension_with_options_async(name, satellite_id, extension_name, request, headers, runtime)

    def get_thread_with_options(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetThreadResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetThread',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetThreadResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_thread_with_options_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetThreadResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetThread',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetThreadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_thread(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadRequest,
    ) -> main_models.GetThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_thread_with_options(name, thread_id, request, headers, runtime)

    async def get_thread_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.GetThreadRequest,
    ) -> main_models.GetThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_thread_with_options_async(name, thread_id, request, headers, runtime)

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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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
            version = '2026-04-28',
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

    def list_digital_employees_with_options(
        self,
        tmp_req: main_models.ListDigitalEmployeesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDigitalEmployeesResponse:
        tmp_req.validate()
        request = main_models.ListDigitalEmployeesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.display_name):
            query['displayName'] = request.display_name
        if not DaraCore.is_null(request.employee_type):
            query['employeeType'] = request.employee_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDigitalEmployees',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDigitalEmployeesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_digital_employees_with_options_async(
        self,
        tmp_req: main_models.ListDigitalEmployeesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDigitalEmployeesResponse:
        tmp_req.validate()
        request = main_models.ListDigitalEmployeesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.display_name):
            query['displayName'] = request.display_name
        if not DaraCore.is_null(request.employee_type):
            query['employeeType'] = request.employee_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDigitalEmployees',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDigitalEmployeesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_digital_employees(
        self,
        request: main_models.ListDigitalEmployeesRequest,
    ) -> main_models.ListDigitalEmployeesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_digital_employees_with_options(request, headers, runtime)

    async def list_digital_employees_async(
        self,
        request: main_models.ListDigitalEmployeesRequest,
    ) -> main_models.ListDigitalEmployeesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_digital_employees_with_options_async(request, headers, runtime)

    def list_mcp_services_with_options(
        self,
        name: str,
        request: main_models.ListMcpServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMcpServicesResponse:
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
            action = 'ListMcpServices',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpServices',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMcpServicesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mcp_services_with_options_async(
        self,
        name: str,
        request: main_models.ListMcpServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMcpServicesResponse:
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
            action = 'ListMcpServices',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpServices',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMcpServicesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mcp_services(
        self,
        name: str,
        request: main_models.ListMcpServicesRequest,
    ) -> main_models.ListMcpServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mcp_services_with_options(name, request, headers, runtime)

    async def list_mcp_services_async(
        self,
        name: str,
        request: main_models.ListMcpServicesRequest,
    ) -> main_models.ListMcpServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mcp_services_with_options_async(name, request, headers, runtime)

    def list_missions_with_options(
        self,
        request: main_models.ListMissionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMissionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.digital_employee_name):
            query['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMissions',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/missions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMissionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_missions_with_options_async(
        self,
        request: main_models.ListMissionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMissionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.digital_employee_name):
            query['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMissions',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/missions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMissionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_missions(
        self,
        request: main_models.ListMissionsRequest,
    ) -> main_models.ListMissionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_missions_with_options(request, headers, runtime)

    async def list_missions_async(
        self,
        request: main_models.ListMissionsRequest,
    ) -> main_models.ListMissionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_missions_with_options_async(request, headers, runtime)

    def list_satellite_extensions_with_options(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteExtensionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSatelliteExtensionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListSatelliteExtensions',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extensions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSatelliteExtensionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_satellite_extensions_with_options_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteExtensionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSatelliteExtensionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListSatelliteExtensions',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extensions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSatelliteExtensionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_satellite_extensions(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteExtensionsRequest,
    ) -> main_models.ListSatelliteExtensionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_satellite_extensions_with_options(name, satellite_id, request, headers, runtime)

    async def list_satellite_extensions_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteExtensionsRequest,
    ) -> main_models.ListSatelliteExtensionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_satellite_extensions_with_options_async(name, satellite_id, request, headers, runtime)

    def list_satellite_machines_with_options(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteMachinesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSatelliteMachinesResponse:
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
            action = 'ListSatelliteMachines',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/machines',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSatelliteMachinesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_satellite_machines_with_options_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteMachinesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSatelliteMachinesResponse:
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
            action = 'ListSatelliteMachines',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/machines',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSatelliteMachinesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_satellite_machines(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteMachinesRequest,
    ) -> main_models.ListSatelliteMachinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_satellite_machines_with_options(name, satellite_id, request, headers, runtime)

    async def list_satellite_machines_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.ListSatelliteMachinesRequest,
    ) -> main_models.ListSatelliteMachinesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_satellite_machines_with_options_async(name, satellite_id, request, headers, runtime)

    def list_satellites_with_options(
        self,
        name: str,
        request: main_models.ListSatellitesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSatellitesResponse:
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
            action = 'ListSatellites',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSatellitesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_satellites_with_options_async(
        self,
        name: str,
        request: main_models.ListSatellitesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSatellitesResponse:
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
            action = 'ListSatellites',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSatellitesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_satellites(
        self,
        name: str,
        request: main_models.ListSatellitesRequest,
    ) -> main_models.ListSatellitesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_satellites_with_options(name, request, headers, runtime)

    async def list_satellites_async(
        self,
        name: str,
        request: main_models.ListSatellitesRequest,
    ) -> main_models.ListSatellitesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_satellites_with_options_async(name, request, headers, runtime)

    def list_tasks_with_options(
        self,
        name: str,
        request: main_models.ListTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.blueprint_id):
            query['blueprintId'] = request.blueprint_id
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
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTasks',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tasks_with_options_async(
        self,
        name: str,
        request: main_models.ListTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.blueprint_id):
            query['blueprintId'] = request.blueprint_id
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
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTasks',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tasks(
        self,
        name: str,
        request: main_models.ListTasksRequest,
    ) -> main_models.ListTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_tasks_with_options(name, request, headers, runtime)

    async def list_tasks_async(
        self,
        name: str,
        request: main_models.ListTasksRequest,
    ) -> main_models.ListTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_tasks_with_options_async(name, request, headers, runtime)

    def list_threads_with_options(
        self,
        name: str,
        tmp_req: main_models.ListThreadsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListThreadsResponse:
        tmp_req.validate()
        request = main_models.ListThreadsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['filter'] = request.filter_shrink
        if not DaraCore.is_null(request.include_mission):
            query['includeMission'] = request.include_mission
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.thread_id):
            query['threadId'] = request.thread_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListThreads',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/threads',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListThreadsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_threads_with_options_async(
        self,
        name: str,
        tmp_req: main_models.ListThreadsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListThreadsResponse:
        tmp_req.validate()
        request = main_models.ListThreadsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.filter):
            request.filter_shrink = Utils.array_to_string_with_specified_style(tmp_req.filter, 'filter', 'json')
        query = {}
        if not DaraCore.is_null(request.filter_shrink):
            query['filter'] = request.filter_shrink
        if not DaraCore.is_null(request.include_mission):
            query['includeMission'] = request.include_mission
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.thread_id):
            query['threadId'] = request.thread_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListThreads',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/threads',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListThreadsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_threads(
        self,
        name: str,
        request: main_models.ListThreadsRequest,
    ) -> main_models.ListThreadsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_threads_with_options(name, request, headers, runtime)

    async def list_threads_async(
        self,
        name: str,
        request: main_models.ListThreadsRequest,
    ) -> main_models.ListThreadsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_threads_with_options_async(name, request, headers, runtime)

    def recheck_satellite_extension_with_options(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.RecheckSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RecheckSatelliteExtensionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RecheckSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}/recheck',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RecheckSatelliteExtensionResponse(),
            self.call_api(params, req, runtime)
        )

    async def recheck_satellite_extension_with_options_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.RecheckSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RecheckSatelliteExtensionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RecheckSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}/recheck',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RecheckSatelliteExtensionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def recheck_satellite_extension(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.RecheckSatelliteExtensionRequest,
    ) -> main_models.RecheckSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.recheck_satellite_extension_with_options(name, satellite_id, extension_name, request, headers, runtime)

    async def recheck_satellite_extension_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.RecheckSatelliteExtensionRequest,
    ) -> main_models.RecheckSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.recheck_satellite_extension_with_options_async(name, satellite_id, extension_name, request, headers, runtime)

    def run_mission_task_with_options(
        self,
        name: str,
        blueprint_id: str,
        request: main_models.RunMissionTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RunMissionTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RunMissionTask',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}/blueprint/{DaraURL.percent_encode(blueprint_id)}/run',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RunMissionTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def run_mission_task_with_options_async(
        self,
        name: str,
        blueprint_id: str,
        request: main_models.RunMissionTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RunMissionTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RunMissionTask',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}/blueprint/{DaraURL.percent_encode(blueprint_id)}/run',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RunMissionTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def run_mission_task(
        self,
        name: str,
        blueprint_id: str,
        request: main_models.RunMissionTaskRequest,
    ) -> main_models.RunMissionTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.run_mission_task_with_options(name, blueprint_id, request, headers, runtime)

    async def run_mission_task_async(
        self,
        name: str,
        blueprint_id: str,
        request: main_models.RunMissionTaskRequest,
    ) -> main_models.RunMissionTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.run_mission_task_with_options_async(name, blueprint_id, request, headers, runtime)

    def unbind_satellite_machine_with_options(
        self,
        name: str,
        satellite_id: str,
        machine_id: str,
        request: main_models.UnbindSatelliteMachineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UnbindSatelliteMachineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'UnbindSatelliteMachine',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/machine/{DaraURL.percent_encode(machine_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindSatelliteMachineResponse(),
            self.call_api(params, req, runtime)
        )

    async def unbind_satellite_machine_with_options_async(
        self,
        name: str,
        satellite_id: str,
        machine_id: str,
        request: main_models.UnbindSatelliteMachineRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UnbindSatelliteMachineResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'UnbindSatelliteMachine',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/machine/{DaraURL.percent_encode(machine_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindSatelliteMachineResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def unbind_satellite_machine(
        self,
        name: str,
        satellite_id: str,
        machine_id: str,
        request: main_models.UnbindSatelliteMachineRequest,
    ) -> main_models.UnbindSatelliteMachineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.unbind_satellite_machine_with_options(name, satellite_id, machine_id, request, headers, runtime)

    async def unbind_satellite_machine_async(
        self,
        name: str,
        satellite_id: str,
        machine_id: str,
        request: main_models.UnbindSatelliteMachineRequest,
    ) -> main_models.UnbindSatelliteMachineResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.unbind_satellite_machine_with_options_async(name, satellite_id, machine_id, request, headers, runtime)

    def update_digital_employee_with_options(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDigitalEmployeeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.default_rule):
            body['defaultRule'] = request.default_rule
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.knowledges):
            body['knowledges'] = request.knowledges
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.sandbox_network_policy):
            body['sandboxNetworkPolicy'] = request.sandbox_network_policy
        if not DaraCore.is_null(request.tool_policy):
            body['toolPolicy'] = request.tool_policy
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDigitalEmployee',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee/{DaraURL.percent_encode(name)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDigitalEmployeeResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_digital_employee_with_options_async(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDigitalEmployeeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.default_rule):
            body['defaultRule'] = request.default_rule
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.knowledges):
            body['knowledges'] = request.knowledges
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.sandbox_network_policy):
            body['sandboxNetworkPolicy'] = request.sandbox_network_policy
        if not DaraCore.is_null(request.tool_policy):
            body['toolPolicy'] = request.tool_policy
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDigitalEmployee',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digital-employee/{DaraURL.percent_encode(name)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDigitalEmployeeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_digital_employee(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeRequest,
    ) -> main_models.UpdateDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_digital_employee_with_options(name, request, headers, runtime)

    async def update_digital_employee_async(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeRequest,
    ) -> main_models.UpdateDigitalEmployeeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_digital_employee_with_options_async(name, request, headers, runtime)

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
            version = '2026-04-28',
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
            version = '2026-04-28',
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

    def update_digital_employee_umodel_with_options(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDigitalEmployeeUmodelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDigitalEmployeeUmodel',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDigitalEmployeeUmodelResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_digital_employee_umodel_with_options_async(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeUmodelRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDigitalEmployeeUmodelResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDigitalEmployeeUmodel',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDigitalEmployeeUmodelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_digital_employee_umodel(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeUmodelRequest,
    ) -> main_models.UpdateDigitalEmployeeUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_digital_employee_umodel_with_options(name, request, headers, runtime)

    async def update_digital_employee_umodel_async(
        self,
        name: str,
        request: main_models.UpdateDigitalEmployeeUmodelRequest,
    ) -> main_models.UpdateDigitalEmployeeUmodelResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_digital_employee_umodel_with_options_async(name, request, headers, runtime)

    def update_mcp_service_with_options(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.UpdateMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMcpServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.connection):
            body['connection'] = request.connection
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.network):
            body['network'] = request.network
        if not DaraCore.is_null(request.tools):
            body['tools'] = request.tools
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService/{DaraURL.percent_encode(mcp_service_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMcpServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_mcp_service_with_options_async(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.UpdateMcpServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMcpServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.connection):
            body['connection'] = request.connection
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enable):
            body['enable'] = request.enable
        if not DaraCore.is_null(request.network):
            body['network'] = request.network
        if not DaraCore.is_null(request.tools):
            body['tools'] = request.tools
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMcpService',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/mcpService/{DaraURL.percent_encode(mcp_service_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMcpServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_mcp_service(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.UpdateMcpServiceRequest,
    ) -> main_models.UpdateMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_mcp_service_with_options(name, mcp_service_name, request, headers, runtime)

    async def update_mcp_service_async(
        self,
        name: str,
        mcp_service_name: str,
        request: main_models.UpdateMcpServiceRequest,
    ) -> main_models.UpdateMcpServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_mcp_service_with_options_async(name, mcp_service_name, request, headers, runtime)

    def update_mission_with_options(
        self,
        name: str,
        request: main_models.UpdateMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMissionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.blueprint):
            body['blueprint'] = request.blueprint
        if not DaraCore.is_null(request.configuration):
            body['configuration'] = request.configuration
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.notification):
            body['notification'] = request.notification
        if not DaraCore.is_null(request.notification_policy):
            body['notificationPolicy'] = request.notification_policy
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMissionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_mission_with_options_async(
        self,
        name: str,
        request: main_models.UpdateMissionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMissionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.blueprint):
            body['blueprint'] = request.blueprint
        if not DaraCore.is_null(request.configuration):
            body['configuration'] = request.configuration
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.digital_employee_name):
            body['digitalEmployeeName'] = request.digital_employee_name
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.notification):
            body['notification'] = request.notification
        if not DaraCore.is_null(request.notification_policy):
            body['notificationPolicy'] = request.notification_policy
        if not DaraCore.is_null(request.variables):
            body['variables'] = request.variables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMission',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/mission/{DaraURL.percent_encode(name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMissionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_mission(
        self,
        name: str,
        request: main_models.UpdateMissionRequest,
    ) -> main_models.UpdateMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_mission_with_options(name, request, headers, runtime)

    async def update_mission_async(
        self,
        name: str,
        request: main_models.UpdateMissionRequest,
    ) -> main_models.UpdateMissionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_mission_with_options_async(name, request, headers, runtime)

    def update_satellite_with_options(
        self,
        name: str,
        satellite_id: str,
        request: main_models.UpdateSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSatelliteResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.satellite_name):
            body['satelliteName'] = request.satellite_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSatelliteResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_satellite_with_options_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.UpdateSatelliteRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSatelliteResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.satellite_name):
            body['satelliteName'] = request.satellite_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSatellite',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSatelliteResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_satellite(
        self,
        name: str,
        satellite_id: str,
        request: main_models.UpdateSatelliteRequest,
    ) -> main_models.UpdateSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_satellite_with_options(name, satellite_id, request, headers, runtime)

    async def update_satellite_async(
        self,
        name: str,
        satellite_id: str,
        request: main_models.UpdateSatelliteRequest,
    ) -> main_models.UpdateSatelliteResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_satellite_with_options_async(name, satellite_id, request, headers, runtime)

    def update_satellite_extension_with_options(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.UpdateSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSatelliteExtensionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.default_tool_mode):
            body['defaultToolMode'] = request.default_tool_mode
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.extension_name):
            body['extensionName'] = request.extension_name
        if not DaraCore.is_null(request.mcp):
            body['mcp'] = request.mcp
        if not DaraCore.is_null(request.tool_policies):
            body['toolPolicies'] = request.tool_policies
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSatelliteExtensionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_satellite_extension_with_options_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.UpdateSatelliteExtensionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSatelliteExtensionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.default_tool_mode):
            body['defaultToolMode'] = request.default_tool_mode
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['displayName'] = request.display_name
        if not DaraCore.is_null(request.enabled):
            body['enabled'] = request.enabled
        if not DaraCore.is_null(request.extension_name):
            body['extensionName'] = request.extension_name
        if not DaraCore.is_null(request.mcp):
            body['mcp'] = request.mcp
        if not DaraCore.is_null(request.tool_policies):
            body['toolPolicies'] = request.tool_policies
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSatelliteExtension',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/satellites/{DaraURL.percent_encode(satellite_id)}/extension/{DaraURL.percent_encode(extension_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSatelliteExtensionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_satellite_extension(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.UpdateSatelliteExtensionRequest,
    ) -> main_models.UpdateSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_satellite_extension_with_options(name, satellite_id, extension_name, request, headers, runtime)

    async def update_satellite_extension_async(
        self,
        name: str,
        satellite_id: str,
        extension_name: str,
        request: main_models.UpdateSatelliteExtensionRequest,
    ) -> main_models.UpdateSatelliteExtensionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_satellite_extension_with_options_async(name, satellite_id, extension_name, request, headers, runtime)

    def update_thread_with_options(
        self,
        name: str,
        thread_id: str,
        request: main_models.UpdateThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateThreadResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.title):
            body['title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateThread',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateThreadResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_thread_with_options_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.UpdateThreadRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateThreadResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.attributes):
            body['attributes'] = request.attributes
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.title):
            body['title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateThread',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/thread/{DaraURL.percent_encode(thread_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateThreadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_thread(
        self,
        name: str,
        thread_id: str,
        request: main_models.UpdateThreadRequest,
    ) -> main_models.UpdateThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_thread_with_options(name, thread_id, request, headers, runtime)

    async def update_thread_async(
        self,
        name: str,
        thread_id: str,
        request: main_models.UpdateThreadRequest,
    ) -> main_models.UpdateThreadResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_thread_with_options_async(name, thread_id, request, headers, runtime)

    def upsert_digital_employee_umodel_common_schema_ref_with_options(
        self,
        name: str,
        group: str,
        request: main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpsertDigitalEmployeeUmodelCommonSchemaRef',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel/commonSchemaRefs/{DaraURL.percent_encode(group)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefResponse(),
            self.call_api(params, req, runtime)
        )

    async def upsert_digital_employee_umodel_common_schema_ref_with_options_async(
        self,
        name: str,
        group: str,
        request: main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.version):
            body['version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpsertDigitalEmployeeUmodelCommonSchemaRef',
            version = '2026-04-28',
            protocol = 'HTTPS',
            pathname = f'/digitalEmployee/{DaraURL.percent_encode(name)}/umodel/commonSchemaRefs/{DaraURL.percent_encode(group)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upsert_digital_employee_umodel_common_schema_ref(
        self,
        name: str,
        group: str,
        request: main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefRequest,
    ) -> main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.upsert_digital_employee_umodel_common_schema_ref_with_options(name, group, request, headers, runtime)

    async def upsert_digital_employee_umodel_common_schema_ref_async(
        self,
        name: str,
        group: str,
        request: main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefRequest,
    ) -> main_models.UpsertDigitalEmployeeUmodelCommonSchemaRefResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.upsert_digital_employee_umodel_common_schema_ref_with_options_async(name, group, request, headers, runtime)
