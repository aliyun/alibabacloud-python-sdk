# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_dms_dg20230914 import models as main_models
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
        self._product_id = 'dms-dg'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('dms-dg', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_database_with_options(
        self,
        request: main_models.AddDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.db_description):
            body['DbDescription'] = request.db_description
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDatabaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_database_with_options_async(
        self,
        request: main_models.AddDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.db_description):
            body['DbDescription'] = request.db_description
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDatabaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_database(
        self,
        request: main_models.AddDatabaseRequest,
    ) -> main_models.AddDatabaseResponse:
        runtime = RuntimeOptions()
        return self.add_database_with_options(request, runtime)

    async def add_database_async(
        self,
        request: main_models.AddDatabaseRequest,
    ) -> main_models.AddDatabaseResponse:
        runtime = RuntimeOptions()
        return await self.add_database_with_options_async(request, runtime)

    def add_database_list_with_options(
        self,
        request: main_models.AddDatabaseListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddDatabaseListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.database_string):
            body['DatabaseString'] = request.database_string
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddDatabaseList',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDatabaseListResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_database_list_with_options_async(
        self,
        request: main_models.AddDatabaseListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddDatabaseListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.database_string):
            body['DatabaseString'] = request.database_string
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddDatabaseList',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddDatabaseListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_database_list(
        self,
        request: main_models.AddDatabaseListRequest,
    ) -> main_models.AddDatabaseListResponse:
        runtime = RuntimeOptions()
        return self.add_database_list_with_options(request, runtime)

    async def add_database_list_async(
        self,
        request: main_models.AddDatabaseListRequest,
    ) -> main_models.AddDatabaseListResponse:
        runtime = RuntimeOptions()
        return await self.add_database_list_with_options_async(request, runtime)

    def check_dgenabled_with_options(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.CheckDGEnabledResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'CheckDGEnabled',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckDGEnabledResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_dgenabled_with_options_async(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.CheckDGEnabledResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'CheckDGEnabled',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckDGEnabledResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_dgenabled(self) -> main_models.CheckDGEnabledResponse:
        runtime = RuntimeOptions()
        return self.check_dgenabled_with_options(runtime)

    async def check_dgenabled_async(self) -> main_models.CheckDGEnabledResponse:
        runtime = RuntimeOptions()
        return await self.check_dgenabled_with_options_async(runtime)

    def connect_database_with_options(
        self,
        request: main_models.ConnectDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConnectDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConnectDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConnectDatabaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def connect_database_with_options_async(
        self,
        request: main_models.ConnectDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConnectDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConnectDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConnectDatabaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def connect_database(
        self,
        request: main_models.ConnectDatabaseRequest,
    ) -> main_models.ConnectDatabaseResponse:
        runtime = RuntimeOptions()
        return self.connect_database_with_options(request, runtime)

    async def connect_database_async(
        self,
        request: main_models.ConnectDatabaseRequest,
    ) -> main_models.ConnectDatabaseResponse:
        runtime = RuntimeOptions()
        return await self.connect_database_with_options_async(request, runtime)

    def create_gateway_with_options(
        self,
        request: main_models.CreateGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_desc):
            body['GatewayDesc'] = request.gateway_desc
        if not DaraCore.is_null(request.gateway_name):
            body['GatewayName'] = request.gateway_name
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_with_options_async(
        self,
        request: main_models.CreateGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_desc):
            body['GatewayDesc'] = request.gateway_desc
        if not DaraCore.is_null(request.gateway_name):
            body['GatewayName'] = request.gateway_name
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway(
        self,
        request: main_models.CreateGatewayRequest,
    ) -> main_models.CreateGatewayResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_with_options(request, runtime)

    async def create_gateway_async(
        self,
        request: main_models.CreateGatewayRequest,
    ) -> main_models.CreateGatewayResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_with_options_async(request, runtime)

    def create_gateway_verify_code_with_options(
        self,
        request: main_models.CreateGatewayVerifyCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayVerifyCodeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayVerifyCode',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayVerifyCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_verify_code_with_options_async(
        self,
        request: main_models.CreateGatewayVerifyCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayVerifyCodeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayVerifyCode',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayVerifyCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway_verify_code(
        self,
        request: main_models.CreateGatewayVerifyCodeRequest,
    ) -> main_models.CreateGatewayVerifyCodeResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_verify_code_with_options(request, runtime)

    async def create_gateway_verify_code_async(
        self,
        request: main_models.CreateGatewayVerifyCodeRequest,
    ) -> main_models.CreateGatewayVerifyCodeResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_verify_code_with_options_async(request, runtime)

    def delete_database_with_options(
        self,
        request: main_models.DeleteDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDatabaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_database_with_options_async(
        self,
        request: main_models.DeleteDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDatabaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_database(
        self,
        request: main_models.DeleteDatabaseRequest,
    ) -> main_models.DeleteDatabaseResponse:
        runtime = RuntimeOptions()
        return self.delete_database_with_options(request, runtime)

    async def delete_database_async(
        self,
        request: main_models.DeleteDatabaseRequest,
    ) -> main_models.DeleteDatabaseResponse:
        runtime = RuntimeOptions()
        return await self.delete_database_with_options_async(request, runtime)

    def delete_gateway_with_options(
        self,
        request: main_models.DeleteGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_with_options_async(
        self,
        request: main_models.DeleteGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway(
        self,
        request: main_models.DeleteGatewayRequest,
    ) -> main_models.DeleteGatewayResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_with_options(request, runtime)

    async def delete_gateway_async(
        self,
        request: main_models.DeleteGatewayRequest,
    ) -> main_models.DeleteGatewayResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_with_options_async(request, runtime)

    def delete_gateway_instance_with_options(
        self,
        request: main_models.DeleteGatewayInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_instance_id):
            body['GatewayInstanceId'] = request.gateway_instance_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayInstance',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_instance_with_options_async(
        self,
        request: main_models.DeleteGatewayInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_instance_id):
            body['GatewayInstanceId'] = request.gateway_instance_id
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayInstance',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway_instance(
        self,
        request: main_models.DeleteGatewayInstanceRequest,
    ) -> main_models.DeleteGatewayInstanceResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_instance_with_options(request, runtime)

    async def delete_gateway_instance_async(
        self,
        request: main_models.DeleteGatewayInstanceRequest,
    ) -> main_models.DeleteGatewayInstanceResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_instance_with_options_async(request, runtime)

    def describe_regions_with_options(
        self,
        request: main_models.DescribeRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_regions_with_options_async(
        self,
        request: main_models.DescribeRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.describe_regions_with_options(request, runtime)

    async def describe_regions_async(
        self,
        request: main_models.DescribeRegionsRequest,
    ) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        return await self.describe_regions_with_options_async(request, runtime)

    def download_gateway_program_with_options(
        self,
        request: main_models.DownloadGatewayProgramRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DownloadGatewayProgramResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dg_version):
            body['DgVersion'] = request.dg_version
        if not DaraCore.is_null(request.user_os):
            body['UserOS'] = request.user_os
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DownloadGatewayProgram',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DownloadGatewayProgramResponse(),
            self.call_api(params, req, runtime)
        )

    async def download_gateway_program_with_options_async(
        self,
        request: main_models.DownloadGatewayProgramRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DownloadGatewayProgramResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dg_version):
            body['DgVersion'] = request.dg_version
        if not DaraCore.is_null(request.user_os):
            body['UserOS'] = request.user_os
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DownloadGatewayProgram',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DownloadGatewayProgramResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def download_gateway_program(
        self,
        request: main_models.DownloadGatewayProgramRequest,
    ) -> main_models.DownloadGatewayProgramResponse:
        runtime = RuntimeOptions()
        return self.download_gateway_program_with_options(request, runtime)

    async def download_gateway_program_async(
        self,
        request: main_models.DownloadGatewayProgramRequest,
    ) -> main_models.DownloadGatewayProgramResponse:
        runtime = RuntimeOptions()
        return await self.download_gateway_program_with_options_async(request, runtime)

    def find_user_gateway_by_id_with_options(
        self,
        request: main_models.FindUserGatewayByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FindUserGatewayByIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FindUserGatewayById',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FindUserGatewayByIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def find_user_gateway_by_id_with_options_async(
        self,
        request: main_models.FindUserGatewayByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.FindUserGatewayByIdResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'FindUserGatewayById',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.FindUserGatewayByIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def find_user_gateway_by_id(
        self,
        request: main_models.FindUserGatewayByIdRequest,
    ) -> main_models.FindUserGatewayByIdResponse:
        runtime = RuntimeOptions()
        return self.find_user_gateway_by_id_with_options(request, runtime)

    async def find_user_gateway_by_id_async(
        self,
        request: main_models.FindUserGatewayByIdRequest,
    ) -> main_models.FindUserGatewayByIdResponse:
        runtime = RuntimeOptions()
        return await self.find_user_gateway_by_id_with_options_async(request, runtime)

    def get_user_databases_with_options(
        self,
        request: main_models.GetUserDatabasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserDatabasesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.search_key):
            body['SearchKey'] = request.search_key
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserDatabases',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserDatabasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_user_databases_with_options_async(
        self,
        request: main_models.GetUserDatabasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserDatabasesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.search_key):
            body['SearchKey'] = request.search_key
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserDatabases',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserDatabasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_user_databases(
        self,
        request: main_models.GetUserDatabasesRequest,
    ) -> main_models.GetUserDatabasesResponse:
        runtime = RuntimeOptions()
        return self.get_user_databases_with_options(request, runtime)

    async def get_user_databases_async(
        self,
        request: main_models.GetUserDatabasesRequest,
    ) -> main_models.GetUserDatabasesResponse:
        runtime = RuntimeOptions()
        return await self.get_user_databases_with_options_async(request, runtime)

    def get_user_gateway_instances_with_options(
        self,
        request: main_models.GetUserGatewayInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserGatewayInstancesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserGatewayInstances',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserGatewayInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_user_gateway_instances_with_options_async(
        self,
        request: main_models.GetUserGatewayInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserGatewayInstancesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserGatewayInstances',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserGatewayInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_user_gateway_instances(
        self,
        request: main_models.GetUserGatewayInstancesRequest,
    ) -> main_models.GetUserGatewayInstancesResponse:
        runtime = RuntimeOptions()
        return self.get_user_gateway_instances_with_options(request, runtime)

    async def get_user_gateway_instances_async(
        self,
        request: main_models.GetUserGatewayInstancesRequest,
    ) -> main_models.GetUserGatewayInstancesResponse:
        runtime = RuntimeOptions()
        return await self.get_user_gateway_instances_with_options_async(request, runtime)

    def get_user_gateways_with_options(
        self,
        request: main_models.GetUserGatewaysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserGatewaysResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.search_key):
            body['SearchKey'] = request.search_key
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserGateways',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserGatewaysResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_user_gateways_with_options_async(
        self,
        request: main_models.GetUserGatewaysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserGatewaysResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.search_key):
            body['SearchKey'] = request.search_key
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserGateways',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserGatewaysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_user_gateways(
        self,
        request: main_models.GetUserGatewaysRequest,
    ) -> main_models.GetUserGatewaysResponse:
        runtime = RuntimeOptions()
        return self.get_user_gateways_with_options(request, runtime)

    async def get_user_gateways_async(
        self,
        request: main_models.GetUserGatewaysRequest,
    ) -> main_models.GetUserGatewaysResponse:
        runtime = RuntimeOptions()
        return await self.get_user_gateways_with_options_async(request, runtime)

    def list_database_access_point_with_options(
        self,
        request: main_models.ListDatabaseAccessPointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDatabaseAccessPointResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_instance_id):
            body['DbInstanceId'] = request.db_instance_id
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.search_key):
            body['SearchKey'] = request.search_key
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListDatabaseAccessPoint',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDatabaseAccessPointResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_database_access_point_with_options_async(
        self,
        request: main_models.ListDatabaseAccessPointRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDatabaseAccessPointResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_instance_id):
            body['DbInstanceId'] = request.db_instance_id
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.search_key):
            body['SearchKey'] = request.search_key
        if not DaraCore.is_null(request.vpc_id):
            body['VpcId'] = request.vpc_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListDatabaseAccessPoint',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDatabaseAccessPointResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_database_access_point(
        self,
        request: main_models.ListDatabaseAccessPointRequest,
    ) -> main_models.ListDatabaseAccessPointResponse:
        runtime = RuntimeOptions()
        return self.list_database_access_point_with_options(request, runtime)

    async def list_database_access_point_async(
        self,
        request: main_models.ListDatabaseAccessPointRequest,
    ) -> main_models.ListDatabaseAccessPointResponse:
        runtime = RuntimeOptions()
        return await self.list_database_access_point_with_options_async(request, runtime)

    def modify_database_with_options(
        self,
        request: main_models.ModifyDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_description):
            body['DbDescription'] = request.db_description
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDatabaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_database_with_options_async(
        self,
        request: main_models.ModifyDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_description):
            body['DbDescription'] = request.db_description
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyDatabaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_database(
        self,
        request: main_models.ModifyDatabaseRequest,
    ) -> main_models.ModifyDatabaseResponse:
        runtime = RuntimeOptions()
        return self.modify_database_with_options(request, runtime)

    async def modify_database_async(
        self,
        request: main_models.ModifyDatabaseRequest,
    ) -> main_models.ModifyDatabaseResponse:
        runtime = RuntimeOptions()
        return await self.modify_database_with_options_async(request, runtime)

    def modify_gateway_with_options(
        self,
        request: main_models.ModifyGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_desc):
            body['GatewayDesc'] = request.gateway_desc
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_name):
            body['GatewayName'] = request.gateway_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_gateway_with_options_async(
        self,
        request: main_models.ModifyGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_desc):
            body['GatewayDesc'] = request.gateway_desc
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_name):
            body['GatewayName'] = request.gateway_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_gateway(
        self,
        request: main_models.ModifyGatewayRequest,
    ) -> main_models.ModifyGatewayResponse:
        runtime = RuntimeOptions()
        return self.modify_gateway_with_options(request, runtime)

    async def modify_gateway_async(
        self,
        request: main_models.ModifyGatewayRequest,
    ) -> main_models.ModifyGatewayResponse:
        runtime = RuntimeOptions()
        return await self.modify_gateway_with_options_async(request, runtime)

    def retry_database_with_options(
        self,
        request: main_models.RetryDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RetryDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.db_description):
            body['DbDescription'] = request.db_description
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RetryDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryDatabaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def retry_database_with_options_async(
        self,
        request: main_models.RetryDatabaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RetryDatabaseResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.db_description):
            body['DbDescription'] = request.db_description
        if not DaraCore.is_null(request.db_name):
            body['DbName'] = request.db_name
        if not DaraCore.is_null(request.db_password):
            body['DbPassword'] = request.db_password
        if not DaraCore.is_null(request.db_type):
            body['DbType'] = request.db_type
        if not DaraCore.is_null(request.db_user_name):
            body['DbUserName'] = request.db_user_name
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.host):
            body['Host'] = request.host
        if not DaraCore.is_null(request.port):
            body['Port'] = request.port
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RetryDatabase',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryDatabaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def retry_database(
        self,
        request: main_models.RetryDatabaseRequest,
    ) -> main_models.RetryDatabaseResponse:
        runtime = RuntimeOptions()
        return self.retry_database_with_options(request, runtime)

    async def retry_database_async(
        self,
        request: main_models.RetryDatabaseRequest,
    ) -> main_models.RetryDatabaseResponse:
        runtime = RuntimeOptions()
        return await self.retry_database_with_options_async(request, runtime)

    def stop_gateway_with_options(
        self,
        request: main_models.StopGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_instance_id):
            body['GatewayInstanceId'] = request.gateway_instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_gateway_with_options_async(
        self,
        request: main_models.StopGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopGatewayResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.gateway_id):
            body['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_instance_id):
            body['GatewayInstanceId'] = request.gateway_instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopGateway',
            version = '2023-09-14',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_gateway(
        self,
        request: main_models.StopGatewayRequest,
    ) -> main_models.StopGatewayResponse:
        runtime = RuntimeOptions()
        return self.stop_gateway_with_options(request, runtime)

    async def stop_gateway_async(
        self,
        request: main_models.StopGatewayRequest,
    ) -> main_models.StopGatewayResponse:
        runtime = RuntimeOptions()
        return await self.stop_gateway_with_options_async(request, runtime)
