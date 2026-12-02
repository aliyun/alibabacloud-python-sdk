# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_dataphin_public20261130 import models as main_models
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
        self._product_id = 'dataphin-public'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('dataphin-public', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def test_first_apiwith_options(
        self,
        request: main_models.TestFirstAPIRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestFirstAPIResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.op_tenant_id):
            query['OpTenantId'] = request.op_tenant_id
        if not DaraCore.is_null(request.op_user_id):
            query['OpUserId'] = request.op_user_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestFirstAPI',
            version = '2026-11-30',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestFirstAPIResponse(),
            self.call_api(params, req, runtime)
        )

    async def test_first_apiwith_options_async(
        self,
        request: main_models.TestFirstAPIRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestFirstAPIResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.op_tenant_id):
            query['OpTenantId'] = request.op_tenant_id
        if not DaraCore.is_null(request.op_user_id):
            query['OpUserId'] = request.op_user_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestFirstAPI',
            version = '2026-11-30',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestFirstAPIResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def test_first_api(
        self,
        request: main_models.TestFirstAPIRequest,
    ) -> main_models.TestFirstAPIResponse:
        runtime = RuntimeOptions()
        return self.test_first_apiwith_options(request, runtime)

    async def test_first_api_async(
        self,
        request: main_models.TestFirstAPIRequest,
    ) -> main_models.TestFirstAPIResponse:
        runtime = RuntimeOptions()
        return await self.test_first_apiwith_options_async(request, runtime)
