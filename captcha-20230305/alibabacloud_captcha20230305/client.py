# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_captcha20230305 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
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
        self._product_id = 'captcha'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('captcha', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def verify_captcha_with_options(
        self,
        request: main_models.VerifyCaptchaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyCaptchaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.captcha_verify_param):
            query['CaptchaVerifyParam'] = request.captcha_verify_param
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyCaptcha',
            version = '2023-03-05',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyCaptchaResponse(),
            self.call_api(params, req, runtime)
        )

    async def verify_captcha_with_options_async(
        self,
        request: main_models.VerifyCaptchaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyCaptchaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.captcha_verify_param):
            query['CaptchaVerifyParam'] = request.captcha_verify_param
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyCaptcha',
            version = '2023-03-05',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyCaptchaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def verify_captcha(
        self,
        request: main_models.VerifyCaptchaRequest,
    ) -> main_models.VerifyCaptchaResponse:
        runtime = RuntimeOptions()
        return self.verify_captcha_with_options(request, runtime)

    async def verify_captcha_async(
        self,
        request: main_models.VerifyCaptchaRequest,
    ) -> main_models.VerifyCaptchaResponse:
        runtime = RuntimeOptions()
        return await self.verify_captcha_with_options_async(request, runtime)

    def verify_intelligent_captcha_with_options(
        self,
        request: main_models.VerifyIntelligentCaptchaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyIntelligentCaptchaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.captcha_verify_param):
            body['CaptchaVerifyParam'] = request.captcha_verify_param
        if not DaraCore.is_null(request.scene_id):
            body['SceneId'] = request.scene_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VerifyIntelligentCaptcha',
            version = '2023-03-05',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyIntelligentCaptchaResponse(),
            self.call_api(params, req, runtime)
        )

    async def verify_intelligent_captcha_with_options_async(
        self,
        request: main_models.VerifyIntelligentCaptchaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyIntelligentCaptchaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.captcha_verify_param):
            body['CaptchaVerifyParam'] = request.captcha_verify_param
        if not DaraCore.is_null(request.scene_id):
            body['SceneId'] = request.scene_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VerifyIntelligentCaptcha',
            version = '2023-03-05',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyIntelligentCaptchaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def verify_intelligent_captcha(
        self,
        request: main_models.VerifyIntelligentCaptchaRequest,
    ) -> main_models.VerifyIntelligentCaptchaResponse:
        runtime = RuntimeOptions()
        return self.verify_intelligent_captcha_with_options(request, runtime)

    async def verify_intelligent_captcha_async(
        self,
        request: main_models.VerifyIntelligentCaptchaRequest,
    ) -> main_models.VerifyIntelligentCaptchaResponse:
        runtime = RuntimeOptions()
        return await self.verify_intelligent_captcha_with_options_async(request, runtime)
