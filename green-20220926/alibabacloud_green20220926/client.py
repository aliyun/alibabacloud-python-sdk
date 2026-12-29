# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_green20220926 import models as main_models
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
        self._product_id = 'Green'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'ap-northeast-1': 'green.ap-southeast-1.aliyuncs.com',
            'ap-south-1': 'green.ap-southeast-1.aliyuncs.com',
            'ap-southeast-2': 'green.ap-southeast-1.aliyuncs.com',
            'ap-southeast-3': 'green.ap-southeast-1.aliyuncs.com',
            'ap-southeast-5': 'green.ap-southeast-1.aliyuncs.com',
            'cn-chengdu': 'green.aliyuncs.com',
            'cn-hongkong': 'green.aliyuncs.com',
            'cn-huhehaote': 'green.aliyuncs.com',
            'cn-qingdao': 'green.aliyuncs.com',
            'cn-zhangjiakou': 'green.aliyuncs.com',
            'eu-central-1': 'green.ap-southeast-1.aliyuncs.com',
            'eu-west-1': 'green.ap-southeast-1.aliyuncs.com',
            'me-east-1': 'green.ap-southeast-1.aliyuncs.com',
            'us-east-1': 'green.ap-southeast-1.aliyuncs.com',
            'cn-hangzhou-finance': 'green.aliyuncs.com',
            'cn-shenzhen-finance-1': 'green.aliyuncs.com',
            'cn-shanghai-finance-1': 'green.aliyuncs.com',
            'cn-north-2-gov-1': 'green.aliyuncs.com',
            'cn-shenzhen': 'green-cip.cn-shenzhen.aliyuncs.com',
            'cn-beijing': 'green-cip.cn-beijing.aliyuncs.com',
            'cn-shanghai': 'green-cip.cn-shanghai.aliyuncs.com',
            'ap-southeast-1': 'green-cip.ap-southeast-1.aliyuncs.com',
            'cn-hangzhou': 'green-cip.cn-hangzhou.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('green', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_answer_sample_with_options(
        self,
        request: main_models.AddAnswerSampleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddAnswerSampleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sample_object):
            query['SampleObject'] = request.sample_object
        if not DaraCore.is_null(request.samples):
            query['Samples'] = request.samples
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddAnswerSample',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddAnswerSampleResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_answer_sample_with_options_async(
        self,
        request: main_models.AddAnswerSampleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddAnswerSampleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sample_object):
            query['SampleObject'] = request.sample_object
        if not DaraCore.is_null(request.samples):
            query['Samples'] = request.samples
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddAnswerSample',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddAnswerSampleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_answer_sample(
        self,
        request: main_models.AddAnswerSampleRequest,
    ) -> main_models.AddAnswerSampleResponse:
        runtime = RuntimeOptions()
        return self.add_answer_sample_with_options(request, runtime)

    async def add_answer_sample_async(
        self,
        request: main_models.AddAnswerSampleRequest,
    ) -> main_models.AddAnswerSampleResponse:
        runtime = RuntimeOptions()
        return await self.add_answer_sample_with_options_async(request, runtime)

    def add_app_agent_with_options(
        self,
        request: main_models.AddAppAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddAppAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.enable):
            query['Enable'] = request.enable
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddAppAgent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddAppAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_app_agent_with_options_async(
        self,
        request: main_models.AddAppAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddAppAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.enable):
            query['Enable'] = request.enable
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddAppAgent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddAppAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_app_agent(
        self,
        request: main_models.AddAppAgentRequest,
    ) -> main_models.AddAppAgentResponse:
        runtime = RuntimeOptions()
        return self.add_app_agent_with_options(request, runtime)

    async def add_app_agent_async(
        self,
        request: main_models.AddAppAgentRequest,
    ) -> main_models.AddAppAgentResponse:
        runtime = RuntimeOptions()
        return await self.add_app_agent_with_options_async(request, runtime)

    def add_app_config_with_options(
        self,
        request: main_models.AddAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sys_app_id):
            query['SysAppId'] = request.sys_app_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddAppConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_app_config_with_options_async(
        self,
        request: main_models.AddAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sys_app_id):
            query['SysAppId'] = request.sys_app_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddAppConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_app_config(
        self,
        request: main_models.AddAppConfigRequest,
    ) -> main_models.AddAppConfigResponse:
        runtime = RuntimeOptions()
        return self.add_app_config_with_options(request, runtime)

    async def add_app_config_async(
        self,
        request: main_models.AddAppConfigRequest,
    ) -> main_models.AddAppConfigResponse:
        runtime = RuntimeOptions()
        return await self.add_app_config_with_options_async(request, runtime)

    def add_image_lib_with_options(
        self,
        request: main_models.AddImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.comment):
            body['Comment'] = request.comment
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImageLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_image_lib_with_options_async(
        self,
        request: main_models.AddImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.comment):
            body['Comment'] = request.comment
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImageLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_image_lib(
        self,
        request: main_models.AddImageLibRequest,
    ) -> main_models.AddImageLibResponse:
        runtime = RuntimeOptions()
        return self.add_image_lib_with_options(request, runtime)

    async def add_image_lib_async(
        self,
        request: main_models.AddImageLibRequest,
    ) -> main_models.AddImageLibResponse:
        runtime = RuntimeOptions()
        return await self.add_image_lib_with_options_async(request, runtime)

    def add_images_2lib_with_options(
        self,
        request: main_models.AddImages2LibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddImages2LibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.img_url):
            body['ImgUrl'] = request.img_url
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddImages2Lib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImages2LibResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_images_2lib_with_options_async(
        self,
        request: main_models.AddImages2LibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddImages2LibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.img_url):
            body['ImgUrl'] = request.img_url
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddImages2Lib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImages2LibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_images_2lib(
        self,
        request: main_models.AddImages2LibRequest,
    ) -> main_models.AddImages2LibResponse:
        runtime = RuntimeOptions()
        return self.add_images_2lib_with_options(request, runtime)

    async def add_images_2lib_async(
        self,
        request: main_models.AddImages2LibRequest,
    ) -> main_models.AddImages2LibResponse:
        runtime = RuntimeOptions()
        return await self.add_images_2lib_with_options_async(request, runtime)

    def add_keyword_lib_with_options(
        self,
        request: main_models.AddKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.properties):
            query['Properties'] = request.properties
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keywords):
            body['Keywords'] = request.keywords
        if not DaraCore.is_null(request.keywords_object):
            body['KeywordsObject'] = request.keywords_object
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddKeywordLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_keyword_lib_with_options_async(
        self,
        request: main_models.AddKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.properties):
            query['Properties'] = request.properties
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keywords):
            body['Keywords'] = request.keywords
        if not DaraCore.is_null(request.keywords_object):
            body['KeywordsObject'] = request.keywords_object
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddKeywordLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_keyword_lib(
        self,
        request: main_models.AddKeywordLibRequest,
    ) -> main_models.AddKeywordLibResponse:
        runtime = RuntimeOptions()
        return self.add_keyword_lib_with_options(request, runtime)

    async def add_keyword_lib_async(
        self,
        request: main_models.AddKeywordLibRequest,
    ) -> main_models.AddKeywordLibResponse:
        runtime = RuntimeOptions()
        return await self.add_keyword_lib_with_options_async(request, runtime)

    def add_keywords_with_options(
        self,
        request: main_models.AddKeywordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddKeywordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keywords):
            body['Keywords'] = request.keywords
        if not DaraCore.is_null(request.keywords_object):
            body['KeywordsObject'] = request.keywords_object
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddKeywords',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddKeywordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_keywords_with_options_async(
        self,
        request: main_models.AddKeywordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddKeywordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keywords):
            body['Keywords'] = request.keywords
        if not DaraCore.is_null(request.keywords_object):
            body['KeywordsObject'] = request.keywords_object
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddKeywords',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddKeywordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_keywords(
        self,
        request: main_models.AddKeywordsRequest,
    ) -> main_models.AddKeywordsResponse:
        runtime = RuntimeOptions()
        return self.add_keywords_with_options(request, runtime)

    async def add_keywords_async(
        self,
        request: main_models.AddKeywordsRequest,
    ) -> main_models.AddKeywordsResponse:
        runtime = RuntimeOptions()
        return await self.add_keywords_with_options_async(request, runtime)

    def add_keywords_to_lib_with_options(
        self,
        request: main_models.AddKeywordsToLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddKeywordsToLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.properties):
            query['Properties'] = request.properties
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keywords):
            body['Keywords'] = request.keywords
        if not DaraCore.is_null(request.keywords_object):
            body['KeywordsObject'] = request.keywords_object
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddKeywordsToLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddKeywordsToLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_keywords_to_lib_with_options_async(
        self,
        request: main_models.AddKeywordsToLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddKeywordsToLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.properties):
            query['Properties'] = request.properties
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keywords):
            body['Keywords'] = request.keywords
        if not DaraCore.is_null(request.keywords_object):
            body['KeywordsObject'] = request.keywords_object
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddKeywordsToLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddKeywordsToLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_keywords_to_lib(
        self,
        request: main_models.AddKeywordsToLibRequest,
    ) -> main_models.AddKeywordsToLibResponse:
        runtime = RuntimeOptions()
        return self.add_keywords_to_lib_with_options(request, runtime)

    async def add_keywords_to_lib_async(
        self,
        request: main_models.AddKeywordsToLibRequest,
    ) -> main_models.AddKeywordsToLibResponse:
        runtime = RuntimeOptions()
        return await self.add_keywords_to_lib_with_options_async(request, runtime)

    def cancel_stock_oss_check_task_with_options(
        self,
        request: main_models.CancelStockOssCheckTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelStockOssCheckTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelStockOssCheckTask',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelStockOssCheckTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_stock_oss_check_task_with_options_async(
        self,
        request: main_models.CancelStockOssCheckTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelStockOssCheckTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelStockOssCheckTask',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelStockOssCheckTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_stock_oss_check_task(
        self,
        request: main_models.CancelStockOssCheckTaskRequest,
    ) -> main_models.CancelStockOssCheckTaskResponse:
        runtime = RuntimeOptions()
        return self.cancel_stock_oss_check_task_with_options(request, runtime)

    async def cancel_stock_oss_check_task_async(
        self,
        request: main_models.CancelStockOssCheckTaskRequest,
    ) -> main_models.CancelStockOssCheckTaskResponse:
        runtime = RuntimeOptions()
        return await self.cancel_stock_oss_check_task_with_options_async(request, runtime)

    def confirm_ai_app_scan_with_options(
        self,
        request: main_models.ConfirmAiAppScanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfirmAiAppScanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ConfirmAiAppScan',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfirmAiAppScanResponse(),
            self.call_api(params, req, runtime)
        )

    async def confirm_ai_app_scan_with_options_async(
        self,
        request: main_models.ConfirmAiAppScanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfirmAiAppScanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ConfirmAiAppScan',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfirmAiAppScanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def confirm_ai_app_scan(
        self,
        request: main_models.ConfirmAiAppScanRequest,
    ) -> main_models.ConfirmAiAppScanResponse:
        runtime = RuntimeOptions()
        return self.confirm_ai_app_scan_with_options(request, runtime)

    async def confirm_ai_app_scan_async(
        self,
        request: main_models.ConfirmAiAppScanRequest,
    ) -> main_models.ConfirmAiAppScanResponse:
        runtime = RuntimeOptions()
        return await self.confirm_ai_app_scan_with_options_async(request, runtime)

    def copy_app_config_with_options(
        self,
        request: main_models.CopyAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CopyAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CopyAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CopyAppConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def copy_app_config_with_options_async(
        self,
        request: main_models.CopyAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CopyAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CopyAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CopyAppConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def copy_app_config(
        self,
        request: main_models.CopyAppConfigRequest,
    ) -> main_models.CopyAppConfigResponse:
        runtime = RuntimeOptions()
        return self.copy_app_config_with_options(request, runtime)

    async def copy_app_config_async(
        self,
        request: main_models.CopyAppConfigRequest,
    ) -> main_models.CopyAppConfigResponse:
        runtime = RuntimeOptions()
        return await self.copy_app_config_with_options_async(request, runtime)

    def copy_service_config_with_options(
        self,
        request: main_models.CopyServiceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CopyServiceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.service_desc):
            body['ServiceDesc'] = request.service_desc
        if not DaraCore.is_null(request.service_name):
            body['ServiceName'] = request.service_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CopyServiceConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CopyServiceConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def copy_service_config_with_options_async(
        self,
        request: main_models.CopyServiceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CopyServiceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.service_desc):
            body['ServiceDesc'] = request.service_desc
        if not DaraCore.is_null(request.service_name):
            body['ServiceName'] = request.service_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CopyServiceConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CopyServiceConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def copy_service_config(
        self,
        request: main_models.CopyServiceConfigRequest,
    ) -> main_models.CopyServiceConfigResponse:
        runtime = RuntimeOptions()
        return self.copy_service_config_with_options(request, runtime)

    async def copy_service_config_async(
        self,
        request: main_models.CopyServiceConfigRequest,
    ) -> main_models.CopyServiceConfigResponse:
        runtime = RuntimeOptions()
        return await self.copy_service_config_with_options_async(request, runtime)

    def creat_stock_oss_check_task_with_options(
        self,
        request: main_models.CreatStockOssCheckTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreatStockOssCheckTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_prefix_filter_config):
            query['BucketPrefixFilterConfig'] = request.bucket_prefix_filter_config
        if not DaraCore.is_null(request.buckets):
            query['Buckets'] = request.buckets
        if not DaraCore.is_null(request.callback_id):
            query['CallbackId'] = request.callback_id
        if not DaraCore.is_null(request.distinct_history_tasks):
            query['DistinctHistoryTasks'] = request.distinct_history_tasks
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.execute_date):
            query['ExecuteDate'] = request.execute_date
        if not DaraCore.is_null(request.execute_time):
            query['ExecuteTime'] = request.execute_time
        if not DaraCore.is_null(request.freeze):
            query['Freeze'] = request.freeze
        if not DaraCore.is_null(request.freeze_high_risk_1):
            query['FreezeHighRisk1'] = request.freeze_high_risk_1
        if not DaraCore.is_null(request.freeze_high_risk_2):
            query['FreezeHighRisk2'] = request.freeze_high_risk_2
        if not DaraCore.is_null(request.freeze_medium_risk_1):
            query['FreezeMediumRisk1'] = request.freeze_medium_risk_1
        if not DaraCore.is_null(request.freeze_medium_risk_2):
            query['FreezeMediumRisk2'] = request.freeze_medium_risk_2
        if not DaraCore.is_null(request.freeze_restore_path):
            query['FreezeRestorePath'] = request.freeze_restore_path
        if not DaraCore.is_null(request.freeze_type):
            query['FreezeType'] = request.freeze_type
        if not DaraCore.is_null(request.is_inc):
            query['IsInc'] = request.is_inc
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.prefix_filter_type):
            query['PrefixFilterType'] = request.prefix_filter_type
        if not DaraCore.is_null(request.prefix_filters):
            query['PrefixFilters'] = request.prefix_filters
        if not DaraCore.is_null(request.priority):
            query['Priority'] = request.priority
        if not DaraCore.is_null(request.referer):
            query['Referer'] = request.referer
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.scan_limit):
            query['ScanLimit'] = request.scan_limit
        if not DaraCore.is_null(request.scan_no_file_type):
            query['ScanNoFileType'] = request.scan_no_file_type
        if not DaraCore.is_null(request.scan_resource_type):
            query['ScanResourceType'] = request.scan_resource_type
        if not DaraCore.is_null(request.scan_service):
            query['ScanService'] = request.scan_service
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_cycle):
            query['TaskCycle'] = request.task_cycle
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreatStockOssCheckTask',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatStockOssCheckTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def creat_stock_oss_check_task_with_options_async(
        self,
        request: main_models.CreatStockOssCheckTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreatStockOssCheckTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_prefix_filter_config):
            query['BucketPrefixFilterConfig'] = request.bucket_prefix_filter_config
        if not DaraCore.is_null(request.buckets):
            query['Buckets'] = request.buckets
        if not DaraCore.is_null(request.callback_id):
            query['CallbackId'] = request.callback_id
        if not DaraCore.is_null(request.distinct_history_tasks):
            query['DistinctHistoryTasks'] = request.distinct_history_tasks
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.execute_date):
            query['ExecuteDate'] = request.execute_date
        if not DaraCore.is_null(request.execute_time):
            query['ExecuteTime'] = request.execute_time
        if not DaraCore.is_null(request.freeze):
            query['Freeze'] = request.freeze
        if not DaraCore.is_null(request.freeze_high_risk_1):
            query['FreezeHighRisk1'] = request.freeze_high_risk_1
        if not DaraCore.is_null(request.freeze_high_risk_2):
            query['FreezeHighRisk2'] = request.freeze_high_risk_2
        if not DaraCore.is_null(request.freeze_medium_risk_1):
            query['FreezeMediumRisk1'] = request.freeze_medium_risk_1
        if not DaraCore.is_null(request.freeze_medium_risk_2):
            query['FreezeMediumRisk2'] = request.freeze_medium_risk_2
        if not DaraCore.is_null(request.freeze_restore_path):
            query['FreezeRestorePath'] = request.freeze_restore_path
        if not DaraCore.is_null(request.freeze_type):
            query['FreezeType'] = request.freeze_type
        if not DaraCore.is_null(request.is_inc):
            query['IsInc'] = request.is_inc
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.prefix_filter_type):
            query['PrefixFilterType'] = request.prefix_filter_type
        if not DaraCore.is_null(request.prefix_filters):
            query['PrefixFilters'] = request.prefix_filters
        if not DaraCore.is_null(request.priority):
            query['Priority'] = request.priority
        if not DaraCore.is_null(request.referer):
            query['Referer'] = request.referer
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.scan_limit):
            query['ScanLimit'] = request.scan_limit
        if not DaraCore.is_null(request.scan_no_file_type):
            query['ScanNoFileType'] = request.scan_no_file_type
        if not DaraCore.is_null(request.scan_resource_type):
            query['ScanResourceType'] = request.scan_resource_type
        if not DaraCore.is_null(request.scan_service):
            query['ScanService'] = request.scan_service
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_cycle):
            query['TaskCycle'] = request.task_cycle
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreatStockOssCheckTask',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatStockOssCheckTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def creat_stock_oss_check_task(
        self,
        request: main_models.CreatStockOssCheckTaskRequest,
    ) -> main_models.CreatStockOssCheckTaskResponse:
        runtime = RuntimeOptions()
        return self.creat_stock_oss_check_task_with_options(request, runtime)

    async def creat_stock_oss_check_task_async(
        self,
        request: main_models.CreatStockOssCheckTaskRequest,
    ) -> main_models.CreatStockOssCheckTaskResponse:
        runtime = RuntimeOptions()
        return await self.creat_stock_oss_check_task_with_options_async(request, runtime)

    def create_answer_lib_with_options(
        self,
        request: main_models.CreateAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        if not DaraCore.is_null(request.sample_bucket):
            body['SampleBucket'] = request.sample_bucket
        if not DaraCore.is_null(request.sample_object):
            body['SampleObject'] = request.sample_object
        if not DaraCore.is_null(request.samples):
            body['Samples'] = request.samples
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAnswerLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_answer_lib_with_options_async(
        self,
        request: main_models.CreateAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        if not DaraCore.is_null(request.sample_bucket):
            body['SampleBucket'] = request.sample_bucket
        if not DaraCore.is_null(request.sample_object):
            body['SampleObject'] = request.sample_object
        if not DaraCore.is_null(request.samples):
            body['Samples'] = request.samples
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAnswerLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_answer_lib(
        self,
        request: main_models.CreateAnswerLibRequest,
    ) -> main_models.CreateAnswerLibResponse:
        runtime = RuntimeOptions()
        return self.create_answer_lib_with_options(request, runtime)

    async def create_answer_lib_async(
        self,
        request: main_models.CreateAnswerLibRequest,
    ) -> main_models.CreateAnswerLibResponse:
        runtime = RuntimeOptions()
        return await self.create_answer_lib_with_options_async(request, runtime)

    def create_app_config_with_options(
        self,
        request: main_models.CreateAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sys_app_id):
            query['SysAppId'] = request.sys_app_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_app_config_with_options_async(
        self,
        request: main_models.CreateAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sys_app_id):
            query['SysAppId'] = request.sys_app_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAppConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_app_config(
        self,
        request: main_models.CreateAppConfigRequest,
    ) -> main_models.CreateAppConfigResponse:
        runtime = RuntimeOptions()
        return self.create_app_config_with_options(request, runtime)

    async def create_app_config_async(
        self,
        request: main_models.CreateAppConfigRequest,
    ) -> main_models.CreateAppConfigResponse:
        runtime = RuntimeOptions()
        return await self.create_app_config_with_options_async(request, runtime)

    def create_callback_with_options(
        self,
        request: main_models.CreateCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.crypt_type):
            body['CryptType'] = request.crypt_type
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        if not DaraCore.is_null(request.url):
            body['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCallbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_callback_with_options_async(
        self,
        request: main_models.CreateCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.crypt_type):
            body['CryptType'] = request.crypt_type
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        if not DaraCore.is_null(request.url):
            body['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCallbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_callback(
        self,
        request: main_models.CreateCallbackRequest,
    ) -> main_models.CreateCallbackResponse:
        runtime = RuntimeOptions()
        return self.create_callback_with_options(request, runtime)

    async def create_callback_async(
        self,
        request: main_models.CreateCallbackRequest,
    ) -> main_models.CreateCallbackResponse:
        runtime = RuntimeOptions()
        return await self.create_callback_with_options_async(request, runtime)

    def create_image_lib_with_options(
        self,
        request: main_models.CreateImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.comment):
            body['Comment'] = request.comment
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateImageLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_image_lib_with_options_async(
        self,
        request: main_models.CreateImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.comment):
            body['Comment'] = request.comment
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateImageLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_image_lib(
        self,
        request: main_models.CreateImageLibRequest,
    ) -> main_models.CreateImageLibResponse:
        runtime = RuntimeOptions()
        return self.create_image_lib_with_options(request, runtime)

    async def create_image_lib_async(
        self,
        request: main_models.CreateImageLibRequest,
    ) -> main_models.CreateImageLibResponse:
        runtime = RuntimeOptions()
        return await self.create_image_lib_with_options_async(request, runtime)

    def create_online_test_with_options(
        self,
        request: main_models.CreateOnlineTestRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateOnlineTestResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.data_id):
            query['DataId'] = request.data_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateOnlineTest',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOnlineTestResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_online_test_with_options_async(
        self,
        request: main_models.CreateOnlineTestRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateOnlineTestResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.data_id):
            query['DataId'] = request.data_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateOnlineTest',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOnlineTestResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_online_test(
        self,
        request: main_models.CreateOnlineTestRequest,
    ) -> main_models.CreateOnlineTestResponse:
        runtime = RuntimeOptions()
        return self.create_online_test_with_options(request, runtime)

    async def create_online_test_async(
        self,
        request: main_models.CreateOnlineTestRequest,
    ) -> main_models.CreateOnlineTestResponse:
        runtime = RuntimeOptions()
        return await self.create_online_test_with_options_async(request, runtime)

    def create_pre_check_with_options(
        self,
        request: main_models.CreatePreCheckRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreatePreCheckResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.bucket_prefix_filter_config):
            body['BucketPrefixFilterConfig'] = request.bucket_prefix_filter_config
        if not DaraCore.is_null(request.buckets):
            body['Buckets'] = request.buckets
        if not DaraCore.is_null(request.distinct_history_tasks):
            body['DistinctHistoryTasks'] = request.distinct_history_tasks
        if not DaraCore.is_null(request.end_time):
            body['EndTime'] = request.end_time
        if not DaraCore.is_null(request.is_inc):
            body['IsInc'] = request.is_inc
        if not DaraCore.is_null(request.media_type):
            body['MediaType'] = request.media_type
        if not DaraCore.is_null(request.prefix_filter_type):
            body['PrefixFilterType'] = request.prefix_filter_type
        if not DaraCore.is_null(request.prefix_filters):
            body['PrefixFilters'] = request.prefix_filters
        if not DaraCore.is_null(request.priority):
            body['Priority'] = request.priority
        if not DaraCore.is_null(request.scan_limit):
            body['ScanLimit'] = request.scan_limit
        if not DaraCore.is_null(request.scan_no_file_type):
            body['ScanNoFileType'] = request.scan_no_file_type
        if not DaraCore.is_null(request.scan_service):
            body['ScanService'] = request.scan_service
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_name):
            body['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePreCheck',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePreCheckResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_pre_check_with_options_async(
        self,
        request: main_models.CreatePreCheckRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreatePreCheckResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.bucket_prefix_filter_config):
            body['BucketPrefixFilterConfig'] = request.bucket_prefix_filter_config
        if not DaraCore.is_null(request.buckets):
            body['Buckets'] = request.buckets
        if not DaraCore.is_null(request.distinct_history_tasks):
            body['DistinctHistoryTasks'] = request.distinct_history_tasks
        if not DaraCore.is_null(request.end_time):
            body['EndTime'] = request.end_time
        if not DaraCore.is_null(request.is_inc):
            body['IsInc'] = request.is_inc
        if not DaraCore.is_null(request.media_type):
            body['MediaType'] = request.media_type
        if not DaraCore.is_null(request.prefix_filter_type):
            body['PrefixFilterType'] = request.prefix_filter_type
        if not DaraCore.is_null(request.prefix_filters):
            body['PrefixFilters'] = request.prefix_filters
        if not DaraCore.is_null(request.priority):
            body['Priority'] = request.priority
        if not DaraCore.is_null(request.scan_limit):
            body['ScanLimit'] = request.scan_limit
        if not DaraCore.is_null(request.scan_no_file_type):
            body['ScanNoFileType'] = request.scan_no_file_type
        if not DaraCore.is_null(request.scan_service):
            body['ScanService'] = request.scan_service
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_name):
            body['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePreCheck',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePreCheckResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_pre_check(
        self,
        request: main_models.CreatePreCheckRequest,
    ) -> main_models.CreatePreCheckResponse:
        runtime = RuntimeOptions()
        return self.create_pre_check_with_options(request, runtime)

    async def create_pre_check_async(
        self,
        request: main_models.CreatePreCheckRequest,
    ) -> main_models.CreatePreCheckResponse:
        runtime = RuntimeOptions()
        return await self.create_pre_check_with_options_async(request, runtime)

    def delete_answer_lib_with_options(
        self,
        request: main_models.DeleteAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAnswerLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_answer_lib_with_options_async(
        self,
        request: main_models.DeleteAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAnswerLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_answer_lib(
        self,
        request: main_models.DeleteAnswerLibRequest,
    ) -> main_models.DeleteAnswerLibResponse:
        runtime = RuntimeOptions()
        return self.delete_answer_lib_with_options(request, runtime)

    async def delete_answer_lib_async(
        self,
        request: main_models.DeleteAnswerLibRequest,
    ) -> main_models.DeleteAnswerLibResponse:
        runtime = RuntimeOptions()
        return await self.delete_answer_lib_with_options_async(request, runtime)

    def delete_answer_sample_with_options(
        self,
        request: main_models.DeleteAnswerSampleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAnswerSampleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.ids):
            body['Ids'] = request.ids
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAnswerSample',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAnswerSampleResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_answer_sample_with_options_async(
        self,
        request: main_models.DeleteAnswerSampleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAnswerSampleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.ids):
            body['Ids'] = request.ids
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAnswerSample',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAnswerSampleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_answer_sample(
        self,
        request: main_models.DeleteAnswerSampleRequest,
    ) -> main_models.DeleteAnswerSampleResponse:
        runtime = RuntimeOptions()
        return self.delete_answer_sample_with_options(request, runtime)

    async def delete_answer_sample_async(
        self,
        request: main_models.DeleteAnswerSampleRequest,
    ) -> main_models.DeleteAnswerSampleResponse:
        runtime = RuntimeOptions()
        return await self.delete_answer_sample_with_options_async(request, runtime)

    def delete_app_agent_with_options(
        self,
        request: main_models.DeleteAppAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppAgent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_app_agent_with_options_async(
        self,
        request: main_models.DeleteAppAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAppAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAppAgent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAppAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_app_agent(
        self,
        request: main_models.DeleteAppAgentRequest,
    ) -> main_models.DeleteAppAgentResponse:
        runtime = RuntimeOptions()
        return self.delete_app_agent_with_options(request, runtime)

    async def delete_app_agent_async(
        self,
        request: main_models.DeleteAppAgentRequest,
    ) -> main_models.DeleteAppAgentResponse:
        runtime = RuntimeOptions()
        return await self.delete_app_agent_with_options_async(request, runtime)

    def delete_callback_with_options(
        self,
        request: main_models.DeleteCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCallbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_callback_with_options_async(
        self,
        request: main_models.DeleteCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCallbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_callback(
        self,
        request: main_models.DeleteCallbackRequest,
    ) -> main_models.DeleteCallbackResponse:
        runtime = RuntimeOptions()
        return self.delete_callback_with_options(request, runtime)

    async def delete_callback_async(
        self,
        request: main_models.DeleteCallbackRequest,
    ) -> main_models.DeleteCallbackResponse:
        runtime = RuntimeOptions()
        return await self.delete_callback_with_options_async(request, runtime)

    def delete_feature_config_with_options(
        self,
        request: main_models.DeleteFeatureConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteFeatureConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.field):
            body['Field'] = request.field
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteFeatureConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteFeatureConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_feature_config_with_options_async(
        self,
        request: main_models.DeleteFeatureConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteFeatureConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.field):
            body['Field'] = request.field
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteFeatureConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteFeatureConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_feature_config(
        self,
        request: main_models.DeleteFeatureConfigRequest,
    ) -> main_models.DeleteFeatureConfigResponse:
        runtime = RuntimeOptions()
        return self.delete_feature_config_with_options(request, runtime)

    async def delete_feature_config_async(
        self,
        request: main_models.DeleteFeatureConfigRequest,
    ) -> main_models.DeleteFeatureConfigResponse:
        runtime = RuntimeOptions()
        return await self.delete_feature_config_with_options_async(request, runtime)

    def delete_images_from_lib_with_options(
        self,
        request: main_models.DeleteImagesFromLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteImagesFromLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.image_ids):
            body['ImageIds'] = request.image_ids
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteImagesFromLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteImagesFromLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_images_from_lib_with_options_async(
        self,
        request: main_models.DeleteImagesFromLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteImagesFromLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.image_ids):
            body['ImageIds'] = request.image_ids
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteImagesFromLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteImagesFromLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_images_from_lib(
        self,
        request: main_models.DeleteImagesFromLibRequest,
    ) -> main_models.DeleteImagesFromLibResponse:
        runtime = RuntimeOptions()
        return self.delete_images_from_lib_with_options(request, runtime)

    async def delete_images_from_lib_async(
        self,
        request: main_models.DeleteImagesFromLibRequest,
    ) -> main_models.DeleteImagesFromLibResponse:
        runtime = RuntimeOptions()
        return await self.delete_images_from_lib_with_options_async(request, runtime)

    def delete_keyword_with_options(
        self,
        request: main_models.DeleteKeywordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKeywordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keyword_id_list):
            body['KeywordIdList'] = request.keyword_id_list
        if not DaraCore.is_null(request.keyword_ids):
            body['KeywordIds'] = request.keyword_ids
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteKeyword',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKeywordResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_keyword_with_options_async(
        self,
        request: main_models.DeleteKeywordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKeywordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.keyword_id_list):
            body['KeywordIdList'] = request.keyword_id_list
        if not DaraCore.is_null(request.keyword_ids):
            body['KeywordIds'] = request.keyword_ids
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteKeyword',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKeywordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_keyword(
        self,
        request: main_models.DeleteKeywordRequest,
    ) -> main_models.DeleteKeywordResponse:
        runtime = RuntimeOptions()
        return self.delete_keyword_with_options(request, runtime)

    async def delete_keyword_async(
        self,
        request: main_models.DeleteKeywordRequest,
    ) -> main_models.DeleteKeywordResponse:
        runtime = RuntimeOptions()
        return await self.delete_keyword_with_options_async(request, runtime)

    def delete_keyword_lib_with_options(
        self,
        request: main_models.DeleteKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKeywordLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_keyword_lib_with_options_async(
        self,
        request: main_models.DeleteKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKeywordLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_keyword_lib(
        self,
        request: main_models.DeleteKeywordLibRequest,
    ) -> main_models.DeleteKeywordLibResponse:
        runtime = RuntimeOptions()
        return self.delete_keyword_lib_with_options(request, runtime)

    async def delete_keyword_lib_async(
        self,
        request: main_models.DeleteKeywordLibRequest,
    ) -> main_models.DeleteKeywordLibResponse:
        runtime = RuntimeOptions()
        return await self.delete_keyword_lib_with_options_async(request, runtime)

    def delete_online_test_with_options(
        self,
        request: main_models.DeleteOnlineTestRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOnlineTestResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOnlineTest',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOnlineTestResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_online_test_with_options_async(
        self,
        request: main_models.DeleteOnlineTestRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOnlineTestResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOnlineTest',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOnlineTestResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_online_test(
        self,
        request: main_models.DeleteOnlineTestRequest,
    ) -> main_models.DeleteOnlineTestResponse:
        runtime = RuntimeOptions()
        return self.delete_online_test_with_options(request, runtime)

    async def delete_online_test_async(
        self,
        request: main_models.DeleteOnlineTestRequest,
    ) -> main_models.DeleteOnlineTestResponse:
        runtime = RuntimeOptions()
        return await self.delete_online_test_with_options_async(request, runtime)

    def describe_online_test_result_with_options(
        self,
        request: main_models.DescribeOnlineTestResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeOnlineTestResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeOnlineTestResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeOnlineTestResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_online_test_result_with_options_async(
        self,
        request: main_models.DescribeOnlineTestResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeOnlineTestResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeOnlineTestResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeOnlineTestResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_online_test_result(
        self,
        request: main_models.DescribeOnlineTestResultRequest,
    ) -> main_models.DescribeOnlineTestResultResponse:
        runtime = RuntimeOptions()
        return self.describe_online_test_result_with_options(request, runtime)

    async def describe_online_test_result_async(
        self,
        request: main_models.DescribeOnlineTestResultRequest,
    ) -> main_models.DescribeOnlineTestResultResponse:
        runtime = RuntimeOptions()
        return await self.describe_online_test_result_with_options_async(request, runtime)

    def describe_oss_v2result_with_options(
        self,
        request: main_models.DescribeOssV2ResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeOssV2ResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket):
            query['Bucket'] = request.bucket
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeOssV2Result',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeOssV2ResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_oss_v2result_with_options_async(
        self,
        request: main_models.DescribeOssV2ResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeOssV2ResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket):
            query['Bucket'] = request.bucket
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeOssV2Result',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeOssV2ResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_oss_v2result(
        self,
        request: main_models.DescribeOssV2ResultRequest,
    ) -> main_models.DescribeOssV2ResultResponse:
        runtime = RuntimeOptions()
        return self.describe_oss_v2result_with_options(request, runtime)

    async def describe_oss_v2result_async(
        self,
        request: main_models.DescribeOssV2ResultRequest,
    ) -> main_models.DescribeOssV2ResultResponse:
        runtime = RuntimeOptions()
        return await self.describe_oss_v2result_with_options_async(request, runtime)

    def export_answer_sample_with_options(
        self,
        request: main_models.ExportAnswerSampleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportAnswerSampleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportAnswerSample',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportAnswerSampleResponse(),
            self.call_api(params, req, runtime)
        )

    async def export_answer_sample_with_options_async(
        self,
        request: main_models.ExportAnswerSampleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportAnswerSampleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportAnswerSample',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportAnswerSampleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def export_answer_sample(
        self,
        request: main_models.ExportAnswerSampleRequest,
    ) -> main_models.ExportAnswerSampleResponse:
        runtime = RuntimeOptions()
        return self.export_answer_sample_with_options(request, runtime)

    async def export_answer_sample_async(
        self,
        request: main_models.ExportAnswerSampleRequest,
    ) -> main_models.ExportAnswerSampleResponse:
        runtime = RuntimeOptions()
        return await self.export_answer_sample_with_options_async(request, runtime)

    def export_cip_stats_with_options(
        self,
        request: main_models.ExportCipStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportCipStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.export_type):
            body['ExportType'] = request.export_type
        if not DaraCore.is_null(request.label):
            body['Label'] = request.label
        if not DaraCore.is_null(request.query):
            body['Query'] = request.query
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.sub_uid):
            body['SubUid'] = request.sub_uid
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportCipStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportCipStatsResponse(),
            self.call_api(params, req, runtime)
        )

    async def export_cip_stats_with_options_async(
        self,
        request: main_models.ExportCipStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportCipStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.export_type):
            body['ExportType'] = request.export_type
        if not DaraCore.is_null(request.label):
            body['Label'] = request.label
        if not DaraCore.is_null(request.query):
            body['Query'] = request.query
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.sub_uid):
            body['SubUid'] = request.sub_uid
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportCipStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportCipStatsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def export_cip_stats(
        self,
        request: main_models.ExportCipStatsRequest,
    ) -> main_models.ExportCipStatsResponse:
        runtime = RuntimeOptions()
        return self.export_cip_stats_with_options(request, runtime)

    async def export_cip_stats_async(
        self,
        request: main_models.ExportCipStatsRequest,
    ) -> main_models.ExportCipStatsResponse:
        runtime = RuntimeOptions()
        return await self.export_cip_stats_with_options_async(request, runtime)

    def export_keyword_with_options(
        self,
        request: main_models.ExportKeywordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportKeywordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportKeyword',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportKeywordResponse(),
            self.call_api(params, req, runtime)
        )

    async def export_keyword_with_options_async(
        self,
        request: main_models.ExportKeywordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportKeywordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportKeyword',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportKeywordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def export_keyword(
        self,
        request: main_models.ExportKeywordRequest,
    ) -> main_models.ExportKeywordResponse:
        runtime = RuntimeOptions()
        return self.export_keyword_with_options(request, runtime)

    async def export_keyword_async(
        self,
        request: main_models.ExportKeywordRequest,
    ) -> main_models.ExportKeywordResponse:
        runtime = RuntimeOptions()
        return await self.export_keyword_with_options_async(request, runtime)

    def export_oss_check_stat_with_options(
        self,
        request: main_models.ExportOssCheckStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportOssCheckStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.parent_task_id):
            body['ParentTaskId'] = request.parent_task_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportOssCheckStat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportOssCheckStatResponse(),
            self.call_api(params, req, runtime)
        )

    async def export_oss_check_stat_with_options_async(
        self,
        request: main_models.ExportOssCheckStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportOssCheckStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.parent_task_id):
            body['ParentTaskId'] = request.parent_task_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportOssCheckStat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportOssCheckStatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def export_oss_check_stat(
        self,
        request: main_models.ExportOssCheckStatRequest,
    ) -> main_models.ExportOssCheckStatResponse:
        runtime = RuntimeOptions()
        return self.export_oss_check_stat_with_options(request, runtime)

    async def export_oss_check_stat_async(
        self,
        request: main_models.ExportOssCheckStatRequest,
    ) -> main_models.ExportOssCheckStatResponse:
        runtime = RuntimeOptions()
        return await self.export_oss_check_stat_with_options_async(request, runtime)

    def export_result_with_options(
        self,
        tmp_req: main_models.ExportResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportResultResponse:
        tmp_req.validate()
        request = main_models.ExportResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            body['Query'] = request.query
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.source):
            body['Source'] = request.source
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def export_result_with_options_async(
        self,
        tmp_req: main_models.ExportResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportResultResponse:
        tmp_req.validate()
        request = main_models.ExportResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            body['Query'] = request.query
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.source):
            body['Source'] = request.source
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def export_result(
        self,
        request: main_models.ExportResultRequest,
    ) -> main_models.ExportResultResponse:
        runtime = RuntimeOptions()
        return self.export_result_with_options(request, runtime)

    async def export_result_async(
        self,
        request: main_models.ExportResultRequest,
    ) -> main_models.ExportResultResponse:
        runtime = RuntimeOptions()
        return await self.export_result_with_options_async(request, runtime)

    def export_scan_result_with_options(
        self,
        tmp_req: main_models.ExportScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportScanResultResponse:
        tmp_req.validate()
        request = main_models.ExportScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.export_mode):
            body['ExportMode'] = request.export_mode
        if not DaraCore.is_null(request.export_name):
            body['ExportName'] = request.export_name
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scene):
            body['Scene'] = request.scene
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportScanResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def export_scan_result_with_options_async(
        self,
        tmp_req: main_models.ExportScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportScanResultResponse:
        tmp_req.validate()
        request = main_models.ExportScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.export_mode):
            body['ExportMode'] = request.export_mode
        if not DaraCore.is_null(request.export_name):
            body['ExportName'] = request.export_name
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scene):
            body['Scene'] = request.scene
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportScanResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def export_scan_result(
        self,
        request: main_models.ExportScanResultRequest,
    ) -> main_models.ExportScanResultResponse:
        runtime = RuntimeOptions()
        return self.export_scan_result_with_options(request, runtime)

    async def export_scan_result_async(
        self,
        request: main_models.ExportScanResultRequest,
    ) -> main_models.ExportScanResultResponse:
        runtime = RuntimeOptions()
        return await self.export_scan_result_with_options_async(request, runtime)

    def export_text_scan_result_with_options(
        self,
        tmp_req: main_models.ExportTextScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportTextScanResultResponse:
        tmp_req.validate()
        request = main_models.ExportTextScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportTextScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportTextScanResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def export_text_scan_result_with_options_async(
        self,
        tmp_req: main_models.ExportTextScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExportTextScanResultResponse:
        tmp_req.validate()
        request = main_models.ExportTextScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExportTextScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExportTextScanResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def export_text_scan_result(
        self,
        request: main_models.ExportTextScanResultRequest,
    ) -> main_models.ExportTextScanResultResponse:
        runtime = RuntimeOptions()
        return self.export_text_scan_result_with_options(request, runtime)

    async def export_text_scan_result_async(
        self,
        request: main_models.ExportTextScanResultRequest,
    ) -> main_models.ExportTextScanResultResponse:
        runtime = RuntimeOptions()
        return await self.export_text_scan_result_with_options_async(request, runtime)

    def get_ai_app_detail_with_options(
        self,
        request: main_models.GetAiAppDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_app_detail_with_options_async(
        self,
        request: main_models.GetAiAppDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_app_detail(
        self,
        request: main_models.GetAiAppDetailRequest,
    ) -> main_models.GetAiAppDetailResponse:
        runtime = RuntimeOptions()
        return self.get_ai_app_detail_with_options(request, runtime)

    async def get_ai_app_detail_async(
        self,
        request: main_models.GetAiAppDetailRequest,
    ) -> main_models.GetAiAppDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_app_detail_with_options_async(request, runtime)

    def get_ai_app_detail_stat_with_options(
        self,
        request: main_models.GetAiAppDetailStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppDetailStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppDetailStat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppDetailStatResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_app_detail_stat_with_options_async(
        self,
        request: main_models.GetAiAppDetailStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppDetailStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppDetailStat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppDetailStatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_app_detail_stat(
        self,
        request: main_models.GetAiAppDetailStatRequest,
    ) -> main_models.GetAiAppDetailStatResponse:
        runtime = RuntimeOptions()
        return self.get_ai_app_detail_stat_with_options(request, runtime)

    async def get_ai_app_detail_stat_async(
        self,
        request: main_models.GetAiAppDetailStatRequest,
    ) -> main_models.GetAiAppDetailStatResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_app_detail_stat_with_options_async(request, runtime)

    def get_ai_app_detail_topo_with_options(
        self,
        tmp_req: main_models.GetAiAppDetailTopoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppDetailTopoResponse:
        tmp_req.validate()
        request = main_models.GetAiAppDetailTopoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.time_query):
            request.time_query_shrink = Utils.array_to_string_with_specified_style(tmp_req.time_query, 'TimeQuery', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.time_query_shrink):
            query['TimeQuery'] = request.time_query_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppDetailTopo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppDetailTopoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_app_detail_topo_with_options_async(
        self,
        tmp_req: main_models.GetAiAppDetailTopoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppDetailTopoResponse:
        tmp_req.validate()
        request = main_models.GetAiAppDetailTopoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.time_query):
            request.time_query_shrink = Utils.array_to_string_with_specified_style(tmp_req.time_query, 'TimeQuery', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.time_query_shrink):
            query['TimeQuery'] = request.time_query_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppDetailTopo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppDetailTopoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_app_detail_topo(
        self,
        request: main_models.GetAiAppDetailTopoRequest,
    ) -> main_models.GetAiAppDetailTopoResponse:
        runtime = RuntimeOptions()
        return self.get_ai_app_detail_topo_with_options(request, runtime)

    async def get_ai_app_detail_topo_async(
        self,
        request: main_models.GetAiAppDetailTopoRequest,
    ) -> main_models.GetAiAppDetailTopoResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_app_detail_topo_with_options_async(request, runtime)

    def get_ai_app_node_detail_with_options(
        self,
        request: main_models.GetAiAppNodeDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppNodeDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.node_id):
            query['NodeId'] = request.node_id
        if not DaraCore.is_null(request.node_name):
            query['NodeName'] = request.node_name
        if not DaraCore.is_null(request.node_type):
            query['NodeType'] = request.node_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppNodeDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppNodeDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_app_node_detail_with_options_async(
        self,
        request: main_models.GetAiAppNodeDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppNodeDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.node_id):
            query['NodeId'] = request.node_id
        if not DaraCore.is_null(request.node_name):
            query['NodeName'] = request.node_name
        if not DaraCore.is_null(request.node_type):
            query['NodeType'] = request.node_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppNodeDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppNodeDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_app_node_detail(
        self,
        request: main_models.GetAiAppNodeDetailRequest,
    ) -> main_models.GetAiAppNodeDetailResponse:
        runtime = RuntimeOptions()
        return self.get_ai_app_node_detail_with_options(request, runtime)

    async def get_ai_app_node_detail_async(
        self,
        request: main_models.GetAiAppNodeDetailRequest,
    ) -> main_models.GetAiAppNodeDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_app_node_detail_with_options_async(request, runtime)

    def get_ai_app_overview_with_options(
        self,
        request: main_models.GetAiAppOverviewRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppOverviewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppOverview',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppOverviewResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_app_overview_with_options_async(
        self,
        request: main_models.GetAiAppOverviewRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppOverviewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppOverview',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppOverviewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_app_overview(
        self,
        request: main_models.GetAiAppOverviewRequest,
    ) -> main_models.GetAiAppOverviewResponse:
        runtime = RuntimeOptions()
        return self.get_ai_app_overview_with_options(request, runtime)

    async def get_ai_app_overview_async(
        self,
        request: main_models.GetAiAppOverviewRequest,
    ) -> main_models.GetAiAppOverviewResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_app_overview_with_options_async(request, runtime)

    def get_ai_app_stats_with_options(
        self,
        request: main_models.GetAiAppStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.by_month):
            query['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppStatsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_app_stats_with_options_async(
        self,
        request: main_models.GetAiAppStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.by_month):
            query['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppStatsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_app_stats(
        self,
        request: main_models.GetAiAppStatsRequest,
    ) -> main_models.GetAiAppStatsResponse:
        runtime = RuntimeOptions()
        return self.get_ai_app_stats_with_options(request, runtime)

    async def get_ai_app_stats_async(
        self,
        request: main_models.GetAiAppStatsRequest,
    ) -> main_models.GetAiAppStatsResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_app_stats_with_options_async(request, runtime)

    def get_ai_app_trace_detail_with_options(
        self,
        request: main_models.GetAiAppTraceDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppTraceDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.trace_id):
            query['TraceId'] = request.trace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppTraceDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppTraceDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_app_trace_detail_with_options_async(
        self,
        request: main_models.GetAiAppTraceDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiAppTraceDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.trace_id):
            query['TraceId'] = request.trace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiAppTraceDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiAppTraceDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_app_trace_detail(
        self,
        request: main_models.GetAiAppTraceDetailRequest,
    ) -> main_models.GetAiAppTraceDetailResponse:
        runtime = RuntimeOptions()
        return self.get_ai_app_trace_detail_with_options(request, runtime)

    async def get_ai_app_trace_detail_async(
        self,
        request: main_models.GetAiAppTraceDetailRequest,
    ) -> main_models.GetAiAppTraceDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_app_trace_detail_with_options_async(request, runtime)

    def get_answer_import_progress_with_options(
        self,
        request: main_models.GetAnswerImportProgressRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAnswerImportProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAnswerImportProgress',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAnswerImportProgressResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_answer_import_progress_with_options_async(
        self,
        request: main_models.GetAnswerImportProgressRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAnswerImportProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAnswerImportProgress',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAnswerImportProgressResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_answer_import_progress(
        self,
        request: main_models.GetAnswerImportProgressRequest,
    ) -> main_models.GetAnswerImportProgressResponse:
        runtime = RuntimeOptions()
        return self.get_answer_import_progress_with_options(request, runtime)

    async def get_answer_import_progress_async(
        self,
        request: main_models.GetAnswerImportProgressRequest,
    ) -> main_models.GetAnswerImportProgressResponse:
        runtime = RuntimeOptions()
        return await self.get_answer_import_progress_with_options_async(request, runtime)

    def get_app_config_with_options(
        self,
        request: main_models.GetAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAppConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_app_config_with_options_async(
        self,
        request: main_models.GetAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAppConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_app_config(
        self,
        request: main_models.GetAppConfigRequest,
    ) -> main_models.GetAppConfigResponse:
        runtime = RuntimeOptions()
        return self.get_app_config_with_options(request, runtime)

    async def get_app_config_async(
        self,
        request: main_models.GetAppConfigRequest,
    ) -> main_models.GetAppConfigResponse:
        runtime = RuntimeOptions()
        return await self.get_app_config_with_options_async(request, runtime)

    def get_backup_buckets_list_with_options(
        self,
        request: main_models.GetBackupBucketsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBackupBucketsListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBackupBucketsList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBackupBucketsListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_backup_buckets_list_with_options_async(
        self,
        request: main_models.GetBackupBucketsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBackupBucketsListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBackupBucketsList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBackupBucketsListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_backup_buckets_list(
        self,
        request: main_models.GetBackupBucketsListRequest,
    ) -> main_models.GetBackupBucketsListResponse:
        runtime = RuntimeOptions()
        return self.get_backup_buckets_list_with_options(request, runtime)

    async def get_backup_buckets_list_async(
        self,
        request: main_models.GetBackupBucketsListRequest,
    ) -> main_models.GetBackupBucketsListResponse:
        runtime = RuntimeOptions()
        return await self.get_backup_buckets_list_with_options_async(request, runtime)

    def get_backup_config_with_options(
        self,
        request: main_models.GetBackupConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBackupConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBackupConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBackupConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_backup_config_with_options_async(
        self,
        request: main_models.GetBackupConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBackupConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBackupConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBackupConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_backup_config(
        self,
        request: main_models.GetBackupConfigRequest,
    ) -> main_models.GetBackupConfigResponse:
        runtime = RuntimeOptions()
        return self.get_backup_config_with_options(request, runtime)

    async def get_backup_config_async(
        self,
        request: main_models.GetBackupConfigRequest,
    ) -> main_models.GetBackupConfigResponse:
        runtime = RuntimeOptions()
        return await self.get_backup_config_with_options_async(request, runtime)

    def get_backup_status_with_options(
        self,
        request: main_models.GetBackupStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBackupStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBackupStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBackupStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_backup_status_with_options_async(
        self,
        request: main_models.GetBackupStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBackupStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBackupStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBackupStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_backup_status(
        self,
        request: main_models.GetBackupStatusRequest,
    ) -> main_models.GetBackupStatusResponse:
        runtime = RuntimeOptions()
        return self.get_backup_status_with_options(request, runtime)

    async def get_backup_status_async(
        self,
        request: main_models.GetBackupStatusRequest,
    ) -> main_models.GetBackupStatusResponse:
        runtime = RuntimeOptions()
        return await self.get_backup_status_with_options_async(request, runtime)

    def get_buckets_list_with_options(
        self,
        request: main_models.GetBucketsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBucketsListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBucketsList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBucketsListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_buckets_list_with_options_async(
        self,
        request: main_models.GetBucketsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBucketsListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBucketsList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBucketsListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_buckets_list(
        self,
        request: main_models.GetBucketsListRequest,
    ) -> main_models.GetBucketsListResponse:
        runtime = RuntimeOptions()
        return self.get_buckets_list_with_options(request, runtime)

    async def get_buckets_list_async(
        self,
        request: main_models.GetBucketsListRequest,
    ) -> main_models.GetBucketsListResponse:
        runtime = RuntimeOptions()
        return await self.get_buckets_list_with_options_async(request, runtime)

    def get_cip_stats_with_options(
        self,
        request: main_models.GetCipStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCipStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.label):
            body['Label'] = request.label
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.sub_uid):
            body['SubUid'] = request.sub_uid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetCipStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCipStatsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_cip_stats_with_options_async(
        self,
        request: main_models.GetCipStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCipStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.label):
            body['Label'] = request.label
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        if not DaraCore.is_null(request.sub_uid):
            body['SubUid'] = request.sub_uid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetCipStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCipStatsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_cip_stats(
        self,
        request: main_models.GetCipStatsRequest,
    ) -> main_models.GetCipStatsResponse:
        runtime = RuntimeOptions()
        return self.get_cip_stats_with_options(request, runtime)

    async def get_cip_stats_async(
        self,
        request: main_models.GetCipStatsRequest,
    ) -> main_models.GetCipStatsResponse:
        runtime = RuntimeOptions()
        return await self.get_cip_stats_with_options_async(request, runtime)

    def get_execute_time_with_options(
        self,
        request: main_models.GetExecuteTimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetExecuteTimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetExecuteTime',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExecuteTimeResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_execute_time_with_options_async(
        self,
        request: main_models.GetExecuteTimeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetExecuteTimeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetExecuteTime',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExecuteTimeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_execute_time(
        self,
        request: main_models.GetExecuteTimeRequest,
    ) -> main_models.GetExecuteTimeResponse:
        runtime = RuntimeOptions()
        return self.get_execute_time_with_options(request, runtime)

    async def get_execute_time_async(
        self,
        request: main_models.GetExecuteTimeRequest,
    ) -> main_models.GetExecuteTimeResponse:
        runtime = RuntimeOptions()
        return await self.get_execute_time_with_options_async(request, runtime)

    def get_feature_config_with_options(
        self,
        request: main_models.GetFeatureConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFeatureConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.query):
            body['Query'] = request.query
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetFeatureConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFeatureConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_feature_config_with_options_async(
        self,
        request: main_models.GetFeatureConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFeatureConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.query):
            body['Query'] = request.query
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetFeatureConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFeatureConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_feature_config(
        self,
        request: main_models.GetFeatureConfigRequest,
    ) -> main_models.GetFeatureConfigResponse:
        runtime = RuntimeOptions()
        return self.get_feature_config_with_options(request, runtime)

    async def get_feature_config_async(
        self,
        request: main_models.GetFeatureConfigRequest,
    ) -> main_models.GetFeatureConfigResponse:
        runtime = RuntimeOptions()
        return await self.get_feature_config_with_options_async(request, runtime)

    def get_guard_log_stats_with_options(
        self,
        request: main_models.GetGuardLogStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetGuardLogStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGuardLogStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGuardLogStatsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_guard_log_stats_with_options_async(
        self,
        request: main_models.GetGuardLogStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetGuardLogStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGuardLogStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGuardLogStatsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_guard_log_stats(
        self,
        request: main_models.GetGuardLogStatsRequest,
    ) -> main_models.GetGuardLogStatsResponse:
        runtime = RuntimeOptions()
        return self.get_guard_log_stats_with_options(request, runtime)

    async def get_guard_log_stats_async(
        self,
        request: main_models.GetGuardLogStatsRequest,
    ) -> main_models.GetGuardLogStatsResponse:
        runtime = RuntimeOptions()
        return await self.get_guard_log_stats_with_options_async(request, runtime)

    def get_guard_status_with_options(
        self,
        request: main_models.GetGuardStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetGuardStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGuardStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGuardStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_guard_status_with_options_async(
        self,
        request: main_models.GetGuardStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetGuardStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetGuardStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetGuardStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_guard_status(
        self,
        request: main_models.GetGuardStatusRequest,
    ) -> main_models.GetGuardStatusResponse:
        runtime = RuntimeOptions()
        return self.get_guard_status_with_options(request, runtime)

    async def get_guard_status_async(
        self,
        request: main_models.GetGuardStatusRequest,
    ) -> main_models.GetGuardStatusResponse:
        runtime = RuntimeOptions()
        return await self.get_guard_status_with_options_async(request, runtime)

    def get_image_scene_label_conf_with_options(
        self,
        request: main_models.GetImageSceneLabelConfRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageSceneLabelConfResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImageSceneLabelConf',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageSceneLabelConfResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_image_scene_label_conf_with_options_async(
        self,
        request: main_models.GetImageSceneLabelConfRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageSceneLabelConfResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImageSceneLabelConf',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageSceneLabelConfResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_image_scene_label_conf(
        self,
        request: main_models.GetImageSceneLabelConfRequest,
    ) -> main_models.GetImageSceneLabelConfResponse:
        runtime = RuntimeOptions()
        return self.get_image_scene_label_conf_with_options(request, runtime)

    async def get_image_scene_label_conf_async(
        self,
        request: main_models.GetImageSceneLabelConfRequest,
    ) -> main_models.GetImageSceneLabelConfResponse:
        runtime = RuntimeOptions()
        return await self.get_image_scene_label_conf_with_options_async(request, runtime)

    def get_image_scene_label_list_conf_with_options(
        self,
        request: main_models.GetImageSceneLabelListConfRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageSceneLabelListConfResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_service_code):
            query['ImageServiceCode'] = request.image_service_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImageSceneLabelListConf',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageSceneLabelListConfResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_image_scene_label_list_conf_with_options_async(
        self,
        request: main_models.GetImageSceneLabelListConfRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageSceneLabelListConfResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_service_code):
            query['ImageServiceCode'] = request.image_service_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImageSceneLabelListConf',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageSceneLabelListConfResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_image_scene_label_list_conf(
        self,
        request: main_models.GetImageSceneLabelListConfRequest,
    ) -> main_models.GetImageSceneLabelListConfResponse:
        runtime = RuntimeOptions()
        return self.get_image_scene_label_list_conf_with_options(request, runtime)

    async def get_image_scene_label_list_conf_async(
        self,
        request: main_models.GetImageSceneLabelListConfRequest,
    ) -> main_models.GetImageSceneLabelListConfResponse:
        runtime = RuntimeOptions()
        return await self.get_image_scene_label_list_conf_with_options_async(request, runtime)

    def get_job_name_list_with_options(
        self,
        tmp_req: main_models.GetJobNameListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobNameListResponse:
        tmp_req.validate()
        request = main_models.GetJobNameListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobNameList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobNameListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_name_list_with_options_async(
        self,
        tmp_req: main_models.GetJobNameListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetJobNameListResponse:
        tmp_req.validate()
        request = main_models.GetJobNameListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobNameList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobNameListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_name_list(
        self,
        request: main_models.GetJobNameListRequest,
    ) -> main_models.GetJobNameListResponse:
        runtime = RuntimeOptions()
        return self.get_job_name_list_with_options(request, runtime)

    async def get_job_name_list_async(
        self,
        request: main_models.GetJobNameListRequest,
    ) -> main_models.GetJobNameListResponse:
        runtime = RuntimeOptions()
        return await self.get_job_name_list_with_options_async(request, runtime)

    def get_keyword_import_result_with_options(
        self,
        request: main_models.GetKeywordImportResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetKeywordImportResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetKeywordImportResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKeywordImportResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_keyword_import_result_with_options_async(
        self,
        request: main_models.GetKeywordImportResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetKeywordImportResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetKeywordImportResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKeywordImportResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_keyword_import_result(
        self,
        request: main_models.GetKeywordImportResultRequest,
    ) -> main_models.GetKeywordImportResultResponse:
        runtime = RuntimeOptions()
        return self.get_keyword_import_result_with_options(request, runtime)

    async def get_keyword_import_result_async(
        self,
        request: main_models.GetKeywordImportResultRequest,
    ) -> main_models.GetKeywordImportResultResponse:
        runtime = RuntimeOptions()
        return await self.get_keyword_import_result_with_options_async(request, runtime)

    def get_keyword_lib_with_options(
        self,
        request: main_models.GetKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKeywordLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_keyword_lib_with_options_async(
        self,
        request: main_models.GetKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKeywordLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_keyword_lib(
        self,
        request: main_models.GetKeywordLibRequest,
    ) -> main_models.GetKeywordLibResponse:
        runtime = RuntimeOptions()
        return self.get_keyword_lib_with_options(request, runtime)

    async def get_keyword_lib_async(
        self,
        request: main_models.GetKeywordLibRequest,
    ) -> main_models.GetKeywordLibResponse:
        runtime = RuntimeOptions()
        return await self.get_keyword_lib_with_options_async(request, runtime)

    def get_oss_check_freeze_result_with_options(
        self,
        tmp_req: main_models.GetOssCheckFreezeResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckFreezeResultResponse:
        tmp_req.validate()
        request = main_models.GetOssCheckFreezeResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.finish_num):
            query['FinishNum'] = request.finish_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckFreezeResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckFreezeResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_oss_check_freeze_result_with_options_async(
        self,
        tmp_req: main_models.GetOssCheckFreezeResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckFreezeResultResponse:
        tmp_req.validate()
        request = main_models.GetOssCheckFreezeResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.finish_num):
            query['FinishNum'] = request.finish_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckFreezeResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckFreezeResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_oss_check_freeze_result(
        self,
        request: main_models.GetOssCheckFreezeResultRequest,
    ) -> main_models.GetOssCheckFreezeResultResponse:
        runtime = RuntimeOptions()
        return self.get_oss_check_freeze_result_with_options(request, runtime)

    async def get_oss_check_freeze_result_async(
        self,
        request: main_models.GetOssCheckFreezeResultRequest,
    ) -> main_models.GetOssCheckFreezeResultResponse:
        runtime = RuntimeOptions()
        return await self.get_oss_check_freeze_result_with_options_async(request, runtime)

    def get_oss_check_result_detail_with_options(
        self,
        request: main_models.GetOssCheckResultDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckResultDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket):
            query['Bucket'] = request.bucket
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.object):
            query['Object'] = request.object
        if not DaraCore.is_null(request.parent_task_id):
            query['ParentTaskId'] = request.parent_task_id
        if not DaraCore.is_null(request.query_request_id):
            query['QueryRequestId'] = request.query_request_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckResultDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckResultDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_oss_check_result_detail_with_options_async(
        self,
        request: main_models.GetOssCheckResultDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckResultDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket):
            query['Bucket'] = request.bucket
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.object):
            query['Object'] = request.object
        if not DaraCore.is_null(request.parent_task_id):
            query['ParentTaskId'] = request.parent_task_id
        if not DaraCore.is_null(request.query_request_id):
            query['QueryRequestId'] = request.query_request_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckResultDetail',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckResultDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_oss_check_result_detail(
        self,
        request: main_models.GetOssCheckResultDetailRequest,
    ) -> main_models.GetOssCheckResultDetailResponse:
        runtime = RuntimeOptions()
        return self.get_oss_check_result_detail_with_options(request, runtime)

    async def get_oss_check_result_detail_async(
        self,
        request: main_models.GetOssCheckResultDetailRequest,
    ) -> main_models.GetOssCheckResultDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_oss_check_result_detail_with_options_async(request, runtime)

    def get_oss_check_stat_with_options(
        self,
        request: main_models.GetOssCheckStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.parent_task_id):
            body['ParentTaskId'] = request.parent_task_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckStat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckStatResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_oss_check_stat_with_options_async(
        self,
        request: main_models.GetOssCheckStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_month):
            body['ByMonth'] = request.by_month
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.parent_task_id):
            body['ParentTaskId'] = request.parent_task_id
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckStat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckStatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_oss_check_stat(
        self,
        request: main_models.GetOssCheckStatRequest,
    ) -> main_models.GetOssCheckStatResponse:
        runtime = RuntimeOptions()
        return self.get_oss_check_stat_with_options(request, runtime)

    async def get_oss_check_stat_async(
        self,
        request: main_models.GetOssCheckStatRequest,
    ) -> main_models.GetOssCheckStatResponse:
        runtime = RuntimeOptions()
        return await self.get_oss_check_stat_with_options_async(request, runtime)

    def get_oss_check_status_with_options(
        self,
        request: main_models.GetOssCheckStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_oss_check_status_with_options_async(
        self,
        request: main_models.GetOssCheckStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_oss_check_status(
        self,
        request: main_models.GetOssCheckStatusRequest,
    ) -> main_models.GetOssCheckStatusResponse:
        runtime = RuntimeOptions()
        return self.get_oss_check_status_with_options(request, runtime)

    async def get_oss_check_status_async(
        self,
        request: main_models.GetOssCheckStatusRequest,
    ) -> main_models.GetOssCheckStatusResponse:
        runtime = RuntimeOptions()
        return await self.get_oss_check_status_with_options_async(request, runtime)

    def get_oss_check_task_info_with_options(
        self,
        request: main_models.GetOssCheckTaskInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckTaskInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.parent_task_id):
            query['ParentTaskId'] = request.parent_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckTaskInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckTaskInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_oss_check_task_info_with_options_async(
        self,
        request: main_models.GetOssCheckTaskInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetOssCheckTaskInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.parent_task_id):
            query['ParentTaskId'] = request.parent_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOssCheckTaskInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOssCheckTaskInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_oss_check_task_info(
        self,
        request: main_models.GetOssCheckTaskInfoRequest,
    ) -> main_models.GetOssCheckTaskInfoResponse:
        runtime = RuntimeOptions()
        return self.get_oss_check_task_info_with_options(request, runtime)

    async def get_oss_check_task_info_async(
        self,
        request: main_models.GetOssCheckTaskInfoRequest,
    ) -> main_models.GetOssCheckTaskInfoResponse:
        runtime = RuntimeOptions()
        return await self.get_oss_check_task_info_with_options_async(request, runtime)

    def get_prompt_test_result_with_options(
        self,
        request: main_models.GetPromptTestResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPromptTestResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.text):
            query['Text'] = request.text
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPromptTestResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPromptTestResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_prompt_test_result_with_options_async(
        self,
        request: main_models.GetPromptTestResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPromptTestResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.text):
            query['Text'] = request.text
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPromptTestResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPromptTestResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_prompt_test_result(
        self,
        request: main_models.GetPromptTestResultRequest,
    ) -> main_models.GetPromptTestResultResponse:
        runtime = RuntimeOptions()
        return self.get_prompt_test_result_with_options(request, runtime)

    async def get_prompt_test_result_async(
        self,
        request: main_models.GetPromptTestResultRequest,
    ) -> main_models.GetPromptTestResultResponse:
        runtime = RuntimeOptions()
        return await self.get_prompt_test_result_with_options_async(request, runtime)

    def get_qps_stats_with_options(
        self,
        request: main_models.GetQpsStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetQpsStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQpsStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQpsStatsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_qps_stats_with_options_async(
        self,
        request: main_models.GetQpsStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetQpsStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQpsStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQpsStatsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_qps_stats(
        self,
        request: main_models.GetQpsStatsRequest,
    ) -> main_models.GetQpsStatsResponse:
        runtime = RuntimeOptions()
        return self.get_qps_stats_with_options(request, runtime)

    async def get_qps_stats_async(
        self,
        request: main_models.GetQpsStatsRequest,
    ) -> main_models.GetQpsStatsResponse:
        runtime = RuntimeOptions()
        return await self.get_qps_stats_with_options_async(request, runtime)

    def get_risk_stats_with_options(
        self,
        request: main_models.GetRiskStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRiskStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['Channel'] = request.channel
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRiskStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRiskStatsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_risk_stats_with_options_async(
        self,
        request: main_models.GetRiskStatsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRiskStatsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['Channel'] = request.channel
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRiskStats',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRiskStatsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_risk_stats(
        self,
        request: main_models.GetRiskStatsRequest,
    ) -> main_models.GetRiskStatsResponse:
        runtime = RuntimeOptions()
        return self.get_risk_stats_with_options(request, runtime)

    async def get_risk_stats_async(
        self,
        request: main_models.GetRiskStatsRequest,
    ) -> main_models.GetRiskStatsResponse:
        runtime = RuntimeOptions()
        return await self.get_risk_stats_with_options_async(request, runtime)

    def get_scan_num_with_options(
        self,
        request: main_models.GetScanNumRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScanNumResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.buckets):
            query['Buckets'] = request.buckets
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScanNum',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScanNumResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_scan_num_with_options_async(
        self,
        request: main_models.GetScanNumRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScanNumResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.buckets):
            query['Buckets'] = request.buckets
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScanNum',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScanNumResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_scan_num(
        self,
        request: main_models.GetScanNumRequest,
    ) -> main_models.GetScanNumResponse:
        runtime = RuntimeOptions()
        return self.get_scan_num_with_options(request, runtime)

    async def get_scan_num_async(
        self,
        request: main_models.GetScanNumRequest,
    ) -> main_models.GetScanNumResponse:
        runtime = RuntimeOptions()
        return await self.get_scan_num_with_options_async(request, runtime)

    def get_scan_result_with_options(
        self,
        tmp_req: main_models.GetScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScanResultResponse:
        tmp_req.validate()
        request = main_models.GetScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScanResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_scan_result_with_options_async(
        self,
        tmp_req: main_models.GetScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScanResultResponse:
        tmp_req.validate()
        request = main_models.GetScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScanResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_scan_result(
        self,
        request: main_models.GetScanResultRequest,
    ) -> main_models.GetScanResultResponse:
        runtime = RuntimeOptions()
        return self.get_scan_result_with_options(request, runtime)

    async def get_scan_result_async(
        self,
        request: main_models.GetScanResultRequest,
    ) -> main_models.GetScanResultResponse:
        runtime = RuntimeOptions()
        return await self.get_scan_result_with_options_async(request, runtime)

    def get_service_conf_with_options(
        self,
        request: main_models.GetServiceConfRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceConfResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_default):
            body['ByDefault'] = request.by_default
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scene):
            body['Scene'] = request.scene
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceConf',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceConfResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_conf_with_options_async(
        self,
        request: main_models.GetServiceConfRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceConfResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.by_default):
            body['ByDefault'] = request.by_default
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scene):
            body['Scene'] = request.scene
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceConf',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceConfResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service_conf(
        self,
        request: main_models.GetServiceConfRequest,
    ) -> main_models.GetServiceConfResponse:
        runtime = RuntimeOptions()
        return self.get_service_conf_with_options(request, runtime)

    async def get_service_conf_async(
        self,
        request: main_models.GetServiceConfRequest,
    ) -> main_models.GetServiceConfResponse:
        runtime = RuntimeOptions()
        return await self.get_service_conf_with_options_async(request, runtime)

    def get_service_config_with_options(
        self,
        request: main_models.GetServiceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_config_with_options_async(
        self,
        request: main_models.GetServiceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service_config(
        self,
        request: main_models.GetServiceConfigRequest,
    ) -> main_models.GetServiceConfigResponse:
        runtime = RuntimeOptions()
        return self.get_service_config_with_options(request, runtime)

    async def get_service_config_async(
        self,
        request: main_models.GetServiceConfigRequest,
    ) -> main_models.GetServiceConfigResponse:
        runtime = RuntimeOptions()
        return await self.get_service_config_with_options_async(request, runtime)

    def get_service_label_config_with_options(
        self,
        request: main_models.GetServiceLabelConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceLabelConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceLabelConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceLabelConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_service_label_config_with_options_async(
        self,
        request: main_models.GetServiceLabelConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetServiceLabelConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetServiceLabelConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetServiceLabelConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_service_label_config(
        self,
        request: main_models.GetServiceLabelConfigRequest,
    ) -> main_models.GetServiceLabelConfigResponse:
        runtime = RuntimeOptions()
        return self.get_service_label_config_with_options(request, runtime)

    async def get_service_label_config_async(
        self,
        request: main_models.GetServiceLabelConfigRequest,
    ) -> main_models.GetServiceLabelConfigResponse:
        runtime = RuntimeOptions()
        return await self.get_service_label_config_with_options_async(request, runtime)

    def get_stock_oss_check_tasks_list_with_options(
        self,
        tmp_req: main_models.GetStockOssCheckTasksListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStockOssCheckTasksListResponse:
        tmp_req.validate()
        request = main_models.GetStockOssCheckTasksListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.is_inc):
            query['IsInc'] = request.is_inc
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_time):
            body['EndTime'] = request.end_time
        if not DaraCore.is_null(request.media_type):
            body['MediaType'] = request.media_type
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetStockOssCheckTasksList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStockOssCheckTasksListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_stock_oss_check_tasks_list_with_options_async(
        self,
        tmp_req: main_models.GetStockOssCheckTasksListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStockOssCheckTasksListResponse:
        tmp_req.validate()
        request = main_models.GetStockOssCheckTasksListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.is_inc):
            query['IsInc'] = request.is_inc
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_time):
            body['EndTime'] = request.end_time
        if not DaraCore.is_null(request.media_type):
            body['MediaType'] = request.media_type
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_time):
            body['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetStockOssCheckTasksList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStockOssCheckTasksListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_stock_oss_check_tasks_list(
        self,
        request: main_models.GetStockOssCheckTasksListRequest,
    ) -> main_models.GetStockOssCheckTasksListResponse:
        runtime = RuntimeOptions()
        return self.get_stock_oss_check_tasks_list_with_options(request, runtime)

    async def get_stock_oss_check_tasks_list_async(
        self,
        request: main_models.GetStockOssCheckTasksListRequest,
    ) -> main_models.GetStockOssCheckTasksListResponse:
        runtime = RuntimeOptions()
        return await self.get_stock_oss_check_tasks_list_with_options_async(request, runtime)

    def get_text_scan_result_with_options(
        self,
        tmp_req: main_models.GetTextScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTextScanResultResponse:
        tmp_req.validate()
        request = main_models.GetTextScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetTextScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTextScanResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_text_scan_result_with_options_async(
        self,
        tmp_req: main_models.GetTextScanResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTextScanResultResponse:
        tmp_req.validate()
        request = main_models.GetTextScanResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query):
            request.query_shrink = Utils.array_to_string_with_specified_style(tmp_req.query, 'Query', 'json')
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query_shrink):
            body['Query'] = request.query_shrink
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetTextScanResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTextScanResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_text_scan_result(
        self,
        request: main_models.GetTextScanResultRequest,
    ) -> main_models.GetTextScanResultResponse:
        runtime = RuntimeOptions()
        return self.get_text_scan_result_with_options(request, runtime)

    async def get_text_scan_result_async(
        self,
        request: main_models.GetTextScanResultRequest,
    ) -> main_models.GetTextScanResultResponse:
        runtime = RuntimeOptions()
        return await self.get_text_scan_result_with_options_async(request, runtime)

    def get_tune_proposal_by_id_with_options(
        self,
        request: main_models.GetTuneProposalByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTuneProposalByIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTuneProposalById',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTuneProposalByIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_tune_proposal_by_id_with_options_async(
        self,
        request: main_models.GetTuneProposalByIdRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTuneProposalByIdResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTuneProposalById',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTuneProposalByIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_tune_proposal_by_id(
        self,
        request: main_models.GetTuneProposalByIdRequest,
    ) -> main_models.GetTuneProposalByIdResponse:
        runtime = RuntimeOptions()
        return self.get_tune_proposal_by_id_with_options(request, runtime)

    async def get_tune_proposal_by_id_async(
        self,
        request: main_models.GetTuneProposalByIdRequest,
    ) -> main_models.GetTuneProposalByIdResponse:
        runtime = RuntimeOptions()
        return await self.get_tune_proposal_by_id_with_options_async(request, runtime)

    def get_upload_content_with_options(
        self,
        request: main_models.GetUploadContentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadContentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.upload_url):
            query['UploadUrl'] = request.upload_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadContent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadContentResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_upload_content_with_options_async(
        self,
        request: main_models.GetUploadContentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadContentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.upload_url):
            query['UploadUrl'] = request.upload_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadContent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadContentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_upload_content(
        self,
        request: main_models.GetUploadContentRequest,
    ) -> main_models.GetUploadContentResponse:
        runtime = RuntimeOptions()
        return self.get_upload_content_with_options(request, runtime)

    async def get_upload_content_async(
        self,
        request: main_models.GetUploadContentRequest,
    ) -> main_models.GetUploadContentResponse:
        runtime = RuntimeOptions()
        return await self.get_upload_content_with_options_async(request, runtime)

    def get_upload_info_with_options(
        self,
        request: main_models.GetUploadInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_upload_info_with_options_async(
        self,
        request: main_models.GetUploadInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_upload_info(
        self,
        request: main_models.GetUploadInfoRequest,
    ) -> main_models.GetUploadInfoResponse:
        runtime = RuntimeOptions()
        return self.get_upload_info_with_options(request, runtime)

    async def get_upload_info_async(
        self,
        request: main_models.GetUploadInfoRequest,
    ) -> main_models.GetUploadInfoResponse:
        runtime = RuntimeOptions()
        return await self.get_upload_info_with_options_async(request, runtime)

    def get_upload_link_with_options(
        self,
        request: main_models.GetUploadLinkRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadLinkResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.upload_url):
            query['UploadUrl'] = request.upload_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadLink',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadLinkResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_upload_link_with_options_async(
        self,
        request: main_models.GetUploadLinkRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUploadLinkResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.upload_url):
            query['UploadUrl'] = request.upload_url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetUploadLink',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUploadLinkResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_upload_link(
        self,
        request: main_models.GetUploadLinkRequest,
    ) -> main_models.GetUploadLinkResponse:
        runtime = RuntimeOptions()
        return self.get_upload_link_with_options(request, runtime)

    async def get_upload_link_async(
        self,
        request: main_models.GetUploadLinkRequest,
    ) -> main_models.GetUploadLinkResponse:
        runtime = RuntimeOptions()
        return await self.get_upload_link_with_options_async(request, runtime)

    def get_user_buy_status_with_options(
        self,
        request: main_models.GetUserBuyStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserBuyStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.commodity_code):
            body['CommodityCode'] = request.commodity_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserBuyStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserBuyStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_user_buy_status_with_options_async(
        self,
        request: main_models.GetUserBuyStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetUserBuyStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.commodity_code):
            body['CommodityCode'] = request.commodity_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetUserBuyStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserBuyStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_user_buy_status(
        self,
        request: main_models.GetUserBuyStatusRequest,
    ) -> main_models.GetUserBuyStatusResponse:
        runtime = RuntimeOptions()
        return self.get_user_buy_status_with_options(request, runtime)

    async def get_user_buy_status_async(
        self,
        request: main_models.GetUserBuyStatusRequest,
    ) -> main_models.GetUserBuyStatusResponse:
        runtime = RuntimeOptions()
        return await self.get_user_buy_status_with_options_async(request, runtime)

    def init_ai_app_scan_with_options(
        self,
        request: main_models.InitAiAppScanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.InitAiAppScanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['Channel'] = request.channel
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'InitAiAppScan',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.InitAiAppScanResponse(),
            self.call_api(params, req, runtime)
        )

    async def init_ai_app_scan_with_options_async(
        self,
        request: main_models.InitAiAppScanRequest,
        runtime: RuntimeOptions,
    ) -> main_models.InitAiAppScanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['Channel'] = request.channel
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'InitAiAppScan',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.InitAiAppScanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def init_ai_app_scan(
        self,
        request: main_models.InitAiAppScanRequest,
    ) -> main_models.InitAiAppScanResponse:
        runtime = RuntimeOptions()
        return self.init_ai_app_scan_with_options(request, runtime)

    async def init_ai_app_scan_async(
        self,
        request: main_models.InitAiAppScanRequest,
    ) -> main_models.InitAiAppScanResponse:
        runtime = RuntimeOptions()
        return await self.init_ai_app_scan_with_options_async(request, runtime)

    def list_ai_app_by_page_with_options(
        self,
        request: main_models.ListAiAppByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppByPageResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ai_app_by_page_with_options_async(
        self,
        request: main_models.ListAiAppByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppByPageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ai_app_by_page(
        self,
        request: main_models.ListAiAppByPageRequest,
    ) -> main_models.ListAiAppByPageResponse:
        runtime = RuntimeOptions()
        return self.list_ai_app_by_page_with_options(request, runtime)

    async def list_ai_app_by_page_async(
        self,
        request: main_models.ListAiAppByPageRequest,
    ) -> main_models.ListAiAppByPageResponse:
        runtime = RuntimeOptions()
        return await self.list_ai_app_by_page_with_options_async(request, runtime)

    def list_ai_app_risk_event_with_options(
        self,
        request: main_models.ListAiAppRiskEventRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppRiskEventResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppRiskEvent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppRiskEventResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ai_app_risk_event_with_options_async(
        self,
        request: main_models.ListAiAppRiskEventRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppRiskEventResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppRiskEvent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppRiskEventResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ai_app_risk_event(
        self,
        request: main_models.ListAiAppRiskEventRequest,
    ) -> main_models.ListAiAppRiskEventResponse:
        runtime = RuntimeOptions()
        return self.list_ai_app_risk_event_with_options(request, runtime)

    async def list_ai_app_risk_event_async(
        self,
        request: main_models.ListAiAppRiskEventRequest,
    ) -> main_models.ListAiAppRiskEventResponse:
        runtime = RuntimeOptions()
        return await self.list_ai_app_risk_event_with_options_async(request, runtime)

    def list_ai_app_risk_event_by_page_with_options(
        self,
        request: main_models.ListAiAppRiskEventByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppRiskEventByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppRiskEventByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppRiskEventByPageResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ai_app_risk_event_by_page_with_options_async(
        self,
        request: main_models.ListAiAppRiskEventByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppRiskEventByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppRiskEventByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppRiskEventByPageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ai_app_risk_event_by_page(
        self,
        request: main_models.ListAiAppRiskEventByPageRequest,
    ) -> main_models.ListAiAppRiskEventByPageResponse:
        runtime = RuntimeOptions()
        return self.list_ai_app_risk_event_by_page_with_options(request, runtime)

    async def list_ai_app_risk_event_by_page_async(
        self,
        request: main_models.ListAiAppRiskEventByPageRequest,
    ) -> main_models.ListAiAppRiskEventByPageResponse:
        runtime = RuntimeOptions()
        return await self.list_ai_app_risk_event_by_page_with_options_async(request, runtime)

    def list_ai_app_warning_by_page_with_options(
        self,
        request: main_models.ListAiAppWarningByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppWarningByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppWarningByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppWarningByPageResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ai_app_warning_by_page_with_options_async(
        self,
        request: main_models.ListAiAppWarningByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiAppWarningByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiAppWarningByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiAppWarningByPageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ai_app_warning_by_page(
        self,
        request: main_models.ListAiAppWarningByPageRequest,
    ) -> main_models.ListAiAppWarningByPageResponse:
        runtime = RuntimeOptions()
        return self.list_ai_app_warning_by_page_with_options(request, runtime)

    async def list_ai_app_warning_by_page_async(
        self,
        request: main_models.ListAiAppWarningByPageRequest,
    ) -> main_models.ListAiAppWarningByPageResponse:
        runtime = RuntimeOptions()
        return await self.list_ai_app_warning_by_page_with_options_async(request, runtime)

    def list_answer_lib_with_options(
        self,
        request: main_models.ListAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAnswerLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_answer_lib_with_options_async(
        self,
        request: main_models.ListAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAnswerLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_answer_lib(
        self,
        request: main_models.ListAnswerLibRequest,
    ) -> main_models.ListAnswerLibResponse:
        runtime = RuntimeOptions()
        return self.list_answer_lib_with_options(request, runtime)

    async def list_answer_lib_async(
        self,
        request: main_models.ListAnswerLibRequest,
    ) -> main_models.ListAnswerLibResponse:
        runtime = RuntimeOptions()
        return await self.list_answer_lib_with_options_async(request, runtime)

    def list_app_config_history_with_options(
        self,
        request: main_models.ListAppConfigHistoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppConfigHistoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppConfigHistory',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppConfigHistoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_app_config_history_with_options_async(
        self,
        request: main_models.ListAppConfigHistoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppConfigHistoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppConfigHistory',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppConfigHistoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_app_config_history(
        self,
        request: main_models.ListAppConfigHistoryRequest,
    ) -> main_models.ListAppConfigHistoryResponse:
        runtime = RuntimeOptions()
        return self.list_app_config_history_with_options(request, runtime)

    async def list_app_config_history_async(
        self,
        request: main_models.ListAppConfigHistoryRequest,
    ) -> main_models.ListAppConfigHistoryResponse:
        runtime = RuntimeOptions()
        return await self.list_app_config_history_with_options_async(request, runtime)

    def list_app_configs_with_options(
        self,
        request: main_models.ListAppConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppConfigs',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppConfigsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_app_configs_with_options_async(
        self,
        request: main_models.ListAppConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAppConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAppConfigs',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAppConfigsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_app_configs(
        self,
        request: main_models.ListAppConfigsRequest,
    ) -> main_models.ListAppConfigsResponse:
        runtime = RuntimeOptions()
        return self.list_app_configs_with_options(request, runtime)

    async def list_app_configs_async(
        self,
        request: main_models.ListAppConfigsRequest,
    ) -> main_models.ListAppConfigsResponse:
        runtime = RuntimeOptions()
        return await self.list_app_configs_with_options_async(request, runtime)

    def list_callback_with_options(
        self,
        request: main_models.ListCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCallbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_callback_with_options_async(
        self,
        request: main_models.ListCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCallbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_callback(
        self,
        request: main_models.ListCallbackRequest,
    ) -> main_models.ListCallbackResponse:
        runtime = RuntimeOptions()
        return self.list_callback_with_options(request, runtime)

    async def list_callback_async(
        self,
        request: main_models.ListCallbackRequest,
    ) -> main_models.ListCallbackResponse:
        runtime = RuntimeOptions()
        return await self.list_callback_with_options_async(request, runtime)

    def list_guard_access_with_options(
        self,
        request: main_models.ListGuardAccessRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListGuardAccessResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['Channel'] = request.channel
        if not DaraCore.is_null(request.protocol):
            query['Protocol'] = request.protocol
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListGuardAccess',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListGuardAccessResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_guard_access_with_options_async(
        self,
        request: main_models.ListGuardAccessRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListGuardAccessResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel):
            query['Channel'] = request.channel
        if not DaraCore.is_null(request.protocol):
            query['Protocol'] = request.protocol
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListGuardAccess',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListGuardAccessResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_guard_access(
        self,
        request: main_models.ListGuardAccessRequest,
    ) -> main_models.ListGuardAccessResponse:
        runtime = RuntimeOptions()
        return self.list_guard_access_with_options(request, runtime)

    async def list_guard_access_async(
        self,
        request: main_models.ListGuardAccessRequest,
    ) -> main_models.ListGuardAccessResponse:
        runtime = RuntimeOptions()
        return await self.list_guard_access_with_options_async(request, runtime)

    def list_image_lib_with_options(
        self,
        request: main_models.ListImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_image_lib_with_options_async(
        self,
        request: main_models.ListImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImageLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_image_lib(
        self,
        request: main_models.ListImageLibRequest,
    ) -> main_models.ListImageLibResponse:
        runtime = RuntimeOptions()
        return self.list_image_lib_with_options(request, runtime)

    async def list_image_lib_async(
        self,
        request: main_models.ListImageLibRequest,
    ) -> main_models.ListImageLibResponse:
        runtime = RuntimeOptions()
        return await self.list_image_lib_with_options_async(request, runtime)

    def list_images_from_lib_with_options(
        self,
        tmp_req: main_models.ListImagesFromLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImagesFromLibResponse:
        tmp_req.validate()
        request = main_models.ListImagesFromLibShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.img_id):
            body['ImgId'] = request.img_id
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImagesFromLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImagesFromLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_images_from_lib_with_options_async(
        self,
        tmp_req: main_models.ListImagesFromLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListImagesFromLibResponse:
        tmp_req.validate()
        request = main_models.ListImagesFromLibShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            body['EndDate'] = request.end_date
        if not DaraCore.is_null(request.img_id):
            body['ImgId'] = request.img_id
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            body['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListImagesFromLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImagesFromLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_images_from_lib(
        self,
        request: main_models.ListImagesFromLibRequest,
    ) -> main_models.ListImagesFromLibResponse:
        runtime = RuntimeOptions()
        return self.list_images_from_lib_with_options(request, runtime)

    async def list_images_from_lib_async(
        self,
        request: main_models.ListImagesFromLibRequest,
    ) -> main_models.ListImagesFromLibResponse:
        runtime = RuntimeOptions()
        return await self.list_images_from_lib_with_options_async(request, runtime)

    def list_keyword_libs_with_options(
        self,
        request: main_models.ListKeywordLibsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKeywordLibsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKeywordLibs',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKeywordLibsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_keyword_libs_with_options_async(
        self,
        request: main_models.ListKeywordLibsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKeywordLibsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKeywordLibs',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKeywordLibsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_keyword_libs(
        self,
        request: main_models.ListKeywordLibsRequest,
    ) -> main_models.ListKeywordLibsResponse:
        runtime = RuntimeOptions()
        return self.list_keyword_libs_with_options(request, runtime)

    async def list_keyword_libs_async(
        self,
        request: main_models.ListKeywordLibsRequest,
    ) -> main_models.ListKeywordLibsResponse:
        runtime = RuntimeOptions()
        return await self.list_keyword_libs_with_options_async(request, runtime)

    def list_keywords_with_options(
        self,
        tmp_req: main_models.ListKeywordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKeywordsResponse:
        tmp_req.validate()
        request = main_models.ListKeywordsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.word):
            body['Word'] = request.word
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListKeywords',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKeywordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_keywords_with_options_async(
        self,
        tmp_req: main_models.ListKeywordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKeywordsResponse:
        tmp_req.validate()
        request = main_models.ListKeywordsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_shrink):
            body['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.word):
            body['Word'] = request.word
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListKeywords',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKeywordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_keywords(
        self,
        request: main_models.ListKeywordsRequest,
    ) -> main_models.ListKeywordsResponse:
        runtime = RuntimeOptions()
        return self.list_keywords_with_options(request, runtime)

    async def list_keywords_async(
        self,
        request: main_models.ListKeywordsRequest,
    ) -> main_models.ListKeywordsResponse:
        runtime = RuntimeOptions()
        return await self.list_keywords_with_options_async(request, runtime)

    def list_oss_check_result_with_options(
        self,
        tmp_req: main_models.ListOssCheckResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListOssCheckResultResponse:
        tmp_req.validate()
        request = main_models.ListOssCheckResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.finish_num):
            query['FinishNum'] = request.finish_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOssCheckResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOssCheckResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_oss_check_result_with_options_async(
        self,
        tmp_req: main_models.ListOssCheckResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListOssCheckResultResponse:
        tmp_req.validate()
        request = main_models.ListOssCheckResultShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.finish_num):
            query['FinishNum'] = request.finish_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListOssCheckResult',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOssCheckResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_oss_check_result(
        self,
        request: main_models.ListOssCheckResultRequest,
    ) -> main_models.ListOssCheckResultResponse:
        runtime = RuntimeOptions()
        return self.list_oss_check_result_with_options(request, runtime)

    async def list_oss_check_result_async(
        self,
        request: main_models.ListOssCheckResultRequest,
    ) -> main_models.ListOssCheckResultResponse:
        runtime = RuntimeOptions()
        return await self.list_oss_check_result_with_options_async(request, runtime)

    def list_service_configs_with_options(
        self,
        request: main_models.ListServiceConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.protection_type):
            query['ProtectionType'] = request.protection_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.use_status):
            query['UseStatus'] = request.use_status
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceConfigs',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceConfigsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_service_configs_with_options_async(
        self,
        request: main_models.ListServiceConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListServiceConfigsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.protection_type):
            query['ProtectionType'] = request.protection_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.use_status):
            query['UseStatus'] = request.use_status
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListServiceConfigs',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListServiceConfigsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_service_configs(
        self,
        request: main_models.ListServiceConfigsRequest,
    ) -> main_models.ListServiceConfigsResponse:
        runtime = RuntimeOptions()
        return self.list_service_configs_with_options(request, runtime)

    async def list_service_configs_async(
        self,
        request: main_models.ListServiceConfigsRequest,
    ) -> main_models.ListServiceConfigsResponse:
        runtime = RuntimeOptions()
        return await self.list_service_configs_with_options_async(request, runtime)

    def llm_stream_chat_with_sse(
        self,
        request: main_models.LlmStreamChatRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.LlmStreamChatResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.channel):
            body['Channel'] = request.channel
        if not DaraCore.is_null(request.messages):
            body['Messages'] = request.messages
        if not DaraCore.is_null(request.temperature):
            body['Temperature'] = request.temperature
        if not DaraCore.is_null(request.top_p):
            body['TopP'] = request.top_p
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LlmStreamChat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi(params, req, runtime)
        for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.LlmStreamChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def llm_stream_chat_with_sse_async(
        self,
        request: main_models.LlmStreamChatRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.LlmStreamChatResponse, None, None]:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.channel):
            body['Channel'] = request.channel
        if not DaraCore.is_null(request.messages):
            body['Messages'] = request.messages
        if not DaraCore.is_null(request.temperature):
            body['Temperature'] = request.temperature
        if not DaraCore.is_null(request.top_p):
            body['TopP'] = request.top_p
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LlmStreamChat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        sse_resp = self.call_sseapi_async(params, req, runtime)
        async for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = json.loads(resp.event.data)
                yield  DaraCore.from_map(
                    main_models.LlmStreamChatResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def llm_stream_chat_with_options(
        self,
        request: main_models.LlmStreamChatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LlmStreamChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.channel):
            body['Channel'] = request.channel
        if not DaraCore.is_null(request.messages):
            body['Messages'] = request.messages
        if not DaraCore.is_null(request.temperature):
            body['Temperature'] = request.temperature
        if not DaraCore.is_null(request.top_p):
            body['TopP'] = request.top_p
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LlmStreamChat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LlmStreamChatResponse(),
            self.call_api(params, req, runtime)
        )

    async def llm_stream_chat_with_options_async(
        self,
        request: main_models.LlmStreamChatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LlmStreamChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.channel):
            body['Channel'] = request.channel
        if not DaraCore.is_null(request.messages):
            body['Messages'] = request.messages
        if not DaraCore.is_null(request.temperature):
            body['Temperature'] = request.temperature
        if not DaraCore.is_null(request.top_p):
            body['TopP'] = request.top_p
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LlmStreamChat',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LlmStreamChatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def llm_stream_chat(
        self,
        request: main_models.LlmStreamChatRequest,
    ) -> main_models.LlmStreamChatResponse:
        runtime = RuntimeOptions()
        return self.llm_stream_chat_with_options(request, runtime)

    async def llm_stream_chat_async(
        self,
        request: main_models.LlmStreamChatRequest,
    ) -> main_models.LlmStreamChatResponse:
        runtime = RuntimeOptions()
        return await self.llm_stream_chat_with_options_async(request, runtime)

    def mark_oss_v2result_with_options(
        self,
        request: main_models.MarkOssV2ResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MarkOssV2ResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.freeze_type):
            query['FreezeType'] = request.freeze_type
        if not DaraCore.is_null(request.operation):
            query['Operation'] = request.operation
        if not DaraCore.is_null(request.request_ids):
            query['RequestIds'] = request.request_ids
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MarkOssV2Result',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MarkOssV2ResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def mark_oss_v2result_with_options_async(
        self,
        request: main_models.MarkOssV2ResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MarkOssV2ResultResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.freeze_type):
            query['FreezeType'] = request.freeze_type
        if not DaraCore.is_null(request.operation):
            query['Operation'] = request.operation
        if not DaraCore.is_null(request.request_ids):
            query['RequestIds'] = request.request_ids
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_name):
            query['TaskName'] = request.task_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MarkOssV2Result',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MarkOssV2ResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def mark_oss_v2result(
        self,
        request: main_models.MarkOssV2ResultRequest,
    ) -> main_models.MarkOssV2ResultResponse:
        runtime = RuntimeOptions()
        return self.mark_oss_v2result_with_options(request, runtime)

    async def mark_oss_v2result_async(
        self,
        request: main_models.MarkOssV2ResultRequest,
    ) -> main_models.MarkOssV2ResultResponse:
        runtime = RuntimeOptions()
        return await self.mark_oss_v2result_with_options_async(request, runtime)

    def modify_answer_lib_with_options(
        self,
        request: main_models.ModifyAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.lib_name):
            query['LibName'] = request.lib_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAnswerLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_answer_lib_with_options_async(
        self,
        request: main_models.ModifyAnswerLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAnswerLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.lib_name):
            query['LibName'] = request.lib_name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAnswerLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAnswerLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_answer_lib(
        self,
        request: main_models.ModifyAnswerLibRequest,
    ) -> main_models.ModifyAnswerLibResponse:
        runtime = RuntimeOptions()
        return self.modify_answer_lib_with_options(request, runtime)

    async def modify_answer_lib_async(
        self,
        request: main_models.ModifyAnswerLibRequest,
    ) -> main_models.ModifyAnswerLibResponse:
        runtime = RuntimeOptions()
        return await self.modify_answer_lib_with_options_async(request, runtime)

    def modify_app_agent_with_options(
        self,
        request: main_models.ModifyAppAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppAgentResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.agent_name):
            body['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.config):
            body['Config'] = request.config
        if not DaraCore.is_null(request.enable):
            body['Enable'] = request.enable
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppAgent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_app_agent_with_options_async(
        self,
        request: main_models.ModifyAppAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppAgentResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_id):
            body['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.agent_name):
            body['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.config):
            body['Config'] = request.config
        if not DaraCore.is_null(request.enable):
            body['Enable'] = request.enable
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppAgent',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_app_agent(
        self,
        request: main_models.ModifyAppAgentRequest,
    ) -> main_models.ModifyAppAgentResponse:
        runtime = RuntimeOptions()
        return self.modify_app_agent_with_options(request, runtime)

    async def modify_app_agent_async(
        self,
        request: main_models.ModifyAppAgentRequest,
    ) -> main_models.ModifyAppAgentResponse:
        runtime = RuntimeOptions()
        return await self.modify_app_agent_with_options_async(request, runtime)

    def modify_app_info_with_options(
        self,
        request: main_models.ModifyAppInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.custom_order_num):
            query['CustomOrderNum'] = request.custom_order_num
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_app_info_with_options_async(
        self,
        request: main_models.ModifyAppInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyAppInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.custom_order_num):
            query['CustomOrderNum'] = request.custom_order_num
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyAppInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyAppInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_app_info(
        self,
        request: main_models.ModifyAppInfoRequest,
    ) -> main_models.ModifyAppInfoResponse:
        runtime = RuntimeOptions()
        return self.modify_app_info_with_options(request, runtime)

    async def modify_app_info_async(
        self,
        request: main_models.ModifyAppInfoRequest,
    ) -> main_models.ModifyAppInfoResponse:
        runtime = RuntimeOptions()
        return await self.modify_app_info_with_options_async(request, runtime)

    def modify_callback_with_options(
        self,
        request: main_models.ModifyCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.crypt_type):
            body['CryptType'] = request.crypt_type
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        if not DaraCore.is_null(request.url):
            body['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyCallbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_callback_with_options_async(
        self,
        request: main_models.ModifyCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.crypt_type):
            body['CryptType'] = request.crypt_type
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.scope):
            body['Scope'] = request.scope
        if not DaraCore.is_null(request.url):
            body['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyCallbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_callback(
        self,
        request: main_models.ModifyCallbackRequest,
    ) -> main_models.ModifyCallbackResponse:
        runtime = RuntimeOptions()
        return self.modify_callback_with_options(request, runtime)

    async def modify_callback_async(
        self,
        request: main_models.ModifyCallbackRequest,
    ) -> main_models.ModifyCallbackResponse:
        runtime = RuntimeOptions()
        return await self.modify_callback_with_options_async(request, runtime)

    def modify_feature_config_with_options(
        self,
        request: main_models.ModifyFeatureConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyFeatureConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.config):
            body['Config'] = request.config
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.field):
            body['Field'] = request.field
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyFeatureConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyFeatureConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_feature_config_with_options_async(
        self,
        request: main_models.ModifyFeatureConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyFeatureConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.config):
            body['Config'] = request.config
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.field):
            body['Field'] = request.field
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            body['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyFeatureConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyFeatureConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_feature_config(
        self,
        request: main_models.ModifyFeatureConfigRequest,
    ) -> main_models.ModifyFeatureConfigResponse:
        runtime = RuntimeOptions()
        return self.modify_feature_config_with_options(request, runtime)

    async def modify_feature_config_async(
        self,
        request: main_models.ModifyFeatureConfigRequest,
    ) -> main_models.ModifyFeatureConfigResponse:
        runtime = RuntimeOptions()
        return await self.modify_feature_config_with_options_async(request, runtime)

    def modify_service_info_with_options(
        self,
        request: main_models.ModifyServiceInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyServiceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.service_desc):
            body['ServiceDesc'] = request.service_desc
        if not DaraCore.is_null(request.service_name):
            body['ServiceName'] = request.service_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyServiceInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyServiceInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_service_info_with_options_async(
        self,
        request: main_models.ModifyServiceInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyServiceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.service_desc):
            body['ServiceDesc'] = request.service_desc
        if not DaraCore.is_null(request.service_name):
            body['ServiceName'] = request.service_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ModifyServiceInfo',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyServiceInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_service_info(
        self,
        request: main_models.ModifyServiceInfoRequest,
    ) -> main_models.ModifyServiceInfoResponse:
        runtime = RuntimeOptions()
        return self.modify_service_info_with_options(request, runtime)

    async def modify_service_info_async(
        self,
        request: main_models.ModifyServiceInfoRequest,
    ) -> main_models.ModifyServiceInfoResponse:
        runtime = RuntimeOptions()
        return await self.modify_service_info_with_options_async(request, runtime)

    def oss_check_result_list_with_options(
        self,
        tmp_req: main_models.OssCheckResultListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OssCheckResultListResponse:
        tmp_req.validate()
        request = main_models.OssCheckResultListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.finish_num):
            query['FinishNum'] = request.finish_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'OssCheckResultList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OssCheckResultListResponse(),
            self.call_api(params, req, runtime)
        )

    async def oss_check_result_list_with_options_async(
        self,
        tmp_req: main_models.OssCheckResultListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OssCheckResultListResponse:
        tmp_req.validate()
        request = main_models.OssCheckResultListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.finish_num):
            query['FinishNum'] = request.finish_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.query):
            query['Query'] = request.query
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'OssCheckResultList',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OssCheckResultListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def oss_check_result_list(
        self,
        request: main_models.OssCheckResultListRequest,
    ) -> main_models.OssCheckResultListResponse:
        runtime = RuntimeOptions()
        return self.oss_check_result_list_with_options(request, runtime)

    async def oss_check_result_list_async(
        self,
        request: main_models.OssCheckResultListRequest,
    ) -> main_models.OssCheckResultListResponse:
        runtime = RuntimeOptions()
        return await self.oss_check_result_list_with_options_async(request, runtime)

    def publish_app_config_with_options(
        self,
        request: main_models.PublishAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PublishAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.enable):
            query['Enable'] = request.enable
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PublishAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PublishAppConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def publish_app_config_with_options_async(
        self,
        request: main_models.PublishAppConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PublishAppConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.agent_name):
            query['AgentName'] = request.agent_name
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.enable):
            query['Enable'] = request.enable
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PublishAppConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PublishAppConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def publish_app_config(
        self,
        request: main_models.PublishAppConfigRequest,
    ) -> main_models.PublishAppConfigResponse:
        runtime = RuntimeOptions()
        return self.publish_app_config_with_options(request, runtime)

    async def publish_app_config_async(
        self,
        request: main_models.PublishAppConfigRequest,
    ) -> main_models.PublishAppConfigResponse:
        runtime = RuntimeOptions()
        return await self.publish_app_config_with_options_async(request, runtime)

    def query_answer_sample_by_page_with_options(
        self,
        tmp_req: main_models.QueryAnswerSampleByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAnswerSampleByPageResponse:
        tmp_req.validate()
        request = main_models.QueryAnswerSampleByPageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.answer):
            query['Answer'] = request.answer
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAnswerSampleByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAnswerSampleByPageResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_answer_sample_by_page_with_options_async(
        self,
        tmp_req: main_models.QueryAnswerSampleByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryAnswerSampleByPageResponse:
        tmp_req.validate()
        request = main_models.QueryAnswerSampleByPageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sort):
            request.sort_shrink = Utils.array_to_string_with_specified_style(tmp_req.sort, 'Sort', 'json')
        query = {}
        if not DaraCore.is_null(request.answer):
            query['Answer'] = request.answer
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lib_id):
            query['LibId'] = request.lib_id
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.sort_shrink):
            query['Sort'] = request.sort_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryAnswerSampleByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryAnswerSampleByPageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_answer_sample_by_page(
        self,
        request: main_models.QueryAnswerSampleByPageRequest,
    ) -> main_models.QueryAnswerSampleByPageResponse:
        runtime = RuntimeOptions()
        return self.query_answer_sample_by_page_with_options(request, runtime)

    async def query_answer_sample_by_page_async(
        self,
        request: main_models.QueryAnswerSampleByPageRequest,
    ) -> main_models.QueryAnswerSampleByPageResponse:
        runtime = RuntimeOptions()
        return await self.query_answer_sample_by_page_with_options_async(request, runtime)

    def query_callback_with_options(
        self,
        request: main_models.QueryCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.check_for_oss):
            body['CheckForOss'] = request.check_for_oss
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryCallbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_callback_with_options_async(
        self,
        request: main_models.QueryCallbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryCallbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.check_for_oss):
            body['CheckForOss'] = request.check_for_oss
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryCallback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryCallbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_callback(
        self,
        request: main_models.QueryCallbackRequest,
    ) -> main_models.QueryCallbackResponse:
        runtime = RuntimeOptions()
        return self.query_callback_with_options(request, runtime)

    async def query_callback_async(
        self,
        request: main_models.QueryCallbackRequest,
    ) -> main_models.QueryCallbackResponse:
        runtime = RuntimeOptions()
        return await self.query_callback_with_options_async(request, runtime)

    def query_callback_by_page_with_options(
        self,
        request: main_models.QueryCallbackByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryCallbackByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryCallbackByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryCallbackByPageResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_callback_by_page_with_options_async(
        self,
        request: main_models.QueryCallbackByPageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryCallbackByPageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.current_page):
            body['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryCallbackByPage',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryCallbackByPageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_callback_by_page(
        self,
        request: main_models.QueryCallbackByPageRequest,
    ) -> main_models.QueryCallbackByPageResponse:
        runtime = RuntimeOptions()
        return self.query_callback_by_page_with_options(request, runtime)

    async def query_callback_by_page_async(
        self,
        request: main_models.QueryCallbackByPageRequest,
    ) -> main_models.QueryCallbackByPageResponse:
        runtime = RuntimeOptions()
        return await self.query_callback_by_page_with_options_async(request, runtime)

    def query_label_config_with_options(
        self,
        request: main_models.QueryLabelConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryLabelConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryLabelConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryLabelConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_label_config_with_options_async(
        self,
        request: main_models.QueryLabelConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryLabelConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.classify):
            query['Classify'] = request.classify
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryLabelConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryLabelConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_label_config(
        self,
        request: main_models.QueryLabelConfigRequest,
    ) -> main_models.QueryLabelConfigResponse:
        runtime = RuntimeOptions()
        return self.query_label_config_with_options(request, runtime)

    async def query_label_config_async(
        self,
        request: main_models.QueryLabelConfigRequest,
    ) -> main_models.QueryLabelConfigResponse:
        runtime = RuntimeOptions()
        return await self.query_label_config_with_options_async(request, runtime)

    def recover_app_config_history_with_options(
        self,
        request: main_models.RecoverAppConfigHistoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RecoverAppConfigHistoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RecoverAppConfigHistory',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RecoverAppConfigHistoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def recover_app_config_history_with_options_async(
        self,
        request: main_models.RecoverAppConfigHistoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RecoverAppConfigHistoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RecoverAppConfigHistory',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RecoverAppConfigHistoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def recover_app_config_history(
        self,
        request: main_models.RecoverAppConfigHistoryRequest,
    ) -> main_models.RecoverAppConfigHistoryResponse:
        runtime = RuntimeOptions()
        return self.recover_app_config_history_with_options(request, runtime)

    async def recover_app_config_history_async(
        self,
        request: main_models.RecoverAppConfigHistoryRequest,
    ) -> main_models.RecoverAppConfigHistoryResponse:
        runtime = RuntimeOptions()
        return await self.recover_app_config_history_with_options_async(request, runtime)

    def stop_online_test_with_options(
        self,
        request: main_models.StopOnlineTestRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopOnlineTestResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopOnlineTest',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopOnlineTestResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_online_test_with_options_async(
        self,
        request: main_models.StopOnlineTestRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopOnlineTestResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopOnlineTest',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopOnlineTestResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_online_test(
        self,
        request: main_models.StopOnlineTestRequest,
    ) -> main_models.StopOnlineTestResponse:
        runtime = RuntimeOptions()
        return self.stop_online_test_with_options(request, runtime)

    async def stop_online_test_async(
        self,
        request: main_models.StopOnlineTestRequest,
    ) -> main_models.StopOnlineTestResponse:
        runtime = RuntimeOptions()
        return await self.stop_online_test_with_options_async(request, runtime)

    def update_ai_app_scan_status_with_options(
        self,
        request: main_models.UpdateAiAppScanStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAiAppScanStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_ids):
            query['AppIds'] = request.app_ids
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAiAppScanStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAiAppScanStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_ai_app_scan_status_with_options_async(
        self,
        request: main_models.UpdateAiAppScanStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAiAppScanStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_ids):
            query['AppIds'] = request.app_ids
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAiAppScanStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAiAppScanStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_ai_app_scan_status(
        self,
        request: main_models.UpdateAiAppScanStatusRequest,
    ) -> main_models.UpdateAiAppScanStatusResponse:
        runtime = RuntimeOptions()
        return self.update_ai_app_scan_status_with_options(request, runtime)

    async def update_ai_app_scan_status_async(
        self,
        request: main_models.UpdateAiAppScanStatusRequest,
    ) -> main_models.UpdateAiAppScanStatusResponse:
        runtime = RuntimeOptions()
        return await self.update_ai_app_scan_status_with_options_async(request, runtime)

    def update_backup_config_with_options(
        self,
        request: main_models.UpdateBackupConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateBackupConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_config):
            query['BackupConfig'] = request.backup_config
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateBackupConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateBackupConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_backup_config_with_options_async(
        self,
        request: main_models.UpdateBackupConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateBackupConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_config):
            query['BackupConfig'] = request.backup_config
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateBackupConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateBackupConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_backup_config(
        self,
        request: main_models.UpdateBackupConfigRequest,
    ) -> main_models.UpdateBackupConfigResponse:
        runtime = RuntimeOptions()
        return self.update_backup_config_with_options(request, runtime)

    async def update_backup_config_async(
        self,
        request: main_models.UpdateBackupConfigRequest,
    ) -> main_models.UpdateBackupConfigResponse:
        runtime = RuntimeOptions()
        return await self.update_backup_config_with_options_async(request, runtime)

    def update_event_status_with_options(
        self,
        tmp_req: main_models.UpdateEventStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEventStatusResponse:
        tmp_req.validate()
        request = main_models.UpdateEventStatusShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.event_ids):
            request.event_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.event_ids, 'EventIds', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.event_ids_shrink):
            query['EventIds'] = request.event_ids_shrink
        if not DaraCore.is_null(request.operation_code):
            query['OperationCode'] = request.operation_code
        if not DaraCore.is_null(request.operation_params):
            query['OperationParams'] = request.operation_params
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEventStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEventStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_event_status_with_options_async(
        self,
        tmp_req: main_models.UpdateEventStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateEventStatusResponse:
        tmp_req.validate()
        request = main_models.UpdateEventStatusShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.event_ids):
            request.event_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.event_ids, 'EventIds', 'json')
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.event_ids_shrink):
            query['EventIds'] = request.event_ids_shrink
        if not DaraCore.is_null(request.operation_code):
            query['OperationCode'] = request.operation_code
        if not DaraCore.is_null(request.operation_params):
            query['OperationParams'] = request.operation_params
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateEventStatus',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateEventStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_event_status(
        self,
        request: main_models.UpdateEventStatusRequest,
    ) -> main_models.UpdateEventStatusResponse:
        runtime = RuntimeOptions()
        return self.update_event_status_with_options(request, runtime)

    async def update_event_status_async(
        self,
        request: main_models.UpdateEventStatusRequest,
    ) -> main_models.UpdateEventStatusResponse:
        runtime = RuntimeOptions()
        return await self.update_event_status_with_options_async(request, runtime)

    def update_image_lib_with_options(
        self,
        request: main_models.UpdateImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.comment):
            body['Comment'] = request.comment
        if not DaraCore.is_null(request.free_inspection):
            body['FreeInspection'] = request.free_inspection
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_image_lib_with_options_async(
        self,
        request: main_models.UpdateImageLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.comment):
            body['Comment'] = request.comment
        if not DaraCore.is_null(request.free_inspection):
            body['FreeInspection'] = request.free_inspection
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImageLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_image_lib(
        self,
        request: main_models.UpdateImageLibRequest,
    ) -> main_models.UpdateImageLibResponse:
        runtime = RuntimeOptions()
        return self.update_image_lib_with_options(request, runtime)

    async def update_image_lib_async(
        self,
        request: main_models.UpdateImageLibRequest,
    ) -> main_models.UpdateImageLibResponse:
        runtime = RuntimeOptions()
        return await self.update_image_lib_with_options_async(request, runtime)

    def update_image_lib_free_inspection_with_options(
        self,
        tmp_req: main_models.UpdateImageLibFreeInspectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageLibFreeInspectionResponse:
        tmp_req.validate()
        request = main_models.UpdateImageLibFreeInspectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config):
            request.config_shrink = Utils.array_to_string_with_specified_style(tmp_req.config, 'Config', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.config_shrink):
            body['Config'] = request.config_shrink
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImageLibFreeInspection',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageLibFreeInspectionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_image_lib_free_inspection_with_options_async(
        self,
        tmp_req: main_models.UpdateImageLibFreeInspectionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateImageLibFreeInspectionResponse:
        tmp_req.validate()
        request = main_models.UpdateImageLibFreeInspectionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.config):
            request.config_shrink = Utils.array_to_string_with_specified_style(tmp_req.config, 'Config', 'json')
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.config_shrink):
            body['Config'] = request.config_shrink
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateImageLibFreeInspection',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateImageLibFreeInspectionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_image_lib_free_inspection(
        self,
        request: main_models.UpdateImageLibFreeInspectionRequest,
    ) -> main_models.UpdateImageLibFreeInspectionResponse:
        runtime = RuntimeOptions()
        return self.update_image_lib_free_inspection_with_options(request, runtime)

    async def update_image_lib_free_inspection_async(
        self,
        request: main_models.UpdateImageLibFreeInspectionRequest,
    ) -> main_models.UpdateImageLibFreeInspectionResponse:
        runtime = RuntimeOptions()
        return await self.update_image_lib_free_inspection_with_options_async(request, runtime)

    def update_keyword_lib_with_options(
        self,
        request: main_models.UpdateKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.distance_enabled):
            query['DistanceEnabled'] = request.distance_enabled
        if not DaraCore.is_null(request.distance_value):
            query['DistanceValue'] = request.distance_value
        if not DaraCore.is_null(request.match_mode):
            query['MatchMode'] = request.match_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateKeywordLibResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_keyword_lib_with_options_async(
        self,
        request: main_models.UpdateKeywordLibRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateKeywordLibResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.distance_enabled):
            query['DistanceEnabled'] = request.distance_enabled
        if not DaraCore.is_null(request.distance_value):
            query['DistanceValue'] = request.distance_value
        if not DaraCore.is_null(request.match_mode):
            query['MatchMode'] = request.match_mode
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_code):
            query['TenantCode'] = request.tenant_code
        body = {}
        if not DaraCore.is_null(request.lib_id):
            body['LibId'] = request.lib_id
        if not DaraCore.is_null(request.lib_name):
            body['LibName'] = request.lib_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateKeywordLib',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateKeywordLibResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_keyword_lib(
        self,
        request: main_models.UpdateKeywordLibRequest,
    ) -> main_models.UpdateKeywordLibResponse:
        runtime = RuntimeOptions()
        return self.update_keyword_lib_with_options(request, runtime)

    async def update_keyword_lib_async(
        self,
        request: main_models.UpdateKeywordLibRequest,
    ) -> main_models.UpdateKeywordLibResponse:
        runtime = RuntimeOptions()
        return await self.update_keyword_lib_with_options_async(request, runtime)

    def update_meta_log_with_options(
        self,
        request: main_models.UpdateMetaLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMetaLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.delivery_region):
            query['DeliveryRegion'] = request.delivery_region
        if not DaraCore.is_null(request.storage):
            query['Storage'] = request.storage
        if not DaraCore.is_null(request.ttl):
            query['Ttl'] = request.ttl
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMetaLog',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMetaLogResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_meta_log_with_options_async(
        self,
        request: main_models.UpdateMetaLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMetaLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.commodity_code):
            query['CommodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.delivery_region):
            query['DeliveryRegion'] = request.delivery_region
        if not DaraCore.is_null(request.storage):
            query['Storage'] = request.storage
        if not DaraCore.is_null(request.ttl):
            query['Ttl'] = request.ttl
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMetaLog',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMetaLogResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_meta_log(
        self,
        request: main_models.UpdateMetaLogRequest,
    ) -> main_models.UpdateMetaLogResponse:
        runtime = RuntimeOptions()
        return self.update_meta_log_with_options(request, runtime)

    async def update_meta_log_async(
        self,
        request: main_models.UpdateMetaLogRequest,
    ) -> main_models.UpdateMetaLogResponse:
        runtime = RuntimeOptions()
        return await self.update_meta_log_with_options_async(request, runtime)

    def update_oss_check_results_batch_feedback_with_options(
        self,
        request: main_models.UpdateOssCheckResultsBatchFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsBatchFeedbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.feedback):
            query['Feedback'] = request.feedback
        if not DaraCore.is_null(request.items):
            query['Items'] = request.items
        if not DaraCore.is_null(request.parent_task_id):
            query['ParentTaskId'] = request.parent_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsBatchFeedback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsBatchFeedbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_oss_check_results_batch_feedback_with_options_async(
        self,
        request: main_models.UpdateOssCheckResultsBatchFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsBatchFeedbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.feedback):
            query['Feedback'] = request.feedback
        if not DaraCore.is_null(request.items):
            query['Items'] = request.items
        if not DaraCore.is_null(request.parent_task_id):
            query['ParentTaskId'] = request.parent_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsBatchFeedback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsBatchFeedbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_oss_check_results_batch_feedback(
        self,
        request: main_models.UpdateOssCheckResultsBatchFeedbackRequest,
    ) -> main_models.UpdateOssCheckResultsBatchFeedbackResponse:
        runtime = RuntimeOptions()
        return self.update_oss_check_results_batch_feedback_with_options(request, runtime)

    async def update_oss_check_results_batch_feedback_async(
        self,
        request: main_models.UpdateOssCheckResultsBatchFeedbackRequest,
    ) -> main_models.UpdateOssCheckResultsBatchFeedbackResponse:
        runtime = RuntimeOptions()
        return await self.update_oss_check_results_batch_feedback_with_options_async(request, runtime)

    def update_oss_check_results_feed_back_with_options(
        self,
        request: main_models.UpdateOssCheckResultsFeedBackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsFeedBackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.feedback):
            query['Feedback'] = request.feedback
        if not DaraCore.is_null(request.query_request_id):
            query['QueryRequestId'] = request.query_request_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsFeedBack',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsFeedBackResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_oss_check_results_feed_back_with_options_async(
        self,
        request: main_models.UpdateOssCheckResultsFeedBackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsFeedBackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.feedback):
            query['Feedback'] = request.feedback
        if not DaraCore.is_null(request.query_request_id):
            query['QueryRequestId'] = request.query_request_id
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.service_code):
            query['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsFeedBack',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsFeedBackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_oss_check_results_feed_back(
        self,
        request: main_models.UpdateOssCheckResultsFeedBackRequest,
    ) -> main_models.UpdateOssCheckResultsFeedBackResponse:
        runtime = RuntimeOptions()
        return self.update_oss_check_results_feed_back_with_options(request, runtime)

    async def update_oss_check_results_feed_back_async(
        self,
        request: main_models.UpdateOssCheckResultsFeedBackRequest,
    ) -> main_models.UpdateOssCheckResultsFeedBackResponse:
        runtime = RuntimeOptions()
        return await self.update_oss_check_results_feed_back_with_options_async(request, runtime)

    def update_oss_check_results_freeze_with_options(
        self,
        request: main_models.UpdateOssCheckResultsFreezeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsFreezeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.freeze_items):
            query['FreezeItems'] = request.freeze_items
        if not DaraCore.is_null(request.freeze_restore_path):
            query['FreezeRestorePath'] = request.freeze_restore_path
        if not DaraCore.is_null(request.freeze_type):
            query['FreezeType'] = request.freeze_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsFreeze',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsFreezeResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_oss_check_results_freeze_with_options_async(
        self,
        request: main_models.UpdateOssCheckResultsFreezeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsFreezeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.freeze_items):
            query['FreezeItems'] = request.freeze_items
        if not DaraCore.is_null(request.freeze_restore_path):
            query['FreezeRestorePath'] = request.freeze_restore_path
        if not DaraCore.is_null(request.freeze_type):
            query['FreezeType'] = request.freeze_type
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsFreeze',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsFreezeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_oss_check_results_freeze(
        self,
        request: main_models.UpdateOssCheckResultsFreezeRequest,
    ) -> main_models.UpdateOssCheckResultsFreezeResponse:
        runtime = RuntimeOptions()
        return self.update_oss_check_results_freeze_with_options(request, runtime)

    async def update_oss_check_results_freeze_async(
        self,
        request: main_models.UpdateOssCheckResultsFreezeRequest,
    ) -> main_models.UpdateOssCheckResultsFreezeResponse:
        runtime = RuntimeOptions()
        return await self.update_oss_check_results_freeze_with_options_async(request, runtime)

    def update_oss_check_results_unfreeze_with_options(
        self,
        request: main_models.UpdateOssCheckResultsUnfreezeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsUnfreezeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.freeze_items):
            query['FreezeItems'] = request.freeze_items
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsUnfreeze',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsUnfreezeResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_oss_check_results_unfreeze_with_options_async(
        self,
        request: main_models.UpdateOssCheckResultsUnfreezeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOssCheckResultsUnfreezeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.freeze_items):
            query['FreezeItems'] = request.freeze_items
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateOssCheckResultsUnfreeze',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOssCheckResultsUnfreezeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_oss_check_results_unfreeze(
        self,
        request: main_models.UpdateOssCheckResultsUnfreezeRequest,
    ) -> main_models.UpdateOssCheckResultsUnfreezeResponse:
        runtime = RuntimeOptions()
        return self.update_oss_check_results_unfreeze_with_options(request, runtime)

    async def update_oss_check_results_unfreeze_async(
        self,
        request: main_models.UpdateOssCheckResultsUnfreezeRequest,
    ) -> main_models.UpdateOssCheckResultsUnfreezeResponse:
        runtime = RuntimeOptions()
        return await self.update_oss_check_results_unfreeze_with_options_async(request, runtime)

    def update_scan_result_feedback_with_options(
        self,
        request: main_models.UpdateScanResultFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateScanResultFeedbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.feedback):
            body['Feedback'] = request.feedback
        if not DaraCore.is_null(request.labels):
            body['Labels'] = request.labels
        if not DaraCore.is_null(request.query_request_id):
            body['QueryRequestId'] = request.query_request_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.risk_level):
            body['RiskLevel'] = request.risk_level
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateScanResultFeedback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateScanResultFeedbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_scan_result_feedback_with_options_async(
        self,
        request: main_models.UpdateScanResultFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateScanResultFeedbackResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.feedback):
            body['Feedback'] = request.feedback
        if not DaraCore.is_null(request.labels):
            body['Labels'] = request.labels
        if not DaraCore.is_null(request.query_request_id):
            body['QueryRequestId'] = request.query_request_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.risk_level):
            body['RiskLevel'] = request.risk_level
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateScanResultFeedback',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateScanResultFeedbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_scan_result_feedback(
        self,
        request: main_models.UpdateScanResultFeedbackRequest,
    ) -> main_models.UpdateScanResultFeedbackResponse:
        runtime = RuntimeOptions()
        return self.update_scan_result_feedback_with_options(request, runtime)

    async def update_scan_result_feedback_async(
        self,
        request: main_models.UpdateScanResultFeedbackRequest,
    ) -> main_models.UpdateScanResultFeedbackResponse:
        runtime = RuntimeOptions()
        return await self.update_scan_result_feedback_with_options_async(request, runtime)

    def update_service_config_with_options(
        self,
        request: main_models.UpdateServiceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateServiceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.dry_run):
            body['DryRun'] = request.dry_run
        if not DaraCore.is_null(request.file_config):
            body['FileConfig'] = request.file_config
        if not DaraCore.is_null(request.keyword_filter_libs):
            body['KeywordFilterLibs'] = request.keyword_filter_libs
        if not DaraCore.is_null(request.keyword_hit_libs):
            body['KeywordHitLibs'] = request.keyword_hit_libs
        if not DaraCore.is_null(request.keyword_lib_process_conf):
            body['KeywordLibProcessConf'] = request.keyword_lib_process_conf
        if not DaraCore.is_null(request.manual_machine_config):
            body['ManualMachineConfig'] = request.manual_machine_config
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scene):
            body['Scene'] = request.scene
        if not DaraCore.is_null(request.scene_config):
            body['SceneConfig'] = request.scene_config
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.service_config):
            body['ServiceConfig'] = request.service_config
        if not DaraCore.is_null(request.video_config):
            body['VideoConfig'] = request.video_config
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateServiceConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateServiceConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_service_config_with_options_async(
        self,
        request: main_models.UpdateServiceConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateServiceConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.dry_run):
            body['DryRun'] = request.dry_run
        if not DaraCore.is_null(request.file_config):
            body['FileConfig'] = request.file_config
        if not DaraCore.is_null(request.keyword_filter_libs):
            body['KeywordFilterLibs'] = request.keyword_filter_libs
        if not DaraCore.is_null(request.keyword_hit_libs):
            body['KeywordHitLibs'] = request.keyword_hit_libs
        if not DaraCore.is_null(request.keyword_lib_process_conf):
            body['KeywordLibProcessConf'] = request.keyword_lib_process_conf
        if not DaraCore.is_null(request.manual_machine_config):
            body['ManualMachineConfig'] = request.manual_machine_config
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.scene):
            body['Scene'] = request.scene
        if not DaraCore.is_null(request.scene_config):
            body['SceneConfig'] = request.scene_config
        if not DaraCore.is_null(request.service_code):
            body['ServiceCode'] = request.service_code
        if not DaraCore.is_null(request.service_config):
            body['ServiceConfig'] = request.service_config
        if not DaraCore.is_null(request.video_config):
            body['VideoConfig'] = request.video_config
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateServiceConfig',
            version = '2022-09-26',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateServiceConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_service_config(
        self,
        request: main_models.UpdateServiceConfigRequest,
    ) -> main_models.UpdateServiceConfigResponse:
        runtime = RuntimeOptions()
        return self.update_service_config_with_options(request, runtime)

    async def update_service_config_async(
        self,
        request: main_models.UpdateServiceConfigRequest,
    ) -> main_models.UpdateServiceConfigResponse:
        runtime = RuntimeOptions()
        return await self.update_service_config_with_options_async(request, runtime)
