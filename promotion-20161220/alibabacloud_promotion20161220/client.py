# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_promotion20161220 import models as main_models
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
        self._product_id = 'Promotion'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = ''
        self.check_config(config)
        self._endpoint = self.get_endpoint('promotion', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def check_code_with_options(
        self,
        request: main_models.CheckCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliuid):
            query['aliuid'] = request.aliuid
        if not DaraCore.is_null(request.code):
            query['code'] = request.code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_code_with_options_async(
        self,
        request: main_models.CheckCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliuid):
            query['aliuid'] = request.aliuid
        if not DaraCore.is_null(request.code):
            query['code'] = request.code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_code(
        self,
        request: main_models.CheckCodeRequest,
    ) -> main_models.CheckCodeResponse:
        runtime = RuntimeOptions()
        return self.check_code_with_options(request, runtime)

    async def check_code_async(
        self,
        request: main_models.CheckCodeRequest,
    ) -> main_models.CheckCodeResponse:
        runtime = RuntimeOptions()
        return await self.check_code_with_options_async(request, runtime)

    def claim_code_with_options(
        self,
        request: main_models.ClaimCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ClaimCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliuid):
            query['aliuid'] = request.aliuid
        if not DaraCore.is_null(request.definition_code):
            query['definitionCode'] = request.definition_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ClaimCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ClaimCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def claim_code_with_options_async(
        self,
        request: main_models.ClaimCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ClaimCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliuid):
            query['aliuid'] = request.aliuid
        if not DaraCore.is_null(request.definition_code):
            query['definitionCode'] = request.definition_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ClaimCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ClaimCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def claim_code(
        self,
        request: main_models.ClaimCodeRequest,
    ) -> main_models.ClaimCodeResponse:
        runtime = RuntimeOptions()
        return self.claim_code_with_options(request, runtime)

    async def claim_code_async(
        self,
        request: main_models.ClaimCodeRequest,
    ) -> main_models.ClaimCodeResponse:
        runtime = RuntimeOptions()
        return await self.claim_code_with_options_async(request, runtime)

    def find_code_with_options(
        self,
        request: main_models.FindCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FindCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code):
            query['code'] = request.code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'FindCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FindCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def find_code_with_options_async(
        self,
        request: main_models.FindCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FindCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code):
            query['code'] = request.code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'FindCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FindCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def find_code(
        self,
        request: main_models.FindCodeRequest,
    ) -> main_models.FindCodeResponse:
        runtime = RuntimeOptions()
        return self.find_code_with_options(request, runtime)

    async def find_code_async(
        self,
        request: main_models.FindCodeRequest,
    ) -> main_models.FindCodeResponse:
        runtime = RuntimeOptions()
        return await self.find_code_with_options_async(request, runtime)

    def find_latest_user_code_with_options(
        self,
        request: main_models.FindLatestUserCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FindLatestUserCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliuid):
            query['aliuid'] = request.aliuid
        if not DaraCore.is_null(request.definition_code):
            query['definitionCode'] = request.definition_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'FindLatestUserCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FindLatestUserCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def find_latest_user_code_with_options_async(
        self,
        request: main_models.FindLatestUserCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FindLatestUserCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aliuid):
            query['aliuid'] = request.aliuid
        if not DaraCore.is_null(request.definition_code):
            query['definitionCode'] = request.definition_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'FindLatestUserCode',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FindLatestUserCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def find_latest_user_code(
        self,
        request: main_models.FindLatestUserCodeRequest,
    ) -> main_models.FindLatestUserCodeResponse:
        runtime = RuntimeOptions()
        return self.find_latest_user_code_with_options(request, runtime)

    async def find_latest_user_code_async(
        self,
        request: main_models.FindLatestUserCodeRequest,
    ) -> main_models.FindLatestUserCodeResponse:
        runtime = RuntimeOptions()
        return await self.find_latest_user_code_with_options_async(request, runtime)

    def get_click_detail_with_options(
        self,
        request: main_models.GetClickDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetClickDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.need_to_decrypt):
            query['needToDecrypt'] = request.need_to_decrypt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetClickDetail',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetClickDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_click_detail_with_options_async(
        self,
        request: main_models.GetClickDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetClickDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.need_to_decrypt):
            query['needToDecrypt'] = request.need_to_decrypt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetClickDetail',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetClickDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_click_detail(
        self,
        request: main_models.GetClickDetailRequest,
    ) -> main_models.GetClickDetailResponse:
        runtime = RuntimeOptions()
        return self.get_click_detail_with_options(request, runtime)

    async def get_click_detail_async(
        self,
        request: main_models.GetClickDetailRequest,
    ) -> main_models.GetClickDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_click_detail_with_options_async(request, runtime)

    def get_promotion_click_detail_with_options(
        self,
        request: main_models.GetPromotionClickDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPromotionClickDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.need_to_decrypt):
            query['needToDecrypt'] = request.need_to_decrypt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPromotionClickDetail',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPromotionClickDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_promotion_click_detail_with_options_async(
        self,
        request: main_models.GetPromotionClickDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPromotionClickDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['channel'] = request.channel
        if not DaraCore.is_null(request.need_to_decrypt):
            query['needToDecrypt'] = request.need_to_decrypt
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPromotionClickDetail',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPromotionClickDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_promotion_click_detail(
        self,
        request: main_models.GetPromotionClickDetailRequest,
    ) -> main_models.GetPromotionClickDetailResponse:
        runtime = RuntimeOptions()
        return self.get_promotion_click_detail_with_options(request, runtime)

    async def get_promotion_click_detail_async(
        self,
        request: main_models.GetPromotionClickDetailRequest,
    ) -> main_models.GetPromotionClickDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_promotion_click_detail_with_options_async(request, runtime)

    def save_code_common_use_log_with_options(
        self,
        request: main_models.SaveCodeCommonUseLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SaveCodeCommonUseLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code_id):
            query['codeId'] = request.code_id
        if not DaraCore.is_null(request.memo):
            query['memo'] = request.memo
        if not DaraCore.is_null(request.used_aliyun_id):
            query['usedAliyunId'] = request.used_aliyun_id
        if not DaraCore.is_null(request.used_scene):
            query['usedScene'] = request.used_scene
        if not DaraCore.is_null(request.used_time):
            query['usedTime'] = request.used_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SaveCodeCommonUseLog',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SaveCodeCommonUseLogResponse(),
            self.call_api(params, req, runtime)
        )

    async def save_code_common_use_log_with_options_async(
        self,
        request: main_models.SaveCodeCommonUseLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SaveCodeCommonUseLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.code_id):
            query['codeId'] = request.code_id
        if not DaraCore.is_null(request.memo):
            query['memo'] = request.memo
        if not DaraCore.is_null(request.used_aliyun_id):
            query['usedAliyunId'] = request.used_aliyun_id
        if not DaraCore.is_null(request.used_scene):
            query['usedScene'] = request.used_scene
        if not DaraCore.is_null(request.used_time):
            query['usedTime'] = request.used_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SaveCodeCommonUseLog',
            version = '2016-12-20',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SaveCodeCommonUseLogResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def save_code_common_use_log(
        self,
        request: main_models.SaveCodeCommonUseLogRequest,
    ) -> main_models.SaveCodeCommonUseLogResponse:
        runtime = RuntimeOptions()
        return self.save_code_common_use_log_with_options(request, runtime)

    async def save_code_common_use_log_async(
        self,
        request: main_models.SaveCodeCommonUseLogRequest,
    ) -> main_models.SaveCodeCommonUseLogResponse:
        runtime = RuntimeOptions()
        return await self.save_code_common_use_log_with_options_async(request, runtime)
