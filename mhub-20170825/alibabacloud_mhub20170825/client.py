# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_mhub20170825 import models as main_models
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
        self._product_id = 'Mhub'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('mhub', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def create_app_with_options(
        self,
        request: main_models.CreateAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.compliance_confirmed):
            query['ComplianceConfirmed'] = request.compliance_confirmed
        if not DaraCore.is_null(request.data_region):
            query['DataRegion'] = request.data_region
        if not DaraCore.is_null(request.encoded_icon):
            query['EncodedIcon'] = request.encoded_icon
        if not DaraCore.is_null(request.industry_id):
            query['IndustryId'] = request.industry_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateApp',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_app_with_options_async(
        self,
        request: main_models.CreateAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.compliance_confirmed):
            query['ComplianceConfirmed'] = request.compliance_confirmed
        if not DaraCore.is_null(request.data_region):
            query['DataRegion'] = request.data_region
        if not DaraCore.is_null(request.encoded_icon):
            query['EncodedIcon'] = request.encoded_icon
        if not DaraCore.is_null(request.industry_id):
            query['IndustryId'] = request.industry_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateApp',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_app(
        self,
        request: main_models.CreateAppRequest,
    ) -> main_models.CreateAppResponse:
        runtime = RuntimeOptions()
        return self.create_app_with_options(request, runtime)

    async def create_app_async(
        self,
        request: main_models.CreateAppRequest,
    ) -> main_models.CreateAppResponse:
        runtime = RuntimeOptions()
        return await self.create_app_with_options_async(request, runtime)

    def create_product_with_options(
        self,
        request: main_models.CreateProductRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProductResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProduct',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProductResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_product_with_options_async(
        self,
        request: main_models.CreateProductRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProductResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProduct',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProductResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_product(
        self,
        request: main_models.CreateProductRequest,
    ) -> main_models.CreateProductResponse:
        runtime = RuntimeOptions()
        return self.create_product_with_options(request, runtime)

    async def create_product_async(
        self,
        request: main_models.CreateProductRequest,
    ) -> main_models.CreateProductResponse:
        runtime = RuntimeOptions()
        return await self.create_product_with_options_async(request, runtime)

    def delete_app_with_options(
        self,
        request: main_models.DeleteAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteApp',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_app_with_options_async(
        self,
        request: main_models.DeleteAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteApp',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_app(
        self,
        request: main_models.DeleteAppRequest,
    ) -> main_models.DeleteAppResponse:
        runtime = RuntimeOptions()
        return self.delete_app_with_options(request, runtime)

    async def delete_app_async(
        self,
        request: main_models.DeleteAppRequest,
    ) -> main_models.DeleteAppResponse:
        runtime = RuntimeOptions()
        return await self.delete_app_with_options_async(request, runtime)

    def delete_product_with_options(
        self,
        request: main_models.DeleteProductRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProductResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProduct',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProductResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_product_with_options_async(
        self,
        request: main_models.DeleteProductRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProductResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProduct',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProductResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_product(
        self,
        request: main_models.DeleteProductRequest,
    ) -> main_models.DeleteProductResponse:
        runtime = RuntimeOptions()
        return self.delete_product_with_options(request, runtime)

    async def delete_product_async(
        self,
        request: main_models.DeleteProductRequest,
    ) -> main_models.DeleteProductResponse:
        runtime = RuntimeOptions()
        return await self.delete_product_with_options_async(request, runtime)

    def describe_dashboard_with_options(
        self,
        request: main_models.DescribeDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDashboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.app_type):
            query['AppType'] = request.app_type
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.proxy_action):
            query['ProxyAction'] = request.proxy_action
        if not DaraCore.is_null(request.service_name):
            query['ServiceName'] = request.service_name
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDashboard',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDashboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_dashboard_with_options_async(
        self,
        request: main_models.DescribeDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeDashboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.app_type):
            query['AppType'] = request.app_type
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.proxy_action):
            query['ProxyAction'] = request.proxy_action
        if not DaraCore.is_null(request.service_name):
            query['ServiceName'] = request.service_name
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeDashboard',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeDashboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_dashboard(
        self,
        request: main_models.DescribeDashboardRequest,
    ) -> main_models.DescribeDashboardResponse:
        runtime = RuntimeOptions()
        return self.describe_dashboard_with_options(request, runtime)

    async def describe_dashboard_async(
        self,
        request: main_models.DescribeDashboardRequest,
    ) -> main_models.DescribeDashboardResponse:
        runtime = RuntimeOptions()
        return await self.describe_dashboard_with_options_async(request, runtime)

    def list_apps_with_options(
        self,
        request: main_models.ListAppsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApps',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_apps_with_options_async(
        self,
        request: main_models.ListAppsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApps',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_apps(
        self,
        request: main_models.ListAppsRequest,
    ) -> main_models.ListAppsResponse:
        runtime = RuntimeOptions()
        return self.list_apps_with_options(request, runtime)

    async def list_apps_async(
        self,
        request: main_models.ListAppsRequest,
    ) -> main_models.ListAppsResponse:
        runtime = RuntimeOptions()
        return await self.list_apps_with_options_async(request, runtime)

    def list_products_with_options(
        self,
        request: main_models.ListProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListProductsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.offset):
            query['Offset'] = request.offset
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_name):
            query['ProductName'] = request.product_name
        if not DaraCore.is_null(request.search_key_word):
            query['SearchKeyWord'] = request.search_key_word
        if not DaraCore.is_null(request.simple):
            query['Simple'] = request.simple
        if not DaraCore.is_null(request.size):
            query['Size'] = request.size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProducts',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProductsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_products_with_options_async(
        self,
        request: main_models.ListProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListProductsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.offset):
            query['Offset'] = request.offset
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_name):
            query['ProductName'] = request.product_name
        if not DaraCore.is_null(request.search_key_word):
            query['SearchKeyWord'] = request.search_key_word
        if not DaraCore.is_null(request.simple):
            query['Simple'] = request.simple
        if not DaraCore.is_null(request.size):
            query['Size'] = request.size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProducts',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProductsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_products(
        self,
        request: main_models.ListProductsRequest,
    ) -> main_models.ListProductsResponse:
        runtime = RuntimeOptions()
        return self.list_products_with_options(request, runtime)

    async def list_products_async(
        self,
        request: main_models.ListProductsRequest,
    ) -> main_models.ListProductsResponse:
        runtime = RuntimeOptions()
        return await self.list_products_with_options_async(request, runtime)

    def modify_app_with_options(
        self,
        request: main_models.ModifyAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.encoded_icon):
            query['EncodedIcon'] = request.encoded_icon
        if not DaraCore.is_null(request.industry_id):
            query['IndustryId'] = request.industry_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyApp',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_app_with_options_async(
        self,
        request: main_models.ModifyAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.encoded_icon):
            query['EncodedIcon'] = request.encoded_icon
        if not DaraCore.is_null(request.industry_id):
            query['IndustryId'] = request.industry_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyApp',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_app(
        self,
        request: main_models.ModifyAppRequest,
    ) -> main_models.ModifyAppResponse:
        runtime = RuntimeOptions()
        return self.modify_app_with_options(request, runtime)

    async def modify_app_async(
        self,
        request: main_models.ModifyAppRequest,
    ) -> main_models.ModifyAppResponse:
        runtime = RuntimeOptions()
        return await self.modify_app_with_options_async(request, runtime)

    def modify_product_with_options(
        self,
        request: main_models.ModifyProductRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProductResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProduct',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProductResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_product_with_options_async(
        self,
        request: main_models.ModifyProductRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyProductResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyProduct',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyProductResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_product(
        self,
        request: main_models.ModifyProductRequest,
    ) -> main_models.ModifyProductResponse:
        runtime = RuntimeOptions()
        return self.modify_product_with_options(request, runtime)

    async def modify_product_async(
        self,
        request: main_models.ModifyProductRequest,
    ) -> main_models.ModifyProductResponse:
        runtime = RuntimeOptions()
        return await self.modify_product_with_options_async(request, runtime)

    def open_emas_service_with_options(
        self,
        request: main_models.OpenEmasServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OpenEmasServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'OpenEmasService',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenEmasServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_emas_service_with_options_async(
        self,
        request: main_models.OpenEmasServiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OpenEmasServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'OpenEmasService',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenEmasServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_emas_service(
        self,
        request: main_models.OpenEmasServiceRequest,
    ) -> main_models.OpenEmasServiceResponse:
        runtime = RuntimeOptions()
        return self.open_emas_service_with_options(request, runtime)

    async def open_emas_service_async(
        self,
        request: main_models.OpenEmasServiceRequest,
    ) -> main_models.OpenEmasServiceResponse:
        runtime = RuntimeOptions()
        return await self.open_emas_service_with_options_async(request, runtime)

    def query_app_info_with_options(
        self,
        request: main_models.QueryAppInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAppInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAppInfo',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAppInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_app_info_with_options_async(
        self,
        request: main_models.QueryAppInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAppInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAppInfo',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAppInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_app_info(
        self,
        request: main_models.QueryAppInfoRequest,
    ) -> main_models.QueryAppInfoResponse:
        runtime = RuntimeOptions()
        return self.query_app_info_with_options(request, runtime)

    async def query_app_info_async(
        self,
        request: main_models.QueryAppInfoRequest,
    ) -> main_models.QueryAppInfoResponse:
        runtime = RuntimeOptions()
        return await self.query_app_info_with_options_async(request, runtime)

    def query_app_security_info_with_options(
        self,
        request: main_models.QueryAppSecurityInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAppSecurityInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAppSecurityInfo',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAppSecurityInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_app_security_info_with_options_async(
        self,
        request: main_models.QueryAppSecurityInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAppSecurityInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAppSecurityInfo',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAppSecurityInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_app_security_info(
        self,
        request: main_models.QueryAppSecurityInfoRequest,
    ) -> main_models.QueryAppSecurityInfoResponse:
        runtime = RuntimeOptions()
        return self.query_app_security_info_with_options(request, runtime)

    async def query_app_security_info_async(
        self,
        request: main_models.QueryAppSecurityInfoRequest,
    ) -> main_models.QueryAppSecurityInfoResponse:
        runtime = RuntimeOptions()
        return await self.query_app_security_info_with_options_async(request, runtime)

    def query_product_info_with_options(
        self,
        request: main_models.QueryProductInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryProductInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryProductInfo',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryProductInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_product_info_with_options_async(
        self,
        request: main_models.QueryProductInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryProductInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product_id):
            query['ProductId'] = request.product_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryProductInfo',
            version = '2017-08-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryProductInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_product_info(
        self,
        request: main_models.QueryProductInfoRequest,
    ) -> main_models.QueryProductInfoResponse:
        runtime = RuntimeOptions()
        return self.query_product_info_with_options(request, runtime)

    async def query_product_info_async(
        self,
        request: main_models.QueryProductInfoRequest,
    ) -> main_models.QueryProductInfoResponse:
        runtime = RuntimeOptions()
        return await self.query_product_info_with_options_async(request, runtime)
