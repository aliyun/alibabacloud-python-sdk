# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_qwenb2bmed20261218 import models as main_models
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
        self._product_id = 'QwenB2BMed'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('qwenb2bmed', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def medical_agent_chat_with_sse(
        self,
        request: main_models.MedicalAgentChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> Generator[main_models.MedicalAgentChatResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalAgentChat',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/medicalQa',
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
                    main_models.MedicalAgentChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def medical_agent_chat_with_sse_async(
        self,
        request: main_models.MedicalAgentChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.MedicalAgentChatResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalAgentChat',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/medicalQa',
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
                    main_models.MedicalAgentChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def medical_agent_chat_with_options(
        self,
        request: main_models.MedicalAgentChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.MedicalAgentChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalAgentChat',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/medicalQa',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MedicalAgentChatResponse(),
            self.call_api(params, req, runtime)
        )

    async def medical_agent_chat_with_options_async(
        self,
        request: main_models.MedicalAgentChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.MedicalAgentChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalAgentChat',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/medicalQa',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MedicalAgentChatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def medical_agent_chat(
        self,
        request: main_models.MedicalAgentChatRequest,
    ) -> main_models.MedicalAgentChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.medical_agent_chat_with_options(request, headers, runtime)

    async def medical_agent_chat_async(
        self,
        request: main_models.MedicalAgentChatRequest,
    ) -> main_models.MedicalAgentChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.medical_agent_chat_with_options_async(request, headers, runtime)

    def medical_model_inference_with_sse(
        self,
        request: main_models.MedicalModelInferenceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> Generator[main_models.MedicalModelInferenceResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalModelInference',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/directModel',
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
                    main_models.MedicalModelInferenceResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def medical_model_inference_with_sse_async(
        self,
        request: main_models.MedicalModelInferenceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.MedicalModelInferenceResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalModelInference',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/directModel',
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
                    main_models.MedicalModelInferenceResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def medical_model_inference_with_options(
        self,
        request: main_models.MedicalModelInferenceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.MedicalModelInferenceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalModelInference',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/directModel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MedicalModelInferenceResponse(),
            self.call_api(params, req, runtime)
        )

    async def medical_model_inference_with_options_async(
        self,
        request: main_models.MedicalModelInferenceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.MedicalModelInferenceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['appId'] = request.app_id
        if not DaraCore.is_null(request.app_scene):
            body['appScene'] = request.app_scene
        if not DaraCore.is_null(request.history_owner):
            body['historyOwner'] = request.history_owner
        if not DaraCore.is_null(request.request_id):
            body['requestId'] = request.request_id
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.user_info):
            body['userInfo'] = request.user_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'MedicalModelInference',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/directModel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MedicalModelInferenceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def medical_model_inference(
        self,
        request: main_models.MedicalModelInferenceRequest,
    ) -> main_models.MedicalModelInferenceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.medical_model_inference_with_options(request, headers, runtime)

    async def medical_model_inference_async(
        self,
        request: main_models.MedicalModelInferenceRequest,
    ) -> main_models.MedicalModelInferenceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.medical_model_inference_with_options_async(request, headers, runtime)

    def open_service_with_options(
        self,
        request: main_models.OpenServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenService',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/medical/openService',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_service_with_options_async(
        self,
        request: main_models.OpenServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenService',
            version = '2026-12-18',
            protocol = 'HTTPS',
            pathname = f'/v1/api/medical/openService',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_service(
        self,
        request: main_models.OpenServiceRequest,
    ) -> main_models.OpenServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.open_service_with_options(request, headers, runtime)

    async def open_service_async(
        self,
        request: main_models.OpenServiceRequest,
    ) -> main_models.OpenServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.open_service_with_options_async(request, headers, runtime)
