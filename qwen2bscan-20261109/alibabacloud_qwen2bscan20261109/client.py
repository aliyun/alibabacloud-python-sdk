# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_qwen2bscan20261109 import models as main_models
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
        self._product_id = 'Qwen2BScan'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = ''
        self.check_config(config)
        self._endpoint = self.get_endpoint('qwen2bscan', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def open_qwen_scan_service_with_options(
        self,
        request: main_models.OpenQwenScanServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenQwenScanServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenQwenScanService',
            version = '2026-11-09',
            protocol = 'HTTPS',
            pathname = f'/qwenscan/open',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenQwenScanServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_qwen_scan_service_with_options_async(
        self,
        request: main_models.OpenQwenScanServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenQwenScanServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenQwenScanService',
            version = '2026-11-09',
            protocol = 'HTTPS',
            pathname = f'/qwenscan/open',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenQwenScanServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_qwen_scan_service(
        self,
        request: main_models.OpenQwenScanServiceRequest,
    ) -> main_models.OpenQwenScanServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.open_qwen_scan_service_with_options(request, headers, runtime)

    async def open_qwen_scan_service_async(
        self,
        request: main_models.OpenQwenScanServiceRequest,
    ) -> main_models.OpenQwenScanServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.open_qwen_scan_service_with_options_async(request, headers, runtime)

    def qwen_scan_doc_with_options(
        self,
        request: main_models.QwenScanDocRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QwenScanDocResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_base_64):
            body['dataBase64'] = request.data_base_64
        if not DaraCore.is_null(request.data_type):
            body['dataType'] = request.data_type
        if not DaraCore.is_null(request.data_url):
            body['dataUrl'] = request.data_url
        if not DaraCore.is_null(request.input_configs):
            body['inputConfigs'] = request.input_configs
        if not DaraCore.is_null(request.service_option):
            body['serviceOption'] = request.service_option
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QwenScanDoc',
            version = '2026-11-09',
            protocol = 'HTTPS',
            pathname = f'/qwenscan/doc',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QwenScanDocResponse(),
            self.call_api(params, req, runtime)
        )

    async def qwen_scan_doc_with_options_async(
        self,
        request: main_models.QwenScanDocRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QwenScanDocResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_base_64):
            body['dataBase64'] = request.data_base_64
        if not DaraCore.is_null(request.data_type):
            body['dataType'] = request.data_type
        if not DaraCore.is_null(request.data_url):
            body['dataUrl'] = request.data_url
        if not DaraCore.is_null(request.input_configs):
            body['inputConfigs'] = request.input_configs
        if not DaraCore.is_null(request.service_option):
            body['serviceOption'] = request.service_option
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QwenScanDoc',
            version = '2026-11-09',
            protocol = 'HTTPS',
            pathname = f'/qwenscan/doc',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QwenScanDocResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def qwen_scan_doc(
        self,
        request: main_models.QwenScanDocRequest,
    ) -> main_models.QwenScanDocResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.qwen_scan_doc_with_options(request, headers, runtime)

    async def qwen_scan_doc_async(
        self,
        request: main_models.QwenScanDocRequest,
    ) -> main_models.QwenScanDocResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.qwen_scan_doc_with_options_async(request, headers, runtime)

    def qwen_scan_ocr_with_options(
        self,
        request: main_models.QwenScanOcrRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QwenScanOcrResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_base_64):
            body['dataBase64'] = request.data_base_64
        if not DaraCore.is_null(request.data_type):
            body['dataType'] = request.data_type
        if not DaraCore.is_null(request.data_url):
            body['dataUrl'] = request.data_url
        if not DaraCore.is_null(request.input_configs):
            body['inputConfigs'] = request.input_configs
        if not DaraCore.is_null(request.service_option):
            body['serviceOption'] = request.service_option
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QwenScanOcr',
            version = '2026-11-09',
            protocol = 'HTTPS',
            pathname = f'/qwenscan/ocr',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QwenScanOcrResponse(),
            self.call_api(params, req, runtime)
        )

    async def qwen_scan_ocr_with_options_async(
        self,
        request: main_models.QwenScanOcrRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QwenScanOcrResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.data_base_64):
            body['dataBase64'] = request.data_base_64
        if not DaraCore.is_null(request.data_type):
            body['dataType'] = request.data_type
        if not DaraCore.is_null(request.data_url):
            body['dataUrl'] = request.data_url
        if not DaraCore.is_null(request.input_configs):
            body['inputConfigs'] = request.input_configs
        if not DaraCore.is_null(request.service_option):
            body['serviceOption'] = request.service_option
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QwenScanOcr',
            version = '2026-11-09',
            protocol = 'HTTPS',
            pathname = f'/qwenscan/ocr',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QwenScanOcrResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def qwen_scan_ocr(
        self,
        request: main_models.QwenScanOcrRequest,
    ) -> main_models.QwenScanOcrResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.qwen_scan_ocr_with_options(request, headers, runtime)

    async def qwen_scan_ocr_async(
        self,
        request: main_models.QwenScanOcrRequest,
    ) -> main_models.QwenScanOcrResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.qwen_scan_ocr_with_options_async(request, headers, runtime)
