# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_bdrc20230808 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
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
        self._product_id = 'BDRC'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('bdrc', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def archive_agent_session_with_options(
        self,
        session_id: str,
        request: main_models.ArchiveAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ArchiveAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ArchiveAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/archive',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ArchiveAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def archive_agent_session_with_options_async(
        self,
        session_id: str,
        request: main_models.ArchiveAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ArchiveAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ArchiveAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/archive',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ArchiveAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def archive_agent_session(
        self,
        session_id: str,
        request: main_models.ArchiveAgentSessionRequest,
    ) -> main_models.ArchiveAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.archive_agent_session_with_options(session_id, request, headers, runtime)

    async def archive_agent_session_async(
        self,
        session_id: str,
        request: main_models.ArchiveAgentSessionRequest,
    ) -> main_models.ArchiveAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.archive_agent_session_with_options_async(session_id, request, headers, runtime)

    def check_rules_with_options(
        self,
        request: main_models.CheckRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CheckRulesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.rule_id):
            body['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CheckRules',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/rules/check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_rules_with_options_async(
        self,
        request: main_models.CheckRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CheckRulesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.rule_id):
            body['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CheckRules',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/rules/check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_rules(
        self,
        request: main_models.CheckRulesRequest,
    ) -> main_models.CheckRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.check_rules_with_options(request, headers, runtime)

    async def check_rules_async(
        self,
        request: main_models.CheckRulesRequest,
    ) -> main_models.CheckRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.check_rules_with_options_async(request, headers, runtime)

    def close_bdrc_service_with_options(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CloseBdrcServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CloseBdrcService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/service/close',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloseBdrcServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def close_bdrc_service_with_options_async(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CloseBdrcServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CloseBdrcService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/service/close',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloseBdrcServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def close_bdrc_service(self) -> main_models.CloseBdrcServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.close_bdrc_service_with_options(headers, runtime)

    async def close_bdrc_service_async(self) -> main_models.CloseBdrcServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.close_bdrc_service_with_options_async(headers, runtime)

    def create_agent_session_with_options(
        self,
        request: main_models.CreateAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentSessionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_agent_session_with_options_async(
        self,
        request: main_models.CreateAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentSessionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_agent_session(
        self,
        request: main_models.CreateAgentSessionRequest,
    ) -> main_models.CreateAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_agent_session_with_options(request, headers, runtime)

    async def create_agent_session_async(
        self,
        request: main_models.CreateAgentSessionRequest,
    ) -> main_models.CreateAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_agent_session_with_options_async(request, headers, runtime)

    def create_protection_policy_with_options(
        self,
        tmp_req: main_models.CreateProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateProtectionPolicyResponse:
        tmp_req.validate()
        request = main_models.CreateProtectionPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bound_resource_category_ids):
            request.bound_resource_category_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.bound_resource_category_ids, 'BoundResourceCategoryIds', 'json')
        if not DaraCore.is_null(tmp_req.sub_protection_policies):
            request.sub_protection_policies_shrink = Utils.array_to_string_with_specified_style(tmp_req.sub_protection_policies, 'SubProtectionPolicies', 'json')
        body = {}
        if not DaraCore.is_null(request.bound_resource_category_ids_shrink):
            body['BoundResourceCategoryIds'] = request.bound_resource_category_ids_shrink
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.protection_policy_name):
            body['ProtectionPolicyName'] = request.protection_policy_name
        if not DaraCore.is_null(request.protection_policy_region_id):
            body['ProtectionPolicyRegionId'] = request.protection_policy_region_id
        if not DaraCore.is_null(request.sub_protection_policies_shrink):
            body['SubProtectionPolicies'] = request.sub_protection_policies_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProtectionPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_protection_policy_with_options_async(
        self,
        tmp_req: main_models.CreateProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateProtectionPolicyResponse:
        tmp_req.validate()
        request = main_models.CreateProtectionPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bound_resource_category_ids):
            request.bound_resource_category_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.bound_resource_category_ids, 'BoundResourceCategoryIds', 'json')
        if not DaraCore.is_null(tmp_req.sub_protection_policies):
            request.sub_protection_policies_shrink = Utils.array_to_string_with_specified_style(tmp_req.sub_protection_policies, 'SubProtectionPolicies', 'json')
        body = {}
        if not DaraCore.is_null(request.bound_resource_category_ids_shrink):
            body['BoundResourceCategoryIds'] = request.bound_resource_category_ids_shrink
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.protection_policy_name):
            body['ProtectionPolicyName'] = request.protection_policy_name
        if not DaraCore.is_null(request.protection_policy_region_id):
            body['ProtectionPolicyRegionId'] = request.protection_policy_region_id
        if not DaraCore.is_null(request.sub_protection_policies_shrink):
            body['SubProtectionPolicies'] = request.sub_protection_policies_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProtectionPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_protection_policy(
        self,
        request: main_models.CreateProtectionPolicyRequest,
    ) -> main_models.CreateProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_protection_policy_with_options(request, headers, runtime)

    async def create_protection_policy_async(
        self,
        request: main_models.CreateProtectionPolicyRequest,
    ) -> main_models.CreateProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_protection_policy_with_options_async(request, headers, runtime)

    def create_resource_category_with_options(
        self,
        request: main_models.CreateResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateResourceCategoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_category_name):
            body['ResourceCategoryName'] = request.resource_category_name
        if not DaraCore.is_null(request.resource_matcher):
            body['ResourceMatcher'] = request.resource_matcher
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateResourceCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_resource_category_with_options_async(
        self,
        request: main_models.CreateResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateResourceCategoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_category_name):
            body['ResourceCategoryName'] = request.resource_category_name
        if not DaraCore.is_null(request.resource_matcher):
            body['ResourceMatcher'] = request.resource_matcher
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateResourceCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_resource_category(
        self,
        request: main_models.CreateResourceCategoryRequest,
    ) -> main_models.CreateResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_resource_category_with_options(request, headers, runtime)

    async def create_resource_category_async(
        self,
        request: main_models.CreateResourceCategoryRequest,
    ) -> main_models.CreateResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_resource_category_with_options_async(request, headers, runtime)

    def delete_agent_session_with_options(
        self,
        session_id: str,
        request: main_models.DeleteAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_agent_session_with_options_async(
        self,
        session_id: str,
        request: main_models.DeleteAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_agent_session(
        self,
        session_id: str,
        request: main_models.DeleteAgentSessionRequest,
    ) -> main_models.DeleteAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_agent_session_with_options(session_id, request, headers, runtime)

    async def delete_agent_session_async(
        self,
        session_id: str,
        request: main_models.DeleteAgentSessionRequest,
    ) -> main_models.DeleteAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_agent_session_with_options_async(session_id, request, headers, runtime)

    def delete_protection_policy_with_options(
        self,
        protection_policy_id: str,
        request: main_models.DeleteProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProtectionPolicyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProtectionPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_protection_policy_with_options_async(
        self,
        protection_policy_id: str,
        request: main_models.DeleteProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProtectionPolicyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProtectionPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_protection_policy(
        self,
        protection_policy_id: str,
        request: main_models.DeleteProtectionPolicyRequest,
    ) -> main_models.DeleteProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_protection_policy_with_options(protection_policy_id, request, headers, runtime)

    async def delete_protection_policy_async(
        self,
        protection_policy_id: str,
        request: main_models.DeleteProtectionPolicyRequest,
    ) -> main_models.DeleteProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_protection_policy_with_options_async(protection_policy_id, request, headers, runtime)

    def delete_resource_category_with_options(
        self,
        request: main_models.DeleteResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteResourceCategoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_category_id):
            body['ResourceCategoryId'] = request.resource_category_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/delete',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteResourceCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_resource_category_with_options_async(
        self,
        request: main_models.DeleteResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteResourceCategoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_category_id):
            body['ResourceCategoryId'] = request.resource_category_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/delete',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteResourceCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_resource_category(
        self,
        request: main_models.DeleteResourceCategoryRequest,
    ) -> main_models.DeleteResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_resource_category_with_options(request, headers, runtime)

    async def delete_resource_category_async(
        self,
        request: main_models.DeleteResourceCategoryRequest,
    ) -> main_models.DeleteResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_resource_category_with_options_async(request, headers, runtime)

    def describe_check_details_with_options(
        self,
        request: main_models.DescribeCheckDetailsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCheckDetailsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_arn):
            query['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCheckDetails',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/check-details',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCheckDetailsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_check_details_with_options_async(
        self,
        request: main_models.DescribeCheckDetailsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeCheckDetailsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_arn):
            query['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.rule_id):
            query['RuleId'] = request.rule_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeCheckDetails',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/check-details',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeCheckDetailsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_check_details(
        self,
        request: main_models.DescribeCheckDetailsRequest,
    ) -> main_models.DescribeCheckDetailsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_check_details_with_options(request, headers, runtime)

    async def describe_check_details_async(
        self,
        request: main_models.DescribeCheckDetailsRequest,
    ) -> main_models.DescribeCheckDetailsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_check_details_with_options_async(request, headers, runtime)

    def describe_product_data_redundancy_type_stat_with_options(
        self,
        tmp_req: main_models.DescribeProductDataRedundancyTypeStatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProductDataRedundancyTypeStatResponse:
        tmp_req.validate()
        request = main_models.DescribeProductDataRedundancyTypeStatShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProductDataRedundancyTypeStat',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products/data-redundancy-type-stat',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProductDataRedundancyTypeStatResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_product_data_redundancy_type_stat_with_options_async(
        self,
        tmp_req: main_models.DescribeProductDataRedundancyTypeStatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProductDataRedundancyTypeStatResponse:
        tmp_req.validate()
        request = main_models.DescribeProductDataRedundancyTypeStatShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProductDataRedundancyTypeStat',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products/data-redundancy-type-stat',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProductDataRedundancyTypeStatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_product_data_redundancy_type_stat(
        self,
        request: main_models.DescribeProductDataRedundancyTypeStatRequest,
    ) -> main_models.DescribeProductDataRedundancyTypeStatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_product_data_redundancy_type_stat_with_options(request, headers, runtime)

    async def describe_product_data_redundancy_type_stat_async(
        self,
        request: main_models.DescribeProductDataRedundancyTypeStatRequest,
    ) -> main_models.DescribeProductDataRedundancyTypeStatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_product_data_redundancy_type_stat_with_options_async(request, headers, runtime)

    def describe_products_with_options(
        self,
        tmp_req: main_models.DescribeProductsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProductsResponse:
        tmp_req.validate()
        request = main_models.DescribeProductsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProducts',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProductsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_products_with_options_async(
        self,
        tmp_req: main_models.DescribeProductsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeProductsResponse:
        tmp_req.validate()
        request = main_models.DescribeProductsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.product_type):
            query['ProductType'] = request.product_type
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeProducts',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeProductsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_products(
        self,
        request: main_models.DescribeProductsRequest,
    ) -> main_models.DescribeProductsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_products_with_options(request, headers, runtime)

    async def describe_products_async(
        self,
        request: main_models.DescribeProductsRequest,
    ) -> main_models.DescribeProductsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_products_with_options_async(request, headers, runtime)

    def describe_regions_with_options(
        self,
        request: main_models.DescribeRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/regions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_regions_with_options_async(
        self,
        request: main_models.DescribeRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/regions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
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
        headers = {}
        return self.describe_regions_with_options(request, headers, runtime)

    async def describe_regions_async(
        self,
        request: main_models.DescribeRegionsRequest,
    ) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_regions_with_options_async(request, headers, runtime)

    def describe_resources_with_options(
        self,
        tmp_req: main_models.DescribeResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeResourcesResponse:
        tmp_req.validate()
        request = main_models.DescribeResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.data_redundancy_type):
            query['DataRedundancyType'] = request.data_redundancy_type
        if not DaraCore.is_null(request.failed_rule_template):
            query['FailedRuleTemplate'] = request.failed_rule_template
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_arn):
            query['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.storage_class):
            query['StorageClass'] = request.storage_class
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_resources_with_options_async(
        self,
        tmp_req: main_models.DescribeResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeResourcesResponse:
        tmp_req.validate()
        request = main_models.DescribeResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.data_redundancy_type):
            query['DataRedundancyType'] = request.data_redundancy_type
        if not DaraCore.is_null(request.failed_rule_template):
            query['FailedRuleTemplate'] = request.failed_rule_template
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_arn):
            query['ResourceArn'] = request.resource_arn
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.storage_class):
            query['StorageClass'] = request.storage_class
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_resources(
        self,
        request: main_models.DescribeResourcesRequest,
    ) -> main_models.DescribeResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_resources_with_options(request, headers, runtime)

    async def describe_resources_async(
        self,
        request: main_models.DescribeResourcesRequest,
    ) -> main_models.DescribeResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_resources_with_options_async(request, headers, runtime)

    def describe_rules_with_options(
        self,
        tmp_req: main_models.DescribeRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRulesResponse:
        tmp_req.validate()
        request = main_models.DescribeRulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRules',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/rules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_rules_with_options_async(
        self,
        tmp_req: main_models.DescribeRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRulesResponse:
        tmp_req.validate()
        request = main_models.DescribeRulesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRules',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/rules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_rules(
        self,
        request: main_models.DescribeRulesRequest,
    ) -> main_models.DescribeRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_rules_with_options(request, headers, runtime)

    async def describe_rules_async(
        self,
        request: main_models.DescribeRulesRequest,
    ) -> main_models.DescribeRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_rules_with_options_async(request, headers, runtime)

    def describe_task_with_options(
        self,
        task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTaskResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeTask',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tasks/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_task_with_options_async(
        self,
        task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTaskResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeTask',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tasks/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_task(
        self,
        task_id: str,
    ) -> main_models.DescribeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_task_with_options(task_id, headers, runtime)

    async def describe_task_async(
        self,
        task_id: str,
    ) -> main_models.DescribeTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_task_with_options_async(task_id, headers, runtime)

    def describe_tasks_with_options(
        self,
        request: main_models.DescribeTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.task_status):
            query['TaskStatus'] = request.task_status
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTasks',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_tasks_with_options_async(
        self,
        request: main_models.DescribeTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.task_status):
            query['TaskStatus'] = request.task_status
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTasks',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_tasks(
        self,
        request: main_models.DescribeTasksRequest,
    ) -> main_models.DescribeTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_tasks_with_options(request, headers, runtime)

    async def describe_tasks_async(
        self,
        request: main_models.DescribeTasksRequest,
    ) -> main_models.DescribeTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_tasks_with_options_async(request, headers, runtime)

    def describe_top_risky_resources_with_options(
        self,
        tmp_req: main_models.DescribeTopRiskyResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTopRiskyResourcesResponse:
        tmp_req.validate()
        request = main_models.DescribeTopRiskyResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTopRiskyResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/top-risky',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTopRiskyResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_top_risky_resources_with_options_async(
        self,
        tmp_req: main_models.DescribeTopRiskyResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTopRiskyResourcesResponse:
        tmp_req.validate()
        request = main_models.DescribeTopRiskyResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_owner_ids):
            request.resource_owner_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_owner_ids, 'ResourceOwnerIds', 'json')
        query = {}
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_owner_ids_shrink):
            query['ResourceOwnerIds'] = request.resource_owner_ids_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTopRiskyResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/top-risky',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTopRiskyResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_top_risky_resources(
        self,
        request: main_models.DescribeTopRiskyResourcesRequest,
    ) -> main_models.DescribeTopRiskyResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_top_risky_resources_with_options(request, headers, runtime)

    async def describe_top_risky_resources_async(
        self,
        request: main_models.DescribeTopRiskyResourcesRequest,
    ) -> main_models.DescribeTopRiskyResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_top_risky_resources_with_options_async(request, headers, runtime)

    def disable_check_product_with_options(
        self,
        request: main_models.DisableCheckProductRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableCheckProductResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DisableCheckProduct',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products/disable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableCheckProductResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_check_product_with_options_async(
        self,
        request: main_models.DisableCheckProductRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableCheckProductResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DisableCheckProduct',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products/disable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableCheckProductResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_check_product(
        self,
        request: main_models.DisableCheckProductRequest,
    ) -> main_models.DisableCheckProductResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_check_product_with_options(request, headers, runtime)

    async def disable_check_product_async(
        self,
        request: main_models.DisableCheckProductRequest,
    ) -> main_models.DisableCheckProductResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_check_product_with_options_async(request, headers, runtime)

    def disable_check_resource_with_options(
        self,
        request: main_models.DisableCheckResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableCheckResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DisableCheckResource',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/disable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableCheckResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_check_resource_with_options_async(
        self,
        request: main_models.DisableCheckResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DisableCheckResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DisableCheckResource',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/disable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableCheckResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_check_resource(
        self,
        request: main_models.DisableCheckResourceRequest,
    ) -> main_models.DisableCheckResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.disable_check_resource_with_options(request, headers, runtime)

    async def disable_check_resource_async(
        self,
        request: main_models.DisableCheckResourceRequest,
    ) -> main_models.DisableCheckResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.disable_check_resource_with_options_async(request, headers, runtime)

    def enable_check_product_with_options(
        self,
        request: main_models.EnableCheckProductRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableCheckProductResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EnableCheckProduct',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products/enable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableCheckProductResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_check_product_with_options_async(
        self,
        request: main_models.EnableCheckProductRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableCheckProductResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.product_type):
            body['ProductType'] = request.product_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EnableCheckProduct',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/products/enable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableCheckProductResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_check_product(
        self,
        request: main_models.EnableCheckProductRequest,
    ) -> main_models.EnableCheckProductResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_check_product_with_options(request, headers, runtime)

    async def enable_check_product_async(
        self,
        request: main_models.EnableCheckProductRequest,
    ) -> main_models.EnableCheckProductResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_check_product_with_options_async(request, headers, runtime)

    def enable_check_resource_with_options(
        self,
        request: main_models.EnableCheckResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableCheckResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EnableCheckResource',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/enable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableCheckResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_check_resource_with_options_async(
        self,
        request: main_models.EnableCheckResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableCheckResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_arn):
            body['ResourceArn'] = request.resource_arn
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EnableCheckResource',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/enable-check',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableCheckResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_check_resource(
        self,
        request: main_models.EnableCheckResourceRequest,
    ) -> main_models.EnableCheckResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_check_resource_with_options(request, headers, runtime)

    async def enable_check_resource_async(
        self,
        request: main_models.EnableCheckResourceRequest,
    ) -> main_models.EnableCheckResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_check_resource_with_options_async(request, headers, runtime)

    def enable_cross_account_management_with_options(
        self,
        request: main_models.EnableCrossAccountManagementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableCrossAccountManagementResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'EnableCrossAccountManagement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cross-accounts/enable-management',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableCrossAccountManagementResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_cross_account_management_with_options_async(
        self,
        request: main_models.EnableCrossAccountManagementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EnableCrossAccountManagementResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'EnableCrossAccountManagement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cross-accounts/enable-management',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableCrossAccountManagementResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_cross_account_management(
        self,
        request: main_models.EnableCrossAccountManagementRequest,
    ) -> main_models.EnableCrossAccountManagementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.enable_cross_account_management_with_options(request, headers, runtime)

    async def enable_cross_account_management_async(
        self,
        request: main_models.EnableCrossAccountManagementRequest,
    ) -> main_models.EnableCrossAccountManagementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.enable_cross_account_management_with_options_async(request, headers, runtime)

    def generate_agent_file_download_link_with_options(
        self,
        file_id: str,
        request: main_models.GenerateAgentFileDownloadLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GenerateAgentFileDownloadLinkResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateAgentFileDownloadLink',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/files/{DaraURL.percent_encode(file_id)}/generate-download-link',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateAgentFileDownloadLinkResponse(),
            self.call_api(params, req, runtime)
        )

    async def generate_agent_file_download_link_with_options_async(
        self,
        file_id: str,
        request: main_models.GenerateAgentFileDownloadLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GenerateAgentFileDownloadLinkResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateAgentFileDownloadLink',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/files/{DaraURL.percent_encode(file_id)}/generate-download-link',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateAgentFileDownloadLinkResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def generate_agent_file_download_link(
        self,
        file_id: str,
        request: main_models.GenerateAgentFileDownloadLinkRequest,
    ) -> main_models.GenerateAgentFileDownloadLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.generate_agent_file_download_link_with_options(file_id, request, headers, runtime)

    async def generate_agent_file_download_link_async(
        self,
        file_id: str,
        request: main_models.GenerateAgentFileDownloadLinkRequest,
    ) -> main_models.GenerateAgentFileDownloadLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.generate_agent_file_download_link_with_options_async(file_id, request, headers, runtime)

    def get_agent_session_with_options(
        self,
        session_id: str,
        request: main_models.GetAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_session_with_options_async(
        self,
        session_id: str,
        request: main_models.GetAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_session(
        self,
        session_id: str,
        request: main_models.GetAgentSessionRequest,
    ) -> main_models.GetAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_agent_session_with_options(session_id, request, headers, runtime)

    async def get_agent_session_async(
        self,
        session_id: str,
        request: main_models.GetAgentSessionRequest,
    ) -> main_models.GetAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_agent_session_with_options_async(session_id, request, headers, runtime)

    def get_bdrc_agent_service_with_options(
        self,
        request: main_models.GetBdrcAgentServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetBdrcAgentServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetBdrcAgentService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/service',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBdrcAgentServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_bdrc_agent_service_with_options_async(
        self,
        request: main_models.GetBdrcAgentServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetBdrcAgentServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetBdrcAgentService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/service',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBdrcAgentServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_bdrc_agent_service(
        self,
        request: main_models.GetBdrcAgentServiceRequest,
    ) -> main_models.GetBdrcAgentServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_bdrc_agent_service_with_options(request, headers, runtime)

    async def get_bdrc_agent_service_async(
        self,
        request: main_models.GetBdrcAgentServiceRequest,
    ) -> main_models.GetBdrcAgentServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_bdrc_agent_service_with_options_async(request, headers, runtime)

    def get_bdrc_service_with_options(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetBdrcServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetBdrcService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/service',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBdrcServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_bdrc_service_with_options_async(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetBdrcServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetBdrcService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/service',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBdrcServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_bdrc_service(self) -> main_models.GetBdrcServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_bdrc_service_with_options(headers, runtime)

    async def get_bdrc_service_async(self) -> main_models.GetBdrcServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_bdrc_service_with_options_async(headers, runtime)

    def get_message_with_options(
        self,
        message_id: str,
        request: main_models.GetMessageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMessageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMessage',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/messages/{DaraURL.percent_encode(message_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMessageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_message_with_options_async(
        self,
        message_id: str,
        request: main_models.GetMessageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMessageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMessage',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/messages/{DaraURL.percent_encode(message_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMessageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_message(
        self,
        message_id: str,
        request: main_models.GetMessageRequest,
    ) -> main_models.GetMessageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_message_with_options(message_id, request, headers, runtime)

    async def get_message_async(
        self,
        message_id: str,
        request: main_models.GetMessageRequest,
    ) -> main_models.GetMessageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_message_with_options_async(message_id, request, headers, runtime)

    def get_protection_policy_with_options(
        self,
        protection_policy_id: str,
        request: main_models.GetProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetProtectionPolicyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProtectionPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_protection_policy_with_options_async(
        self,
        protection_policy_id: str,
        request: main_models.GetProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetProtectionPolicyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProtectionPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_protection_policy(
        self,
        protection_policy_id: str,
        request: main_models.GetProtectionPolicyRequest,
    ) -> main_models.GetProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_protection_policy_with_options(protection_policy_id, request, headers, runtime)

    async def get_protection_policy_async(
        self,
        protection_policy_id: str,
        request: main_models.GetProtectionPolicyRequest,
    ) -> main_models.GetProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_protection_policy_with_options_async(protection_policy_id, request, headers, runtime)

    def get_resource_category_with_options(
        self,
        request: main_models.GetResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/get',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_category_with_options_async(
        self,
        request: main_models.GetResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/get',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_category(
        self,
        request: main_models.GetResourceCategoryRequest,
    ) -> main_models.GetResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_resource_category_with_options(request, headers, runtime)

    async def get_resource_category_async(
        self,
        request: main_models.GetResourceCategoryRequest,
    ) -> main_models.GetResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_resource_category_with_options_async(request, headers, runtime)

    def interrupt_agent_session_with_options(
        self,
        session_id: str,
        request: main_models.InterruptAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.InterruptAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'InterruptAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/interrupt',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.InterruptAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def interrupt_agent_session_with_options_async(
        self,
        session_id: str,
        request: main_models.InterruptAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.InterruptAgentSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'InterruptAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/interrupt',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.InterruptAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def interrupt_agent_session(
        self,
        session_id: str,
        request: main_models.InterruptAgentSessionRequest,
    ) -> main_models.InterruptAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.interrupt_agent_session_with_options(session_id, request, headers, runtime)

    async def interrupt_agent_session_async(
        self,
        session_id: str,
        request: main_models.InterruptAgentSessionRequest,
    ) -> main_models.InterruptAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.interrupt_agent_session_with_options_async(session_id, request, headers, runtime)

    def list_agent_events_with_options(
        self,
        session_id: str,
        request: main_models.ListAgentEventsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentEventsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.order):
            query['Order'] = request.order
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentEvents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/events',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentEventsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_events_with_options_async(
        self,
        session_id: str,
        request: main_models.ListAgentEventsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentEventsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.order):
            query['Order'] = request.order
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentEvents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/events',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentEventsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_events(
        self,
        session_id: str,
        request: main_models.ListAgentEventsRequest,
    ) -> main_models.ListAgentEventsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_agent_events_with_options(session_id, request, headers, runtime)

    async def list_agent_events_async(
        self,
        session_id: str,
        request: main_models.ListAgentEventsRequest,
    ) -> main_models.ListAgentEventsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_agent_events_with_options_async(session_id, request, headers, runtime)

    def list_agent_sessions_with_options(
        self,
        request: main_models.ListAgentSessionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSessionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSessions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentSessionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_sessions_with_options_async(
        self,
        request: main_models.ListAgentSessionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSessionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSessions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentSessionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_sessions(
        self,
        request: main_models.ListAgentSessionsRequest,
    ) -> main_models.ListAgentSessionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_agent_sessions_with_options(request, headers, runtime)

    async def list_agent_sessions_async(
        self,
        request: main_models.ListAgentSessionsRequest,
    ) -> main_models.ListAgentSessionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_agent_sessions_with_options_async(request, headers, runtime)

    def list_agent_skills_with_options(
        self,
        request: main_models.ListAgentSkillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSkills',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/skills',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentSkillsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_skills_with_options_async(
        self,
        request: main_models.ListAgentSkillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSkills',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/skills',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentSkillsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agent_skills(
        self,
        request: main_models.ListAgentSkillsRequest,
    ) -> main_models.ListAgentSkillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_agent_skills_with_options(request, headers, runtime)

    async def list_agent_skills_async(
        self,
        request: main_models.ListAgentSkillsRequest,
    ) -> main_models.ListAgentSkillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_agent_skills_with_options_async(request, headers, runtime)

    def list_cross_accounts_with_options(
        self,
        request: main_models.ListCrossAccountsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCrossAccountsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cross_account_owner_id):
            query['CrossAccountOwnerId'] = request.cross_account_owner_id
        if not DaraCore.is_null(request.management_mode):
            query['ManagementMode'] = request.management_mode
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCrossAccounts',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cross-accounts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCrossAccountsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_cross_accounts_with_options_async(
        self,
        request: main_models.ListCrossAccountsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCrossAccountsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cross_account_owner_id):
            query['CrossAccountOwnerId'] = request.cross_account_owner_id
        if not DaraCore.is_null(request.management_mode):
            query['ManagementMode'] = request.management_mode
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCrossAccounts',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cross-accounts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCrossAccountsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_cross_accounts(
        self,
        request: main_models.ListCrossAccountsRequest,
    ) -> main_models.ListCrossAccountsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_cross_accounts_with_options(request, headers, runtime)

    async def list_cross_accounts_async(
        self,
        request: main_models.ListCrossAccountsRequest,
    ) -> main_models.ListCrossAccountsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_cross_accounts_with_options_async(request, headers, runtime)

    def list_messages_with_options(
        self,
        request: main_models.ListMessagesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.message_level):
            query['MessageLevel'] = request.message_level
        if not DaraCore.is_null(request.message_time_earlier_than):
            query['MessageTimeEarlierThan'] = request.message_time_earlier_than
        if not DaraCore.is_null(request.message_time_later_than):
            query['MessageTimeLaterThan'] = request.message_time_later_than
        if not DaraCore.is_null(request.message_type):
            query['MessageType'] = request.message_type
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMessages',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/messages',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMessagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_messages_with_options_async(
        self,
        request: main_models.ListMessagesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.message_level):
            query['MessageLevel'] = request.message_level
        if not DaraCore.is_null(request.message_time_earlier_than):
            query['MessageTimeEarlierThan'] = request.message_time_earlier_than
        if not DaraCore.is_null(request.message_time_later_than):
            query['MessageTimeLaterThan'] = request.message_time_later_than
        if not DaraCore.is_null(request.message_type):
            query['MessageType'] = request.message_type
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMessages',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/messages',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMessagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_messages(
        self,
        request: main_models.ListMessagesRequest,
    ) -> main_models.ListMessagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_messages_with_options(request, headers, runtime)

    async def list_messages_async(
        self,
        request: main_models.ListMessagesRequest,
    ) -> main_models.ListMessagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_messages_with_options_async(request, headers, runtime)

    def list_protection_policies_with_options(
        self,
        request: main_models.ListProtectionPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProtectionPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.protection_policy_id):
            query['ProtectionPolicyId'] = request.protection_policy_id
        if not DaraCore.is_null(request.protection_policy_region_id):
            query['ProtectionPolicyRegionId'] = request.protection_policy_region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProtectionPolicies',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProtectionPoliciesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_protection_policies_with_options_async(
        self,
        request: main_models.ListProtectionPoliciesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProtectionPoliciesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.protection_policy_id):
            query['ProtectionPolicyId'] = request.protection_policy_id
        if not DaraCore.is_null(request.protection_policy_region_id):
            query['ProtectionPolicyRegionId'] = request.protection_policy_region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProtectionPolicies',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProtectionPoliciesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_protection_policies(
        self,
        request: main_models.ListProtectionPoliciesRequest,
    ) -> main_models.ListProtectionPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_protection_policies_with_options(request, headers, runtime)

    async def list_protection_policies_async(
        self,
        request: main_models.ListProtectionPoliciesRequest,
    ) -> main_models.ListProtectionPoliciesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_protection_policies_with_options_async(request, headers, runtime)

    def list_protection_policy_applications_with_options(
        self,
        protection_policy_id: str,
        request: main_models.ListProtectionPolicyApplicationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProtectionPolicyApplicationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.apply_status):
            query['ApplyStatus'] = request.apply_status
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sub_protection_policy_type):
            query['SubProtectionPolicyType'] = request.sub_protection_policy_type
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProtectionPolicyApplications',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}/list-applications',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProtectionPolicyApplicationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_protection_policy_applications_with_options_async(
        self,
        protection_policy_id: str,
        request: main_models.ListProtectionPolicyApplicationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProtectionPolicyApplicationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.apply_status):
            query['ApplyStatus'] = request.apply_status
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sub_protection_policy_type):
            query['SubProtectionPolicyType'] = request.sub_protection_policy_type
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProtectionPolicyApplications',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}/list-applications',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProtectionPolicyApplicationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_protection_policy_applications(
        self,
        protection_policy_id: str,
        request: main_models.ListProtectionPolicyApplicationsRequest,
    ) -> main_models.ListProtectionPolicyApplicationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_protection_policy_applications_with_options(protection_policy_id, request, headers, runtime)

    async def list_protection_policy_applications_async(
        self,
        protection_policy_id: str,
        request: main_models.ListProtectionPolicyApplicationsRequest,
    ) -> main_models.ListProtectionPolicyApplicationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_protection_policy_applications_with_options_async(protection_policy_id, request, headers, runtime)

    def list_resource_categories_with_options(
        self,
        request: main_models.ListResourceCategoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListResourceCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListResourceCategories',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListResourceCategoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_resource_categories_with_options_async(
        self,
        request: main_models.ListResourceCategoriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListResourceCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_category_id):
            query['ResourceCategoryId'] = request.resource_category_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListResourceCategories',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListResourceCategoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_resource_categories(
        self,
        request: main_models.ListResourceCategoriesRequest,
    ) -> main_models.ListResourceCategoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_resource_categories_with_options(request, headers, runtime)

    async def list_resource_categories_async(
        self,
        request: main_models.ListResourceCategoriesRequest,
    ) -> main_models.ListResourceCategoriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_resource_categories_with_options_async(request, headers, runtime)

    def open_bdrc_agent_service_with_options(
        self,
        request: main_models.OpenBdrcAgentServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenBdrcAgentServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenBdrcAgentService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/service/open',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenBdrcAgentServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_bdrc_agent_service_with_options_async(
        self,
        request: main_models.OpenBdrcAgentServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenBdrcAgentServiceResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenBdrcAgentService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/service/open',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenBdrcAgentServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_bdrc_agent_service(
        self,
        request: main_models.OpenBdrcAgentServiceRequest,
    ) -> main_models.OpenBdrcAgentServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.open_bdrc_agent_service_with_options(request, headers, runtime)

    async def open_bdrc_agent_service_async(
        self,
        request: main_models.OpenBdrcAgentServiceRequest,
    ) -> main_models.OpenBdrcAgentServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.open_bdrc_agent_service_with_options_async(request, headers, runtime)

    def open_bdrc_service_with_options(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenBdrcServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenBdrcService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/service/open',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenBdrcServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_bdrc_service_with_options_async(
        self,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.OpenBdrcServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'OpenBdrcService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/service/open',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenBdrcServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_bdrc_service(self) -> main_models.OpenBdrcServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.open_bdrc_service_with_options(headers, runtime)

    async def open_bdrc_service_async(self) -> main_models.OpenBdrcServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.open_bdrc_service_with_options_async(headers, runtime)

    def precheck_resource_count_with_options(
        self,
        tmp_req: main_models.PrecheckResourceCountRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PrecheckResourceCountResponse:
        tmp_req.validate()
        request = main_models.PrecheckResourceCountShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag_resource_matchers):
            request.tag_resource_matchers_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_resource_matchers, 'TagResourceMatchers', 'json')
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_resource_matchers_shrink):
            body['TagResourceMatchers'] = request.tag_resource_matchers_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PrecheckResourceCount',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/precheck-count',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PrecheckResourceCountResponse(),
            self.call_api(params, req, runtime)
        )

    async def precheck_resource_count_with_options_async(
        self,
        tmp_req: main_models.PrecheckResourceCountRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PrecheckResourceCountResponse:
        tmp_req.validate()
        request = main_models.PrecheckResourceCountShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag_resource_matchers):
            request.tag_resource_matchers_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_resource_matchers, 'TagResourceMatchers', 'json')
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_resource_matchers_shrink):
            body['TagResourceMatchers'] = request.tag_resource_matchers_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PrecheckResourceCount',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/precheck-count',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PrecheckResourceCountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def precheck_resource_count(
        self,
        request: main_models.PrecheckResourceCountRequest,
    ) -> main_models.PrecheckResourceCountResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.precheck_resource_count_with_options(request, headers, runtime)

    async def precheck_resource_count_async(
        self,
        request: main_models.PrecheckResourceCountRequest,
    ) -> main_models.PrecheckResourceCountResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.precheck_resource_count_with_options_async(request, headers, runtime)

    def send_agent_message_with_options(
        self,
        session_id: str,
        request: main_models.SendAgentMessageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SendAgentMessageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.message):
            body['Message'] = request.message
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SendAgentMessage',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/send-message',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendAgentMessageResponse(),
            self.call_api(params, req, runtime)
        )

    async def send_agent_message_with_options_async(
        self,
        session_id: str,
        request: main_models.SendAgentMessageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SendAgentMessageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.message):
            body['Message'] = request.message
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SendAgentMessage',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/send-message',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendAgentMessageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def send_agent_message(
        self,
        session_id: str,
        request: main_models.SendAgentMessageRequest,
    ) -> main_models.SendAgentMessageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.send_agent_message_with_options(session_id, request, headers, runtime)

    async def send_agent_message_async(
        self,
        session_id: str,
        request: main_models.SendAgentMessageRequest,
    ) -> main_models.SendAgentMessageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.send_agent_message_with_options_async(session_id, request, headers, runtime)

    def stream_agent_events_with_sse(
        self,
        session_id: str,
        request: main_models.StreamAgentEventsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> Generator[main_models.StreamAgentEventsResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.last_event_id):
            query['LastEventId'] = request.last_event_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StreamAgentEvents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/events/stream',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi(params, req, runtime)
        for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.StreamAgentEventsResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def stream_agent_events_with_sse_async(
        self,
        session_id: str,
        request: main_models.StreamAgentEventsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.StreamAgentEventsResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.last_event_id):
            query['LastEventId'] = request.last_event_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StreamAgentEvents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/events/stream',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi_async(params, req, runtime)
        async for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.StreamAgentEventsResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def stream_agent_events_with_options(
        self,
        session_id: str,
        request: main_models.StreamAgentEventsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StreamAgentEventsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.last_event_id):
            query['LastEventId'] = request.last_event_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StreamAgentEvents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/events/stream',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StreamAgentEventsResponse(),
            self.call_api(params, req, runtime)
        )

    async def stream_agent_events_with_options_async(
        self,
        session_id: str,
        request: main_models.StreamAgentEventsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StreamAgentEventsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.last_event_id):
            query['LastEventId'] = request.last_event_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StreamAgentEvents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/events/stream',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StreamAgentEventsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stream_agent_events(
        self,
        session_id: str,
        request: main_models.StreamAgentEventsRequest,
    ) -> main_models.StreamAgentEventsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.stream_agent_events_with_options(session_id, request, headers, runtime)

    async def stream_agent_events_async(
        self,
        session_id: str,
        request: main_models.StreamAgentEventsRequest,
    ) -> main_models.StreamAgentEventsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.stream_agent_events_with_options_async(session_id, request, headers, runtime)

    def submit_agent_tool_result_with_options(
        self,
        session_id: str,
        request: main_models.SubmitAgentToolResultRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAgentToolResultResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['Content'] = request.content
        if not DaraCore.is_null(request.custom_tool_use_id):
            body['CustomToolUseId'] = request.custom_tool_use_id
        if not DaraCore.is_null(request.is_error):
            body['IsError'] = request.is_error
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAgentToolResult',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/submit-tool-result',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAgentToolResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_agent_tool_result_with_options_async(
        self,
        session_id: str,
        request: main_models.SubmitAgentToolResultRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAgentToolResultResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['Content'] = request.content
        if not DaraCore.is_null(request.custom_tool_use_id):
            body['CustomToolUseId'] = request.custom_tool_use_id
        if not DaraCore.is_null(request.is_error):
            body['IsError'] = request.is_error
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAgentToolResult',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}/submit-tool-result',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAgentToolResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_agent_tool_result(
        self,
        session_id: str,
        request: main_models.SubmitAgentToolResultRequest,
    ) -> main_models.SubmitAgentToolResultResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.submit_agent_tool_result_with_options(session_id, request, headers, runtime)

    async def submit_agent_tool_result_async(
        self,
        session_id: str,
        request: main_models.SubmitAgentToolResultRequest,
    ) -> main_models.SubmitAgentToolResultResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.submit_agent_tool_result_with_options_async(session_id, request, headers, runtime)

    def update_agent_session_with_options(
        self,
        session_id: str,
        request: main_models.UpdateAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAgentSessionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_agent_session_with_options_async(
        self,
        session_id: str,
        request: main_models.UpdateAgentSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAgentSessionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAgentSession',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/agent/sessions/{DaraURL.percent_encode(session_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_agent_session(
        self,
        session_id: str,
        request: main_models.UpdateAgentSessionRequest,
    ) -> main_models.UpdateAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_agent_session_with_options(session_id, request, headers, runtime)

    async def update_agent_session_async(
        self,
        session_id: str,
        request: main_models.UpdateAgentSessionRequest,
    ) -> main_models.UpdateAgentSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_agent_session_with_options_async(session_id, request, headers, runtime)

    def update_cross_accounts_with_options(
        self,
        tmp_req: main_models.UpdateCrossAccountsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCrossAccountsResponse:
        tmp_req.validate()
        request = main_models.UpdateCrossAccountsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.create_targets):
            request.create_targets_shrink = Utils.array_to_string_with_specified_style(tmp_req.create_targets, 'CreateTargets', 'json')
        if not DaraCore.is_null(tmp_req.delete_targets):
            request.delete_targets_shrink = Utils.array_to_string_with_specified_style(tmp_req.delete_targets, 'DeleteTargets', 'json')
        body = {}
        if not DaraCore.is_null(request.create_targets_shrink):
            body['CreateTargets'] = request.create_targets_shrink
        if not DaraCore.is_null(request.delete_targets_shrink):
            body['DeleteTargets'] = request.delete_targets_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCrossAccounts',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cross-accounts',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCrossAccountsResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_cross_accounts_with_options_async(
        self,
        tmp_req: main_models.UpdateCrossAccountsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCrossAccountsResponse:
        tmp_req.validate()
        request = main_models.UpdateCrossAccountsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.create_targets):
            request.create_targets_shrink = Utils.array_to_string_with_specified_style(tmp_req.create_targets, 'CreateTargets', 'json')
        if not DaraCore.is_null(tmp_req.delete_targets):
            request.delete_targets_shrink = Utils.array_to_string_with_specified_style(tmp_req.delete_targets, 'DeleteTargets', 'json')
        body = {}
        if not DaraCore.is_null(request.create_targets_shrink):
            body['CreateTargets'] = request.create_targets_shrink
        if not DaraCore.is_null(request.delete_targets_shrink):
            body['DeleteTargets'] = request.delete_targets_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCrossAccounts',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cross-accounts',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCrossAccountsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_cross_accounts(
        self,
        request: main_models.UpdateCrossAccountsRequest,
    ) -> main_models.UpdateCrossAccountsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_cross_accounts_with_options(request, headers, runtime)

    async def update_cross_accounts_async(
        self,
        request: main_models.UpdateCrossAccountsRequest,
    ) -> main_models.UpdateCrossAccountsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_cross_accounts_with_options_async(request, headers, runtime)

    def update_protection_policy_with_options(
        self,
        protection_policy_id: str,
        tmp_req: main_models.UpdateProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProtectionPolicyResponse:
        tmp_req.validate()
        request = main_models.UpdateProtectionPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bound_resource_category_ids):
            request.bound_resource_category_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.bound_resource_category_ids, 'BoundResourceCategoryIds', 'json')
        if not DaraCore.is_null(tmp_req.sub_protection_policies):
            request.sub_protection_policies_shrink = Utils.array_to_string_with_specified_style(tmp_req.sub_protection_policies, 'SubProtectionPolicies', 'json')
        body = {}
        if not DaraCore.is_null(request.bound_resource_category_ids_shrink):
            body['BoundResourceCategoryIds'] = request.bound_resource_category_ids_shrink
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.protection_policy_name):
            body['ProtectionPolicyName'] = request.protection_policy_name
        if not DaraCore.is_null(request.sub_protection_policies_shrink):
            body['SubProtectionPolicies'] = request.sub_protection_policies_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProtectionPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_protection_policy_with_options_async(
        self,
        protection_policy_id: str,
        tmp_req: main_models.UpdateProtectionPolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProtectionPolicyResponse:
        tmp_req.validate()
        request = main_models.UpdateProtectionPolicyShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bound_resource_category_ids):
            request.bound_resource_category_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.bound_resource_category_ids, 'BoundResourceCategoryIds', 'json')
        if not DaraCore.is_null(tmp_req.sub_protection_policies):
            request.sub_protection_policies_shrink = Utils.array_to_string_with_specified_style(tmp_req.sub_protection_policies, 'SubProtectionPolicies', 'json')
        body = {}
        if not DaraCore.is_null(request.bound_resource_category_ids_shrink):
            body['BoundResourceCategoryIds'] = request.bound_resource_category_ids_shrink
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.protection_policy_name):
            body['ProtectionPolicyName'] = request.protection_policy_name
        if not DaraCore.is_null(request.sub_protection_policies_shrink):
            body['SubProtectionPolicies'] = request.sub_protection_policies_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProtectionPolicy',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/protection-policies/{DaraURL.percent_encode(protection_policy_id)}',
            method = 'PATCH',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProtectionPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_protection_policy(
        self,
        protection_policy_id: str,
        request: main_models.UpdateProtectionPolicyRequest,
    ) -> main_models.UpdateProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_protection_policy_with_options(protection_policy_id, request, headers, runtime)

    async def update_protection_policy_async(
        self,
        protection_policy_id: str,
        request: main_models.UpdateProtectionPolicyRequest,
    ) -> main_models.UpdateProtectionPolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_protection_policy_with_options_async(protection_policy_id, request, headers, runtime)

    def update_resource_category_with_options(
        self,
        request: main_models.UpdateResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateResourceCategoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_category_id):
            body['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_category_name):
            body['ResourceCategoryName'] = request.resource_category_name
        if not DaraCore.is_null(request.resource_matcher):
            body['ResourceMatcher'] = request.resource_matcher
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/update',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateResourceCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_resource_category_with_options_async(
        self,
        request: main_models.UpdateResourceCategoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateResourceCategoryResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_category_id):
            body['ResourceCategoryId'] = request.resource_category_id
        if not DaraCore.is_null(request.resource_category_name):
            body['ResourceCategoryName'] = request.resource_category_name
        if not DaraCore.is_null(request.resource_matcher):
            body['ResourceMatcher'] = request.resource_matcher
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateResourceCategory',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resource-categories/update',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateResourceCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_resource_category(
        self,
        request: main_models.UpdateResourceCategoryRequest,
    ) -> main_models.UpdateResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_resource_category_with_options(request, headers, runtime)

    async def update_resource_category_async(
        self,
        request: main_models.UpdateResourceCategoryRequest,
    ) -> main_models.UpdateResourceCategoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_resource_category_with_options_async(request, headers, runtime)

    def update_resources_with_options(
        self,
        request: main_models.UpdateResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/update',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_resources_with_options_async(
        self,
        request: main_models.UpdateResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resources/update',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_resources(
        self,
        request: main_models.UpdateResourcesRequest,
    ) -> main_models.UpdateResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_resources_with_options(request, headers, runtime)

    async def update_resources_async(
        self,
        request: main_models.UpdateResourcesRequest,
    ) -> main_models.UpdateResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_resources_with_options_async(request, headers, runtime)
