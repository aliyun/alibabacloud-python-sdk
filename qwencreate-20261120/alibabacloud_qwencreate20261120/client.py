# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_qwencreate20261120 import models as main_models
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
        self._product_id = 'QwenCreate'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('qwencreate', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def activate_qwen_create_api_with_options(
        self,
        request: main_models.ActivateQwenCreateApiRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ActivateQwenCreateApiResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ActivateQwenCreateApi',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/service/activate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ActivateQwenCreateApiResponse(),
            self.call_api(params, req, runtime)
        )

    async def activate_qwen_create_api_with_options_async(
        self,
        request: main_models.ActivateQwenCreateApiRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ActivateQwenCreateApiResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ActivateQwenCreateApi',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/service/activate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ActivateQwenCreateApiResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def activate_qwen_create_api(
        self,
        request: main_models.ActivateQwenCreateApiRequest,
    ) -> main_models.ActivateQwenCreateApiResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.activate_qwen_create_api_with_options(request, headers, runtime)

    async def activate_qwen_create_api_async(
        self,
        request: main_models.ActivateQwenCreateApiRequest,
    ) -> main_models.ActivateQwenCreateApiResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.activate_qwen_create_api_with_options_async(request, headers, runtime)

    def create_video_task_with_options(
        self,
        request: main_models.CreateVideoTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateVideoTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.model):
            body['model'] = request.model
        if not DaraCore.is_null(request.parameters):
            body['parameters'] = request.parameters
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateVideoTask',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/video/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVideoTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_video_task_with_options_async(
        self,
        request: main_models.CreateVideoTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateVideoTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.model):
            body['model'] = request.model
        if not DaraCore.is_null(request.parameters):
            body['parameters'] = request.parameters
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateVideoTask',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/video/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVideoTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_video_task(
        self,
        request: main_models.CreateVideoTaskRequest,
    ) -> main_models.CreateVideoTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_video_task_with_options(request, headers, runtime)

    async def create_video_task_async(
        self,
        request: main_models.CreateVideoTaskRequest,
    ) -> main_models.CreateVideoTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_video_task_with_options_async(request, headers, runtime)

    def create_viral_replica_task_with_options(
        self,
        request: main_models.CreateViralReplicaTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateViralReplicaTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.parameters):
            body['parameters'] = request.parameters
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateViralReplicaTask',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/replica/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateViralReplicaTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_viral_replica_task_with_options_async(
        self,
        request: main_models.CreateViralReplicaTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateViralReplicaTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.input):
            body['input'] = request.input
        if not DaraCore.is_null(request.parameters):
            body['parameters'] = request.parameters
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateViralReplicaTask',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/replica/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateViralReplicaTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_viral_replica_task(
        self,
        request: main_models.CreateViralReplicaTaskRequest,
    ) -> main_models.CreateViralReplicaTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_viral_replica_task_with_options(request, headers, runtime)

    async def create_viral_replica_task_async(
        self,
        request: main_models.CreateViralReplicaTaskRequest,
    ) -> main_models.CreateViralReplicaTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_viral_replica_task_with_options_async(request, headers, runtime)

    def get_generation_task_with_options(
        self,
        request: main_models.GetGenerationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetGenerationTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['taskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGenerationTask',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/task/query',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGenerationTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_generation_task_with_options_async(
        self,
        request: main_models.GetGenerationTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetGenerationTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['taskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGenerationTask',
            version = '2026-11-20',
            protocol = 'HTTPS',
            pathname = f'/qwensuitecre/v1/task/query',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGenerationTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_generation_task(
        self,
        request: main_models.GetGenerationTaskRequest,
    ) -> main_models.GetGenerationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_generation_task_with_options(request, headers, runtime)

    async def get_generation_task_async(
        self,
        request: main_models.GetGenerationTaskRequest,
    ) -> main_models.GetGenerationTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_generation_task_with_options_async(request, headers, runtime)
