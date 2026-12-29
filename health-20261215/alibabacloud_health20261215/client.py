# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_health20261215 import models as main_models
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
        self._product_id = 'Health'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'central'
        self._endpoint_map = {
            'cn-hangzhou': 'health-vpc.cn-hangzhou.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('health', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def get_incident_with_options(
        self,
        request: main_models.GetIncidentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetIncidentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIncident',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIncidentResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_incident_with_options_async(
        self,
        request: main_models.GetIncidentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetIncidentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIncident',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIncidentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_incident(
        self,
        request: main_models.GetIncidentRequest,
    ) -> main_models.GetIncidentResponse:
        runtime = RuntimeOptions()
        return self.get_incident_with_options(request, runtime)

    async def get_incident_async(
        self,
        request: main_models.GetIncidentRequest,
    ) -> main_models.GetIncidentResponse:
        runtime = RuntimeOptions()
        return await self.get_incident_with_options_async(request, runtime)

    def get_incident_api_gray_status_with_options(
        self,
        request: main_models.GetIncidentApiGrayStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetIncidentApiGrayStatusResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetIncidentApiGrayStatus',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIncidentApiGrayStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_incident_api_gray_status_with_options_async(
        self,
        request: main_models.GetIncidentApiGrayStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetIncidentApiGrayStatusResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetIncidentApiGrayStatus',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIncidentApiGrayStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_incident_api_gray_status(
        self,
        request: main_models.GetIncidentApiGrayStatusRequest,
    ) -> main_models.GetIncidentApiGrayStatusResponse:
        runtime = RuntimeOptions()
        return self.get_incident_api_gray_status_with_options(request, runtime)

    async def get_incident_api_gray_status_async(
        self,
        request: main_models.GetIncidentApiGrayStatusRequest,
    ) -> main_models.GetIncidentApiGrayStatusResponse:
        runtime = RuntimeOptions()
        return await self.get_incident_api_gray_status_with_options_async(request, runtime)

    def list_incident_impact_products_with_options(
        self,
        request: main_models.ListIncidentImpactProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentImpactProductsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentImpactProducts',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentImpactProductsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_incident_impact_products_with_options_async(
        self,
        request: main_models.ListIncidentImpactProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentImpactProductsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentImpactProducts',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentImpactProductsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_incident_impact_products(
        self,
        request: main_models.ListIncidentImpactProductsRequest,
    ) -> main_models.ListIncidentImpactProductsResponse:
        runtime = RuntimeOptions()
        return self.list_incident_impact_products_with_options(request, runtime)

    async def list_incident_impact_products_async(
        self,
        request: main_models.ListIncidentImpactProductsRequest,
    ) -> main_models.ListIncidentImpactProductsResponse:
        runtime = RuntimeOptions()
        return await self.list_incident_impact_products_with_options_async(request, runtime)

    def list_incident_impact_regions_with_options(
        self,
        request: main_models.ListIncidentImpactRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentImpactRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentImpactRegions',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentImpactRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_incident_impact_regions_with_options_async(
        self,
        request: main_models.ListIncidentImpactRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentImpactRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentImpactRegions',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentImpactRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_incident_impact_regions(
        self,
        request: main_models.ListIncidentImpactRegionsRequest,
    ) -> main_models.ListIncidentImpactRegionsResponse:
        runtime = RuntimeOptions()
        return self.list_incident_impact_regions_with_options(request, runtime)

    async def list_incident_impact_regions_async(
        self,
        request: main_models.ListIncidentImpactRegionsRequest,
    ) -> main_models.ListIncidentImpactRegionsResponse:
        runtime = RuntimeOptions()
        return await self.list_incident_impact_regions_with_options_async(request, runtime)

    def list_incident_impact_resources_with_options(
        self,
        request: main_models.ListIncidentImpactResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentImpactResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentImpactResources',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentImpactResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_incident_impact_resources_with_options_async(
        self,
        request: main_models.ListIncidentImpactResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentImpactResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentImpactResources',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentImpactResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_incident_impact_resources(
        self,
        request: main_models.ListIncidentImpactResourcesRequest,
    ) -> main_models.ListIncidentImpactResourcesResponse:
        runtime = RuntimeOptions()
        return self.list_incident_impact_resources_with_options(request, runtime)

    async def list_incident_impact_resources_async(
        self,
        request: main_models.ListIncidentImpactResourcesRequest,
    ) -> main_models.ListIncidentImpactResourcesResponse:
        runtime = RuntimeOptions()
        return await self.list_incident_impact_resources_with_options_async(request, runtime)

    def list_incident_progress_with_options(
        self,
        request: main_models.ListIncidentProgressRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentProgress',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentProgressResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_incident_progress_with_options_async(
        self,
        request: main_models.ListIncidentProgressRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.incident_id):
            query['IncidentId'] = request.incident_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidentProgress',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentProgressResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_incident_progress(
        self,
        request: main_models.ListIncidentProgressRequest,
    ) -> main_models.ListIncidentProgressResponse:
        runtime = RuntimeOptions()
        return self.list_incident_progress_with_options(request, runtime)

    async def list_incident_progress_async(
        self,
        request: main_models.ListIncidentProgressRequest,
    ) -> main_models.ListIncidentProgressResponse:
        runtime = RuntimeOptions()
        return await self.list_incident_progress_with_options_async(request, runtime)

    def list_incidents_with_options(
        self,
        request: main_models.ListIncidentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.region_code):
            query['RegionCode'] = request.region_code
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidents',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_incidents_with_options_async(
        self,
        request: main_models.ListIncidentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListIncidentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.region_code):
            query['RegionCode'] = request.region_code
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListIncidents',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListIncidentsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_incidents(
        self,
        request: main_models.ListIncidentsRequest,
    ) -> main_models.ListIncidentsResponse:
        runtime = RuntimeOptions()
        return self.list_incidents_with_options(request, runtime)

    async def list_incidents_async(
        self,
        request: main_models.ListIncidentsRequest,
    ) -> main_models.ListIncidentsResponse:
        runtime = RuntimeOptions()
        return await self.list_incidents_with_options_async(request, runtime)

    def list_service_incidents_with_options(
        self,
        request: main_models.ListServiceIncidentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceIncidentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.region_code):
            query['RegionCode'] = request.region_code
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceIncidents',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceIncidentsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_service_incidents_with_options_async(
        self,
        request: main_models.ListServiceIncidentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceIncidentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.region_code):
            query['RegionCode'] = request.region_code
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceIncidents',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceIncidentsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_service_incidents(
        self,
        request: main_models.ListServiceIncidentsRequest,
    ) -> main_models.ListServiceIncidentsResponse:
        runtime = RuntimeOptions()
        return self.list_service_incidents_with_options(request, runtime)

    async def list_service_incidents_async(
        self,
        request: main_models.ListServiceIncidentsRequest,
    ) -> main_models.ListServiceIncidentsResponse:
        runtime = RuntimeOptions()
        return await self.list_service_incidents_with_options_async(request, runtime)

    def list_supported_products_with_options(
        self,
        request: main_models.ListSupportedProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSupportedProductsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListSupportedProducts',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSupportedProductsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_supported_products_with_options_async(
        self,
        request: main_models.ListSupportedProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSupportedProductsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListSupportedProducts',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSupportedProductsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_supported_products(
        self,
        request: main_models.ListSupportedProductsRequest,
    ) -> main_models.ListSupportedProductsResponse:
        runtime = RuntimeOptions()
        return self.list_supported_products_with_options(request, runtime)

    async def list_supported_products_async(
        self,
        request: main_models.ListSupportedProductsRequest,
    ) -> main_models.ListSupportedProductsResponse:
        runtime = RuntimeOptions()
        return await self.list_supported_products_with_options_async(request, runtime)

    def list_supported_regions_with_options(
        self,
        request: main_models.ListSupportedRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSupportedRegionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListSupportedRegions',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSupportedRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_supported_regions_with_options_async(
        self,
        request: main_models.ListSupportedRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSupportedRegionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'ListSupportedRegions',
            version = '2026-12-15',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSupportedRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_supported_regions(
        self,
        request: main_models.ListSupportedRegionsRequest,
    ) -> main_models.ListSupportedRegionsResponse:
        runtime = RuntimeOptions()
        return self.list_supported_regions_with_options(request, runtime)

    async def list_supported_regions_async(
        self,
        request: main_models.ListSupportedRegionsRequest,
    ) -> main_models.ListSupportedRegionsResponse:
        runtime = RuntimeOptions()
        return await self.list_supported_regions_with_options_async(request, runtime)
