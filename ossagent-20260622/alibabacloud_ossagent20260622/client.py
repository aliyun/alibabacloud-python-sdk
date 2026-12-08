# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_ossagent20260622 import models as main_models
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
        self._product_id = 'OssAgent'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('ossagent', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def chat_with_sse(
        self,
        request: main_models.ChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> Generator[main_models.ChatResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Chat',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/stream',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        sse_resp = self.call_sseapi(params, req, runtime)
        for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = resp.event.data
                yield  DaraCore.from_map(
                    main_models.ChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def chat_with_sse_async(
        self,
        request: main_models.ChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.ChatResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Chat',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/stream',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        sse_resp = self.call_sseapi_async(params, req, runtime)
        async for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = resp.event.data
                yield  DaraCore.from_map(
                    main_models.ChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def chat_with_options(
        self,
        request: main_models.ChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ChatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Chat',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/stream',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.ChatResponse(),
            self.call_api(params, req, runtime)
        )

    async def chat_with_options_async(
        self,
        request: main_models.ChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ChatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.messages):
            body['messages'] = request.messages
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Chat',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/stream',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.ChatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def chat(
        self,
        request: main_models.ChatRequest,
    ) -> main_models.ChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.chat_with_options(request, headers, runtime)

    async def chat_async(
        self,
        request: main_models.ChatRequest,
    ) -> main_models.ChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.chat_with_options_async(request, headers, runtime)

    def confirm_with_sse(
        self,
        request: main_models.ConfirmRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> Generator[main_models.ConfirmResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.confirmed):
            body['confirmed'] = request.confirmed
        if not DaraCore.is_null(request.phase):
            body['phase'] = request.phase
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.tool_calls):
            body['toolCalls'] = request.tool_calls
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Confirm',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/confirm',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        sse_resp = self.call_sseapi(params, req, runtime)
        for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = resp.event.data
                yield  DaraCore.from_map(
                    main_models.ConfirmResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def confirm_with_sse_async(
        self,
        request: main_models.ConfirmRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.ConfirmResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.confirmed):
            body['confirmed'] = request.confirmed
        if not DaraCore.is_null(request.phase):
            body['phase'] = request.phase
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.tool_calls):
            body['toolCalls'] = request.tool_calls
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Confirm',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/confirm',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        sse_resp = self.call_sseapi_async(params, req, runtime)
        async for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = resp.event.data
                yield  DaraCore.from_map(
                    main_models.ConfirmResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def confirm_with_options(
        self,
        request: main_models.ConfirmRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ConfirmResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.confirmed):
            body['confirmed'] = request.confirmed
        if not DaraCore.is_null(request.phase):
            body['phase'] = request.phase
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.tool_calls):
            body['toolCalls'] = request.tool_calls
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Confirm',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/confirm',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.ConfirmResponse(),
            self.call_api(params, req, runtime)
        )

    async def confirm_with_options_async(
        self,
        request: main_models.ConfirmRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ConfirmResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        body = {}
        if not DaraCore.is_null(request.confirmed):
            body['confirmed'] = request.confirmed
        if not DaraCore.is_null(request.phase):
            body['phase'] = request.phase
        if not DaraCore.is_null(request.reason):
            body['reason'] = request.reason
        if not DaraCore.is_null(request.session_id):
            body['sessionId'] = request.session_id
        if not DaraCore.is_null(request.tool_calls):
            body['toolCalls'] = request.tool_calls
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'Confirm',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/confirm',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.ConfirmResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def confirm(
        self,
        request: main_models.ConfirmRequest,
    ) -> main_models.ConfirmResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.confirm_with_options(request, headers, runtime)

    async def confirm_async(
        self,
        request: main_models.ConfirmRequest,
    ) -> main_models.ConfirmResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.confirm_with_options_async(request, headers, runtime)

    def get_credits_quota_with_options(
        self,
        request: main_models.GetCreditsQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCreditsQuotaResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCreditsQuota',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/get_credits_quota.json',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCreditsQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_credits_quota_with_options_async(
        self,
        request: main_models.GetCreditsQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCreditsQuotaResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCreditsQuota',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/get_credits_quota.json',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCreditsQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_credits_quota(
        self,
        request: main_models.GetCreditsQuotaRequest,
    ) -> main_models.GetCreditsQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_credits_quota_with_options(request, headers, runtime)

    async def get_credits_quota_async(
        self,
        request: main_models.GetCreditsQuotaRequest,
    ) -> main_models.GetCreditsQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_credits_quota_with_options_async(request, headers, runtime)

    def get_credits_usage_with_options(
        self,
        request: main_models.GetCreditsUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCreditsUsageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCreditsUsage',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/get_credits_usage.json',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCreditsUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_credits_usage_with_options_async(
        self,
        request: main_models.GetCreditsUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCreditsUsageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCreditsUsage',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/get_credits_usage.json',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCreditsUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_credits_usage(
        self,
        request: main_models.GetCreditsUsageRequest,
    ) -> main_models.GetCreditsUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_credits_usage_with_options(request, headers, runtime)

    async def get_credits_usage_async(
        self,
        request: main_models.GetCreditsUsageRequest,
    ) -> main_models.GetCreditsUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_credits_usage_with_options_async(request, headers, runtime)

    def get_session_content_with_options(
        self,
        request: main_models.GetSessionContentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionContentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        if not DaraCore.is_null(request.session_id):
            query['sessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionContent',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/get_session_content.json',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionContentResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_session_content_with_options_async(
        self,
        request: main_models.GetSessionContentRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionContentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        if not DaraCore.is_null(request.session_id):
            query['sessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionContent',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/get_session_content.json',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionContentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_session_content(
        self,
        request: main_models.GetSessionContentRequest,
    ) -> main_models.GetSessionContentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_session_content_with_options(request, headers, runtime)

    async def get_session_content_async(
        self,
        request: main_models.GetSessionContentRequest,
    ) -> main_models.GetSessionContentResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_session_content_with_options_async(request, headers, runtime)

    def interrupt_with_options(
        self,
        session_id: str,
        request: main_models.InterruptRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.InterruptResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Interrupt',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/interrupt/{DaraURL.percent_encode(session_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.InterruptResponse(),
            self.call_api(params, req, runtime)
        )

    async def interrupt_with_options_async(
        self,
        session_id: str,
        request: main_models.InterruptRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.InterruptResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.env):
            query['env'] = request.env
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Interrupt',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/chat/interrupt/{DaraURL.percent_encode(session_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.InterruptResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def interrupt(
        self,
        session_id: str,
        request: main_models.InterruptRequest,
    ) -> main_models.InterruptResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.interrupt_with_options(session_id, request, headers, runtime)

    async def interrupt_async(
        self,
        session_id: str,
        request: main_models.InterruptRequest,
    ) -> main_models.InterruptResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.interrupt_with_options_async(session_id, request, headers, runtime)

    def set_credits_quota_with_options(
        self,
        request: main_models.SetCreditsQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SetCreditsQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SetCreditsQuota',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/set_credits_quota.json',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetCreditsQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_credits_quota_with_options_async(
        self,
        request: main_models.SetCreditsQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SetCreditsQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SetCreditsQuota',
            version = '2026-06-22',
            protocol = 'HTTPS',
            pathname = f'/api/oss/agent/set_credits_quota.json',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetCreditsQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_credits_quota(
        self,
        request: main_models.SetCreditsQuotaRequest,
    ) -> main_models.SetCreditsQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.set_credits_quota_with_options(request, headers, runtime)

    async def set_credits_quota_async(
        self,
        request: main_models.SetCreditsQuotaRequest,
    ) -> main_models.SetCreditsQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.set_credits_quota_with_options_async(request, headers, runtime)
