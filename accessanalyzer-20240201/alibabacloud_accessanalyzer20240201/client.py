# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_accessanalyzer20240201 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.core import DaraCore
from darabonba.runtime import RuntimeOptions

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'AccessAnalyzer'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('accessanalyzer', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def apply_archive_rule_with_options(
        self,
        request: main_models.ApplyArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ApplyArchiveRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.rule_name):
            query['RuleName'] = request.rule_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ApplyArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApplyArchiveRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def apply_archive_rule_with_options_async(
        self,
        request: main_models.ApplyArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ApplyArchiveRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.rule_name):
            query['RuleName'] = request.rule_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ApplyArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApplyArchiveRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def apply_archive_rule(
        self,
        request: main_models.ApplyArchiveRuleRequest,
    ) -> main_models.ApplyArchiveRuleResponse:
        runtime = RuntimeOptions()
        return self.apply_archive_rule_with_options(request, runtime)

    async def apply_archive_rule_async(
        self,
        request: main_models.ApplyArchiveRuleRequest,
    ) -> main_models.ApplyArchiveRuleResponse:
        runtime = RuntimeOptions()
        return await self.apply_archive_rule_with_options_async(request, runtime)

    def create_analyzer_with_options(
        self,
        request: main_models.CreateAnalyzerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAnalyzerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.configuration):
            body_flat['Configuration'] = request.configuration
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAnalyzer',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAnalyzerResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_analyzer_with_options_async(
        self,
        request: main_models.CreateAnalyzerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAnalyzerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.configuration):
            body_flat['Configuration'] = request.configuration
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAnalyzer',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAnalyzerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_analyzer(
        self,
        request: main_models.CreateAnalyzerRequest,
    ) -> main_models.CreateAnalyzerResponse:
        runtime = RuntimeOptions()
        return self.create_analyzer_with_options(request, runtime)

    async def create_analyzer_async(
        self,
        request: main_models.CreateAnalyzerRequest,
    ) -> main_models.CreateAnalyzerResponse:
        runtime = RuntimeOptions()
        return await self.create_analyzer_with_options_async(request, runtime)

    def create_archive_rule_with_options(
        self,
        request: main_models.CreateArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateArchiveRuleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.filter):
            body_flat['Filter'] = request.filter
        if not DaraCore.is_null(request.rule_name):
            body['RuleName'] = request.rule_name
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateArchiveRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_archive_rule_with_options_async(
        self,
        request: main_models.CreateArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateArchiveRuleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.filter):
            body_flat['Filter'] = request.filter
        if not DaraCore.is_null(request.rule_name):
            body['RuleName'] = request.rule_name
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateArchiveRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_archive_rule(
        self,
        request: main_models.CreateArchiveRuleRequest,
    ) -> main_models.CreateArchiveRuleResponse:
        runtime = RuntimeOptions()
        return self.create_archive_rule_with_options(request, runtime)

    async def create_archive_rule_async(
        self,
        request: main_models.CreateArchiveRuleRequest,
    ) -> main_models.CreateArchiveRuleResponse:
        runtime = RuntimeOptions()
        return await self.create_archive_rule_with_options_async(request, runtime)

    def delete_analyzer_with_options(
        self,
        request: main_models.DeleteAnalyzerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAnalyzerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAnalyzer',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAnalyzerResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_analyzer_with_options_async(
        self,
        request: main_models.DeleteAnalyzerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAnalyzerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAnalyzer',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAnalyzerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_analyzer(
        self,
        request: main_models.DeleteAnalyzerRequest,
    ) -> main_models.DeleteAnalyzerResponse:
        runtime = RuntimeOptions()
        return self.delete_analyzer_with_options(request, runtime)

    async def delete_analyzer_async(
        self,
        request: main_models.DeleteAnalyzerRequest,
    ) -> main_models.DeleteAnalyzerResponse:
        runtime = RuntimeOptions()
        return await self.delete_analyzer_with_options_async(request, runtime)

    def delete_archive_rule_with_options(
        self,
        request: main_models.DeleteArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteArchiveRuleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.rule_name):
            body['RuleName'] = request.rule_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteArchiveRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_archive_rule_with_options_async(
        self,
        request: main_models.DeleteArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteArchiveRuleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.rule_name):
            body['RuleName'] = request.rule_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteArchiveRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_archive_rule(
        self,
        request: main_models.DeleteArchiveRuleRequest,
    ) -> main_models.DeleteArchiveRuleResponse:
        runtime = RuntimeOptions()
        return self.delete_archive_rule_with_options(request, runtime)

    async def delete_archive_rule_async(
        self,
        request: main_models.DeleteArchiveRuleRequest,
    ) -> main_models.DeleteArchiveRuleResponse:
        runtime = RuntimeOptions()
        return await self.delete_archive_rule_with_options_async(request, runtime)

    def generate_finding_recommendation_with_options(
        self,
        request: main_models.GenerateFindingRecommendationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateFindingRecommendationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.finding_id):
            query['FindingId'] = request.finding_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateFindingRecommendation',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateFindingRecommendationResponse(),
            self.call_api(params, req, runtime)
        )

    async def generate_finding_recommendation_with_options_async(
        self,
        request: main_models.GenerateFindingRecommendationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateFindingRecommendationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.finding_id):
            query['FindingId'] = request.finding_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateFindingRecommendation',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateFindingRecommendationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def generate_finding_recommendation(
        self,
        request: main_models.GenerateFindingRecommendationRequest,
    ) -> main_models.GenerateFindingRecommendationResponse:
        runtime = RuntimeOptions()
        return self.generate_finding_recommendation_with_options(request, runtime)

    async def generate_finding_recommendation_async(
        self,
        request: main_models.GenerateFindingRecommendationRequest,
    ) -> main_models.GenerateFindingRecommendationResponse:
        runtime = RuntimeOptions()
        return await self.generate_finding_recommendation_with_options_async(request, runtime)

    def get_analyzed_resource_with_options(
        self,
        request: main_models.GetAnalyzedResourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAnalyzedResourceResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAnalyzedResource',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAnalyzedResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_analyzed_resource_with_options_async(
        self,
        request: main_models.GetAnalyzedResourceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAnalyzedResourceResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAnalyzedResource',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAnalyzedResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_analyzed_resource(
        self,
        request: main_models.GetAnalyzedResourceRequest,
    ) -> main_models.GetAnalyzedResourceResponse:
        runtime = RuntimeOptions()
        return self.get_analyzed_resource_with_options(request, runtime)

    async def get_analyzed_resource_async(
        self,
        request: main_models.GetAnalyzedResourceRequest,
    ) -> main_models.GetAnalyzedResourceResponse:
        runtime = RuntimeOptions()
        return await self.get_analyzed_resource_with_options_async(request, runtime)

    def get_analyzer_with_options(
        self,
        request: main_models.GetAnalyzerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAnalyzerResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAnalyzer',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAnalyzerResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_analyzer_with_options_async(
        self,
        request: main_models.GetAnalyzerRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAnalyzerResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAnalyzer',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAnalyzerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_analyzer(
        self,
        request: main_models.GetAnalyzerRequest,
    ) -> main_models.GetAnalyzerResponse:
        runtime = RuntimeOptions()
        return self.get_analyzer_with_options(request, runtime)

    async def get_analyzer_async(
        self,
        request: main_models.GetAnalyzerRequest,
    ) -> main_models.GetAnalyzerResponse:
        runtime = RuntimeOptions()
        return await self.get_analyzer_with_options_async(request, runtime)

    def get_archive_rule_with_options(
        self,
        request: main_models.GetArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetArchiveRuleResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetArchiveRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_archive_rule_with_options_async(
        self,
        request: main_models.GetArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetArchiveRuleResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetArchiveRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_archive_rule(
        self,
        request: main_models.GetArchiveRuleRequest,
    ) -> main_models.GetArchiveRuleResponse:
        runtime = RuntimeOptions()
        return self.get_archive_rule_with_options(request, runtime)

    async def get_archive_rule_async(
        self,
        request: main_models.GetArchiveRuleRequest,
    ) -> main_models.GetArchiveRuleResponse:
        runtime = RuntimeOptions()
        return await self.get_archive_rule_with_options_async(request, runtime)

    def get_finding_with_options(
        self,
        request: main_models.GetFindingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFindingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.finding_id):
            query['FindingId'] = request.finding_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFinding',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFindingResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_finding_with_options_async(
        self,
        request: main_models.GetFindingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFindingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.finding_id):
            query['FindingId'] = request.finding_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFinding',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFindingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_finding(
        self,
        request: main_models.GetFindingRequest,
    ) -> main_models.GetFindingResponse:
        runtime = RuntimeOptions()
        return self.get_finding_with_options(request, runtime)

    async def get_finding_async(
        self,
        request: main_models.GetFindingRequest,
    ) -> main_models.GetFindingResponse:
        runtime = RuntimeOptions()
        return await self.get_finding_with_options_async(request, runtime)

    def get_finding_recommendation_with_options(
        self,
        request: main_models.GetFindingRecommendationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFindingRecommendationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.finding_id):
            query['FindingId'] = request.finding_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFindingRecommendation',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFindingRecommendationResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_finding_recommendation_with_options_async(
        self,
        request: main_models.GetFindingRecommendationRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFindingRecommendationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.finding_id):
            query['FindingId'] = request.finding_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFindingRecommendation',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFindingRecommendationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_finding_recommendation(
        self,
        request: main_models.GetFindingRecommendationRequest,
    ) -> main_models.GetFindingRecommendationResponse:
        runtime = RuntimeOptions()
        return self.get_finding_recommendation_with_options(request, runtime)

    async def get_finding_recommendation_async(
        self,
        request: main_models.GetFindingRecommendationRequest,
    ) -> main_models.GetFindingRecommendationResponse:
        runtime = RuntimeOptions()
        return await self.get_finding_recommendation_with_options_async(request, runtime)

    def get_findings_statistics_with_options(
        self,
        request: main_models.GetFindingsStatisticsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFindingsStatisticsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFindingsStatistics',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFindingsStatisticsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_findings_statistics_with_options_async(
        self,
        request: main_models.GetFindingsStatisticsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFindingsStatisticsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFindingsStatistics',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFindingsStatisticsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_findings_statistics(
        self,
        request: main_models.GetFindingsStatisticsRequest,
    ) -> main_models.GetFindingsStatisticsResponse:
        runtime = RuntimeOptions()
        return self.get_findings_statistics_with_options(request, runtime)

    async def get_findings_statistics_async(
        self,
        request: main_models.GetFindingsStatisticsRequest,
    ) -> main_models.GetFindingsStatisticsResponse:
        runtime = RuntimeOptions()
        return await self.get_findings_statistics_with_options_async(request, runtime)

    def list_analyzed_resources_with_options(
        self,
        request: main_models.ListAnalyzedResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAnalyzedResourcesResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAnalyzedResources',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAnalyzedResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_analyzed_resources_with_options_async(
        self,
        request: main_models.ListAnalyzedResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAnalyzedResourcesResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAnalyzedResources',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAnalyzedResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_analyzed_resources(
        self,
        request: main_models.ListAnalyzedResourcesRequest,
    ) -> main_models.ListAnalyzedResourcesResponse:
        runtime = RuntimeOptions()
        return self.list_analyzed_resources_with_options(request, runtime)

    async def list_analyzed_resources_async(
        self,
        request: main_models.ListAnalyzedResourcesRequest,
    ) -> main_models.ListAnalyzedResourcesResponse:
        runtime = RuntimeOptions()
        return await self.list_analyzed_resources_with_options_async(request, runtime)

    def list_analyzers_with_options(
        self,
        request: main_models.ListAnalyzersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAnalyzersResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAnalyzers',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAnalyzersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_analyzers_with_options_async(
        self,
        request: main_models.ListAnalyzersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAnalyzersResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAnalyzers',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAnalyzersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_analyzers(
        self,
        request: main_models.ListAnalyzersRequest,
    ) -> main_models.ListAnalyzersResponse:
        runtime = RuntimeOptions()
        return self.list_analyzers_with_options(request, runtime)

    async def list_analyzers_async(
        self,
        request: main_models.ListAnalyzersRequest,
    ) -> main_models.ListAnalyzersResponse:
        runtime = RuntimeOptions()
        return await self.list_analyzers_with_options_async(request, runtime)

    def list_archive_rules_with_options(
        self,
        request: main_models.ListArchiveRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListArchiveRulesResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListArchiveRules',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListArchiveRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_archive_rules_with_options_async(
        self,
        request: main_models.ListArchiveRulesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListArchiveRulesResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListArchiveRules',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListArchiveRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_archive_rules(
        self,
        request: main_models.ListArchiveRulesRequest,
    ) -> main_models.ListArchiveRulesResponse:
        runtime = RuntimeOptions()
        return self.list_archive_rules_with_options(request, runtime)

    async def list_archive_rules_async(
        self,
        request: main_models.ListArchiveRulesRequest,
    ) -> main_models.ListArchiveRulesResponse:
        runtime = RuntimeOptions()
        return await self.list_archive_rules_with_options_async(request, runtime)

    def list_findings_with_options(
        self,
        request: main_models.ListFindingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFindingsResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFindings',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFindingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_findings_with_options_async(
        self,
        request: main_models.ListFindingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFindingsResponse:
        request.validate()
        query = Utils.query(request.to_map())
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFindings',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'GET',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFindingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_findings(
        self,
        request: main_models.ListFindingsRequest,
    ) -> main_models.ListFindingsResponse:
        runtime = RuntimeOptions()
        return self.list_findings_with_options(request, runtime)

    async def list_findings_async(
        self,
        request: main_models.ListFindingsRequest,
    ) -> main_models.ListFindingsResponse:
        runtime = RuntimeOptions()
        return await self.list_findings_with_options_async(request, runtime)

    def start_resource_scan_with_options(
        self,
        request: main_models.StartResourceScanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartResourceScanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.resource_arn):
            query['ResourceArn'] = request.resource_arn
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartResourceScan',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartResourceScanResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_resource_scan_with_options_async(
        self,
        request: main_models.StartResourceScanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartResourceScanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.analyzer_name):
            query['AnalyzerName'] = request.analyzer_name
        if not DaraCore.is_null(request.resource_arn):
            query['ResourceArn'] = request.resource_arn
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartResourceScan',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartResourceScanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_resource_scan(
        self,
        request: main_models.StartResourceScanRequest,
    ) -> main_models.StartResourceScanResponse:
        runtime = RuntimeOptions()
        return self.start_resource_scan_with_options(request, runtime)

    async def start_resource_scan_async(
        self,
        request: main_models.StartResourceScanRequest,
    ) -> main_models.StartResourceScanResponse:
        runtime = RuntimeOptions()
        return await self.start_resource_scan_with_options_async(request, runtime)

    def update_archive_rule_with_options(
        self,
        request: main_models.UpdateArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateArchiveRuleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.filter):
            body_flat['Filter'] = request.filter
        if not DaraCore.is_null(request.rule_name):
            body['RuleName'] = request.rule_name
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateArchiveRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_archive_rule_with_options_async(
        self,
        request: main_models.UpdateArchiveRuleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateArchiveRuleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.filter):
            body_flat['Filter'] = request.filter
        if not DaraCore.is_null(request.rule_name):
            body['RuleName'] = request.rule_name
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateArchiveRule',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateArchiveRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_archive_rule(
        self,
        request: main_models.UpdateArchiveRuleRequest,
    ) -> main_models.UpdateArchiveRuleResponse:
        runtime = RuntimeOptions()
        return self.update_archive_rule_with_options(request, runtime)

    async def update_archive_rule_async(
        self,
        request: main_models.UpdateArchiveRuleRequest,
    ) -> main_models.UpdateArchiveRuleResponse:
        runtime = RuntimeOptions()
        return await self.update_archive_rule_with_options_async(request, runtime)

    def update_findings_with_options(
        self,
        request: main_models.UpdateFindingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateFindingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.finding_ids):
            body_flat['FindingIds'] = request.finding_ids
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateFindings',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateFindingsResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_findings_with_options_async(
        self,
        request: main_models.UpdateFindingsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateFindingsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.analyzer_name):
            body['AnalyzerName'] = request.analyzer_name
        body_flat = {}
        if not DaraCore.is_null(request.finding_ids):
            body_flat['FindingIds'] = request.finding_ids
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        body = DaraCore.merge({}, body, Utils.query(body_flat))
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateFindings',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateFindingsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_findings(
        self,
        request: main_models.UpdateFindingsRequest,
    ) -> main_models.UpdateFindingsResponse:
        runtime = RuntimeOptions()
        return self.update_findings_with_options(request, runtime)

    async def update_findings_async(
        self,
        request: main_models.UpdateFindingsRequest,
    ) -> main_models.UpdateFindingsResponse:
        runtime = RuntimeOptions()
        return await self.update_findings_with_options_async(request, runtime)

    def validate_policy_with_options(
        self,
        request: main_models.ValidatePolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ValidatePolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.policy_document):
            body['PolicyDocument'] = request.policy_document
        if not DaraCore.is_null(request.policy_type):
            body['PolicyType'] = request.policy_type
        if not DaraCore.is_null(request.validate_policy_resource_type):
            body['ValidatePolicyResourceType'] = request.validate_policy_resource_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ValidatePolicy',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ValidatePolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def validate_policy_with_options_async(
        self,
        request: main_models.ValidatePolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ValidatePolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.policy_document):
            body['PolicyDocument'] = request.policy_document
        if not DaraCore.is_null(request.policy_type):
            body['PolicyType'] = request.policy_type
        if not DaraCore.is_null(request.validate_policy_resource_type):
            body['ValidatePolicyResourceType'] = request.validate_policy_resource_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ValidatePolicy',
            version = '2024-02-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ValidatePolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def validate_policy(
        self,
        request: main_models.ValidatePolicyRequest,
    ) -> main_models.ValidatePolicyResponse:
        runtime = RuntimeOptions()
        return self.validate_policy_with_options(request, runtime)

    async def validate_policy_async(
        self,
        request: main_models.ValidatePolicyRequest,
    ) -> main_models.ValidatePolicyResponse:
        runtime = RuntimeOptions()
        return await self.validate_policy_with_options_async(request, runtime)
