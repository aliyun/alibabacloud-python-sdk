# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_maxcompute20220104 import models as main_models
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
        self._product_id = 'MaxCompute'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'ap-northeast-1': 'maxcompute.aliyuncs.com',
            'ap-northeast-2-pop': 'maxcompute.aliyuncs.com',
            'ap-south-1': 'maxcompute.aliyuncs.com',
            'ap-southeast-1': 'maxcompute.aliyuncs.com',
            'ap-southeast-2': 'maxcompute.aliyuncs.com',
            'ap-southeast-3': 'maxcompute.aliyuncs.com',
            'ap-southeast-5': 'maxcompute.aliyuncs.com',
            'cn-beijing': 'maxcompute.aliyuncs.com',
            'cn-beijing-finance-1': 'maxcompute.aliyuncs.com',
            'cn-beijing-finance-pop': 'maxcompute.aliyuncs.com',
            'cn-beijing-gov-1': 'maxcompute.aliyuncs.com',
            'cn-beijing-nu16-b01': 'maxcompute.aliyuncs.com',
            'cn-chengdu': 'maxcompute.aliyuncs.com',
            'cn-edge-1': 'maxcompute.aliyuncs.com',
            'cn-fujian': 'maxcompute.aliyuncs.com',
            'cn-haidian-cm12-c01': 'maxcompute.aliyuncs.com',
            'cn-hangzhou': 'maxcompute.aliyuncs.com',
            'cn-hangzhou-bj-b01': 'maxcompute.aliyuncs.com',
            'cn-hangzhou-finance': 'maxcompute.aliyuncs.com',
            'cn-hangzhou-internal-prod-1': 'maxcompute.aliyuncs.com',
            'cn-hangzhou-internal-test-1': 'maxcompute.aliyuncs.com',
            'cn-hangzhou-internal-test-2': 'maxcompute.aliyuncs.com',
            'cn-hangzhou-internal-test-3': 'maxcompute.aliyuncs.com',
            'cn-hangzhou-test-306': 'maxcompute.aliyuncs.com',
            'cn-hongkong': 'maxcompute.aliyuncs.com',
            'cn-hongkong-finance-pop': 'maxcompute.aliyuncs.com',
            'cn-huhehaote': 'maxcompute.aliyuncs.com',
            'cn-north-2-gov-1': 'maxcompute.aliyuncs.com',
            'cn-qingdao': 'maxcompute.aliyuncs.com',
            'cn-qingdao-nebula': 'maxcompute.aliyuncs.com',
            'cn-shanghai': 'maxcompute.aliyuncs.com',
            'cn-shanghai-et15-b01': 'maxcompute.aliyuncs.com',
            'cn-shanghai-et2-b01': 'maxcompute.aliyuncs.com',
            'cn-shanghai-finance-1': 'maxcompute.aliyuncs.com',
            'cn-shanghai-inner': 'maxcompute.aliyuncs.com',
            'cn-shanghai-internal-test-1': 'maxcompute.aliyuncs.com',
            'cn-shenzhen': 'maxcompute.aliyuncs.com',
            'cn-shenzhen-finance-1': 'maxcompute.aliyuncs.com',
            'cn-shenzhen-inner': 'maxcompute.aliyuncs.com',
            'cn-shenzhen-st4-d01': 'maxcompute.aliyuncs.com',
            'cn-shenzhen-su18-b01': 'maxcompute.aliyuncs.com',
            'cn-wuhan': 'maxcompute.aliyuncs.com',
            'cn-yushanfang': 'maxcompute.aliyuncs.com',
            'cn-zhangbei-na61-b01': 'maxcompute.aliyuncs.com',
            'cn-zhangjiakou': 'maxcompute.aliyuncs.com',
            'cn-zhangjiakou-na62-a01': 'maxcompute.aliyuncs.com',
            'cn-zhengzhou-nebula-1': 'maxcompute.aliyuncs.com',
            'eu-central-1': 'maxcompute.aliyuncs.com',
            'eu-west-1': 'maxcompute.aliyuncs.com',
            'eu-west-1-oxs': 'maxcompute.aliyuncs.com',
            'me-east-1': 'maxcompute.aliyuncs.com',
            'rus-west-1-pop': 'maxcompute.aliyuncs.com',
            'us-east-1': 'maxcompute.aliyuncs.com',
            'us-west-1': 'maxcompute.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('maxcompute', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_image_with_options(
        self,
        request: main_models.AddImageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'AddImage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_image_with_options_async(
        self,
        request: main_models.AddImageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'AddImage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_image(
        self,
        request: main_models.AddImageRequest,
    ) -> main_models.AddImageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_image_with_options(request, headers, runtime)

    async def add_image_async(
        self,
        request: main_models.AddImageRequest,
    ) -> main_models.AddImageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_image_with_options_async(request, headers, runtime)

    def add_my_focus_resource_with_options(
        self,
        request: main_models.AddMyFocusResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddMyFocusResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.res_ext):
            body['resExt'] = request.res_ext
        if not DaraCore.is_null(request.res_name):
            body['resName'] = request.res_name
        if not DaraCore.is_null(request.res_type):
            body['resType'] = request.res_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddMyFocusResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/myFocusResource',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddMyFocusResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_my_focus_resource_with_options_async(
        self,
        request: main_models.AddMyFocusResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddMyFocusResourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.res_ext):
            body['resExt'] = request.res_ext
        if not DaraCore.is_null(request.res_name):
            body['resName'] = request.res_name
        if not DaraCore.is_null(request.res_type):
            body['resType'] = request.res_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddMyFocusResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/myFocusResource',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddMyFocusResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_my_focus_resource(
        self,
        request: main_models.AddMyFocusResourceRequest,
    ) -> main_models.AddMyFocusResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_my_focus_resource_with_options(request, headers, runtime)

    async def add_my_focus_resource_async(
        self,
        request: main_models.AddMyFocusResourceRequest,
    ) -> main_models.AddMyFocusResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_my_focus_resource_with_options_async(request, headers, runtime)

    def add_tenant_users_with_options(
        self,
        request: main_models.AddTenantUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddTenantUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'AddTenantUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/users',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddTenantUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_tenant_users_with_options_async(
        self,
        request: main_models.AddTenantUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddTenantUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'AddTenantUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/users',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddTenantUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_tenant_users(
        self,
        request: main_models.AddTenantUsersRequest,
    ) -> main_models.AddTenantUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_tenant_users_with_options(request, headers, runtime)

    async def add_tenant_users_async(
        self,
        request: main_models.AddTenantUsersRequest,
    ) -> main_models.AddTenantUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_tenant_users_with_options_async(request, headers, runtime)

    def apply_auto_cluster_with_options(
        self,
        project: str,
        table: str,
        request: main_models.ApplyAutoClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ApplyAutoClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ApplyAutoCluster',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApplyAutoClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def apply_auto_cluster_with_options_async(
        self,
        project: str,
        table: str,
        request: main_models.ApplyAutoClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ApplyAutoClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ApplyAutoCluster',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApplyAutoClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def apply_auto_cluster(
        self,
        project: str,
        table: str,
        request: main_models.ApplyAutoClusterRequest,
    ) -> main_models.ApplyAutoClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.apply_auto_cluster_with_options(project, table, request, headers, runtime)

    async def apply_auto_cluster_async(
        self,
        project: str,
        table: str,
        request: main_models.ApplyAutoClusterRequest,
    ) -> main_models.ApplyAutoClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.apply_auto_cluster_with_options_async(project, table, request, headers, runtime)

    def apply_compute_quota_plan_with_options(
        self,
        nickname: str,
        plan_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ApplyComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ApplyComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan/{DaraURL.percent_encode(plan_name)}/apply',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApplyComputeQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def apply_compute_quota_plan_with_options_async(
        self,
        nickname: str,
        plan_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ApplyComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ApplyComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan/{DaraURL.percent_encode(plan_name)}/apply',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ApplyComputeQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def apply_compute_quota_plan(
        self,
        nickname: str,
        plan_name: str,
    ) -> main_models.ApplyComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.apply_compute_quota_plan_with_options(nickname, plan_name, headers, runtime)

    async def apply_compute_quota_plan_async(
        self,
        nickname: str,
        plan_name: str,
    ) -> main_models.ApplyComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.apply_compute_quota_plan_with_options_async(nickname, plan_name, headers, runtime)

    def cancel_agent_chat_with_options(
        self,
        request: main_models.CancelAgentChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelAgentChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_type):
            body['agentType'] = request.agent_type
        if not DaraCore.is_null(request.conversation_id):
            body['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.expected_turn_id):
            body['expectedTurnId'] = request.expected_turn_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelAgentChat',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/cancel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelAgentChatResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_agent_chat_with_options_async(
        self,
        request: main_models.CancelAgentChatRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelAgentChatResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.agent_type):
            body['agentType'] = request.agent_type
        if not DaraCore.is_null(request.conversation_id):
            body['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.expected_turn_id):
            body['expectedTurnId'] = request.expected_turn_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelAgentChat',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/cancel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelAgentChatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_agent_chat(
        self,
        request: main_models.CancelAgentChatRequest,
    ) -> main_models.CancelAgentChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.cancel_agent_chat_with_options(request, headers, runtime)

    async def cancel_agent_chat_async(
        self,
        request: main_models.CancelAgentChatRequest,
    ) -> main_models.CancelAgentChatResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.cancel_agent_chat_with_options_async(request, headers, runtime)

    def chat_sse_with_sse(
        self,
        request: main_models.ChatSseRequest,
        headers: main_models.ChatSseHeaders,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.ChatSseResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['agentType'] = request.agent_type
        if not DaraCore.is_null(request.analysis_mode):
            query['analysisMode'] = request.analysis_mode
        if not DaraCore.is_null(request.analysis_run_id):
            query['analysisRunId'] = request.analysis_run_id
        if not DaraCore.is_null(request.chat_id):
            query['chatId'] = request.chat_id
        if not DaraCore.is_null(request.command_id):
            query['commandId'] = request.command_id
        if not DaraCore.is_null(request.dashboard_context):
            query['dashboardContext'] = request.dashboard_context
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.project_schema_model):
            query['projectSchemaModel'] = request.project_schema_model
        if not DaraCore.is_null(request.prompt):
            query['prompt'] = request.prompt
        if not DaraCore.is_null(request.report_on_completion):
            query['reportOnCompletion'] = request.report_on_completion
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.semantic_pack_id):
            query['semanticPackId'] = request.semantic_pack_id
        if not DaraCore.is_null(request.source):
            query['source'] = request.source
        if not DaraCore.is_null(request.workflow_request):
            query['workflowRequest'] = request.workflow_request
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.ak_proven):
            real_headers['AkProven'] = str(headers.ak_proven)
        if not DaraCore.is_null(headers.x_acs_accept_language):
            real_headers['x-acs-accept-language'] = str(headers.x_acs_accept_language)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatSse',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/sse',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        sse_resp = self.call_sseapi(params, req, runtime)
        for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = resp.event.data
                yield  DaraCore.from_map(
                    main_models.ChatSseResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def chat_sse_with_sse_async(
        self,
        request: main_models.ChatSseRequest,
        headers: main_models.ChatSseHeaders,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.ChatSseResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['agentType'] = request.agent_type
        if not DaraCore.is_null(request.analysis_mode):
            query['analysisMode'] = request.analysis_mode
        if not DaraCore.is_null(request.analysis_run_id):
            query['analysisRunId'] = request.analysis_run_id
        if not DaraCore.is_null(request.chat_id):
            query['chatId'] = request.chat_id
        if not DaraCore.is_null(request.command_id):
            query['commandId'] = request.command_id
        if not DaraCore.is_null(request.dashboard_context):
            query['dashboardContext'] = request.dashboard_context
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.project_schema_model):
            query['projectSchemaModel'] = request.project_schema_model
        if not DaraCore.is_null(request.prompt):
            query['prompt'] = request.prompt
        if not DaraCore.is_null(request.report_on_completion):
            query['reportOnCompletion'] = request.report_on_completion
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.semantic_pack_id):
            query['semanticPackId'] = request.semantic_pack_id
        if not DaraCore.is_null(request.source):
            query['source'] = request.source
        if not DaraCore.is_null(request.workflow_request):
            query['workflowRequest'] = request.workflow_request
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.ak_proven):
            real_headers['AkProven'] = str(headers.ak_proven)
        if not DaraCore.is_null(headers.x_acs_accept_language):
            real_headers['x-acs-accept-language'] = str(headers.x_acs_accept_language)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatSse',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/sse',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        sse_resp = self.call_sseapi_async(params, req, runtime)
        async for resp in sse_resp:
            if not DaraCore.is_null(resp.event) and not DaraCore.is_null(resp.event.data):
                data = resp.event.data
                yield  DaraCore.from_map(
                    main_models.ChatSseResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def chat_sse_with_options(
        self,
        request: main_models.ChatSseRequest,
        headers: main_models.ChatSseHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.ChatSseResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['agentType'] = request.agent_type
        if not DaraCore.is_null(request.analysis_mode):
            query['analysisMode'] = request.analysis_mode
        if not DaraCore.is_null(request.analysis_run_id):
            query['analysisRunId'] = request.analysis_run_id
        if not DaraCore.is_null(request.chat_id):
            query['chatId'] = request.chat_id
        if not DaraCore.is_null(request.command_id):
            query['commandId'] = request.command_id
        if not DaraCore.is_null(request.dashboard_context):
            query['dashboardContext'] = request.dashboard_context
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.project_schema_model):
            query['projectSchemaModel'] = request.project_schema_model
        if not DaraCore.is_null(request.prompt):
            query['prompt'] = request.prompt
        if not DaraCore.is_null(request.report_on_completion):
            query['reportOnCompletion'] = request.report_on_completion
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.semantic_pack_id):
            query['semanticPackId'] = request.semantic_pack_id
        if not DaraCore.is_null(request.source):
            query['source'] = request.source
        if not DaraCore.is_null(request.workflow_request):
            query['workflowRequest'] = request.workflow_request
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.ak_proven):
            real_headers['AkProven'] = str(headers.ak_proven)
        if not DaraCore.is_null(headers.x_acs_accept_language):
            real_headers['x-acs-accept-language'] = str(headers.x_acs_accept_language)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatSse',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/sse',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.ChatSseResponse(),
            self.call_api(params, req, runtime)
        )

    async def chat_sse_with_options_async(
        self,
        request: main_models.ChatSseRequest,
        headers: main_models.ChatSseHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.ChatSseResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['agentType'] = request.agent_type
        if not DaraCore.is_null(request.analysis_mode):
            query['analysisMode'] = request.analysis_mode
        if not DaraCore.is_null(request.analysis_run_id):
            query['analysisRunId'] = request.analysis_run_id
        if not DaraCore.is_null(request.chat_id):
            query['chatId'] = request.chat_id
        if not DaraCore.is_null(request.command_id):
            query['commandId'] = request.command_id
        if not DaraCore.is_null(request.dashboard_context):
            query['dashboardContext'] = request.dashboard_context
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.project_schema_model):
            query['projectSchemaModel'] = request.project_schema_model
        if not DaraCore.is_null(request.prompt):
            query['prompt'] = request.prompt
        if not DaraCore.is_null(request.report_on_completion):
            query['reportOnCompletion'] = request.report_on_completion
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.semantic_pack_id):
            query['semanticPackId'] = request.semantic_pack_id
        if not DaraCore.is_null(request.source):
            query['source'] = request.source
        if not DaraCore.is_null(request.workflow_request):
            query['workflowRequest'] = request.workflow_request
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.ak_proven):
            real_headers['AkProven'] = str(headers.ak_proven)
        if not DaraCore.is_null(headers.x_acs_accept_language):
            real_headers['x-acs-accept-language'] = str(headers.x_acs_accept_language)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChatSse',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/sse',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'string'
        )
        return DaraCore.from_map(
            main_models.ChatSseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def chat_sse(
        self,
        request: main_models.ChatSseRequest,
    ) -> main_models.ChatSseResponse:
        runtime = RuntimeOptions()
        headers = main_models.ChatSseHeaders()
        return self.chat_sse_with_options(request, headers, runtime)

    async def chat_sse_async(
        self,
        request: main_models.ChatSseRequest,
    ) -> main_models.ChatSseResponse:
        runtime = RuntimeOptions()
        headers = main_models.ChatSseHeaders()
        return await self.chat_sse_with_options_async(request, headers, runtime)

    def check_ram_role_with_options(
        self,
        role_name: str,
        request: main_models.CheckRamRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CheckRamRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.check):
            query['check'] = request.check
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckRamRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ramRole/{DaraURL.percent_encode(role_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckRamRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_ram_role_with_options_async(
        self,
        role_name: str,
        request: main_models.CheckRamRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CheckRamRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.check):
            query['check'] = request.check
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckRamRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ramRole/{DaraURL.percent_encode(role_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckRamRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_ram_role(
        self,
        role_name: str,
        request: main_models.CheckRamRoleRequest,
    ) -> main_models.CheckRamRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.check_ram_role_with_options(role_name, request, headers, runtime)

    async def check_ram_role_async(
        self,
        role_name: str,
        request: main_models.CheckRamRoleRequest,
    ) -> main_models.CheckRamRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.check_ram_role_with_options_async(role_name, request, headers, runtime)

    def check_tunnel_additional_with_options(
        self,
        request: main_models.CheckTunnelAdditionalRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CheckTunnelAdditionalResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CheckTunnelAdditional',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tunnel/additional/check',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckTunnelAdditionalResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_tunnel_additional_with_options_async(
        self,
        request: main_models.CheckTunnelAdditionalRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CheckTunnelAdditionalResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CheckTunnelAdditional',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tunnel/additional/check',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckTunnelAdditionalResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_tunnel_additional(
        self,
        request: main_models.CheckTunnelAdditionalRequest,
    ) -> main_models.CheckTunnelAdditionalResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.check_tunnel_additional_with_options(request, headers, runtime)

    async def check_tunnel_additional_async(
        self,
        request: main_models.CheckTunnelAdditionalRequest,
    ) -> main_models.CheckTunnelAdditionalResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.check_tunnel_additional_with_options_async(request, headers, runtime)

    def create_compute_quota_plan_with_options(
        self,
        nickname: str,
        request: main_models.CreateComputeQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateComputeQuotaPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateComputeQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_compute_quota_plan_with_options_async(
        self,
        nickname: str,
        request: main_models.CreateComputeQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateComputeQuotaPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateComputeQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_compute_quota_plan(
        self,
        nickname: str,
        request: main_models.CreateComputeQuotaPlanRequest,
    ) -> main_models.CreateComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_compute_quota_plan_with_options(nickname, request, headers, runtime)

    async def create_compute_quota_plan_async(
        self,
        nickname: str,
        request: main_models.CreateComputeQuotaPlanRequest,
    ) -> main_models.CreateComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_compute_quota_plan_with_options_async(nickname, request, headers, runtime)

    def create_cross_region_replication_with_options(
        self,
        request: main_models.CreateCrossRegionReplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateCrossRegionReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.backup_region):
            body['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCrossRegionReplication',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCrossRegionReplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_cross_region_replication_with_options_async(
        self,
        request: main_models.CreateCrossRegionReplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateCrossRegionReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.backup_region):
            body['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCrossRegionReplication',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCrossRegionReplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_cross_region_replication(
        self,
        request: main_models.CreateCrossRegionReplicationRequest,
    ) -> main_models.CreateCrossRegionReplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_cross_region_replication_with_options(request, headers, runtime)

    async def create_cross_region_replication_async(
        self,
        request: main_models.CreateCrossRegionReplicationRequest,
    ) -> main_models.CreateCrossRegionReplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_cross_region_replication_with_options_async(request, headers, runtime)

    def create_disaster_recovery_with_options(
        self,
        request: main_models.CreateDisasterRecoveryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDisasterRecoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDisasterRecovery',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDisasterRecoveryResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_disaster_recovery_with_options_async(
        self,
        request: main_models.CreateDisasterRecoveryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateDisasterRecoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDisasterRecovery',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDisasterRecoveryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_disaster_recovery(
        self,
        request: main_models.CreateDisasterRecoveryRequest,
    ) -> main_models.CreateDisasterRecoveryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_disaster_recovery_with_options(request, headers, runtime)

    async def create_disaster_recovery_async(
        self,
        request: main_models.CreateDisasterRecoveryRequest,
    ) -> main_models.CreateDisasterRecoveryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_disaster_recovery_with_options_async(request, headers, runtime)

    def create_livy_server_with_options(
        self,
        request: main_models.CreateLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLivyServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        if not DaraCore.is_null(request.quota_nick_name):
            body['quotaNickName'] = request.quota_nick_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLivyServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_livy_server_with_options_async(
        self,
        request: main_models.CreateLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLivyServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        if not DaraCore.is_null(request.quota_nick_name):
            body['quotaNickName'] = request.quota_nick_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLivyServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_livy_server(
        self,
        request: main_models.CreateLivyServerRequest,
    ) -> main_models.CreateLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_livy_server_with_options(request, headers, runtime)

    async def create_livy_server_async(
        self,
        request: main_models.CreateLivyServerRequest,
    ) -> main_models.CreateLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_livy_server_with_options_async(request, headers, runtime)

    def create_materialized_view_with_options(
        self,
        project_name: str,
        request: main_models.CreateMaterializedViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMaterializedViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateMaterializedView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMaterializedViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_materialized_view_with_options_async(
        self,
        project_name: str,
        request: main_models.CreateMaterializedViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMaterializedViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateMaterializedView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMaterializedViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_materialized_view(
        self,
        project_name: str,
        request: main_models.CreateMaterializedViewRequest,
    ) -> main_models.CreateMaterializedViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_materialized_view_with_options(project_name, request, headers, runtime)

    async def create_materialized_view_async(
        self,
        project_name: str,
        request: main_models.CreateMaterializedViewRequest,
    ) -> main_models.CreateMaterializedViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_materialized_view_with_options_async(project_name, request, headers, runtime)

    def create_mms_data_source_with_options(
        self,
        request: main_models.CreateMmsDataSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsDataSourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.networklink):
            body['networklink'] = request.networklink
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsDataSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_mms_data_source_with_options_async(
        self,
        request: main_models.CreateMmsDataSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsDataSourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.networklink):
            body['networklink'] = request.networklink
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsDataSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_mms_data_source(
        self,
        request: main_models.CreateMmsDataSourceRequest,
    ) -> main_models.CreateMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_mms_data_source_with_options(request, headers, runtime)

    async def create_mms_data_source_async(
        self,
        request: main_models.CreateMmsDataSourceRequest,
    ) -> main_models.CreateMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_mms_data_source_with_options_async(request, headers, runtime)

    def create_mms_fetch_metadata_job_with_options(
        self,
        source_id: str,
        request: main_models.CreateMmsFetchMetadataJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsFetchMetadataJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_name):
            body['dbName'] = request.db_name
        if not DaraCore.is_null(request.table_names):
            body['tableNames'] = request.table_names
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsFetchMetadataJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/scans',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsFetchMetadataJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_mms_fetch_metadata_job_with_options_async(
        self,
        source_id: str,
        request: main_models.CreateMmsFetchMetadataJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsFetchMetadataJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_name):
            body['dbName'] = request.db_name
        if not DaraCore.is_null(request.table_names):
            body['tableNames'] = request.table_names
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsFetchMetadataJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/scans',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsFetchMetadataJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_mms_fetch_metadata_job(
        self,
        source_id: str,
        request: main_models.CreateMmsFetchMetadataJobRequest,
    ) -> main_models.CreateMmsFetchMetadataJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_mms_fetch_metadata_job_with_options(source_id, request, headers, runtime)

    async def create_mms_fetch_metadata_job_async(
        self,
        source_id: str,
        request: main_models.CreateMmsFetchMetadataJobRequest,
    ) -> main_models.CreateMmsFetchMetadataJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_mms_fetch_metadata_job_with_options_async(source_id, request, headers, runtime)

    def create_mms_job_with_options(
        self,
        source_id: str,
        request: main_models.CreateMmsJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.column_mapping):
            body['columnMapping'] = request.column_mapping
        if not DaraCore.is_null(request.dst_db_name):
            body['dstDbName'] = request.dst_db_name
        if not DaraCore.is_null(request.dst_schema_name):
            body['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.enable_data_migration):
            body['enableDataMigration'] = request.enable_data_migration
        if not DaraCore.is_null(request.enable_schema_migration):
            body['enableSchemaMigration'] = request.enable_schema_migration
        if not DaraCore.is_null(request.enable_verification):
            body['enableVerification'] = request.enable_verification
        if not DaraCore.is_null(request.eta):
            body['eta'] = request.eta
        if not DaraCore.is_null(request.increment):
            body['increment'] = request.increment
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.others):
            body['others'] = request.others
        if not DaraCore.is_null(request.partition_filters):
            body['partitionFilters'] = request.partition_filters
        if not DaraCore.is_null(request.partitions):
            body['partitions'] = request.partitions
        if not DaraCore.is_null(request.schema_only):
            body['schemaOnly'] = request.schema_only
        if not DaraCore.is_null(request.source_id):
            body['sourceId'] = request.source_id
        if not DaraCore.is_null(request.source_name):
            body['sourceName'] = request.source_name
        if not DaraCore.is_null(request.src_db_name):
            body['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_schema_name):
            body['srcSchemaName'] = request.src_schema_name
        if not DaraCore.is_null(request.table_black_list):
            body['tableBlackList'] = request.table_black_list
        if not DaraCore.is_null(request.table_mapping):
            body['tableMapping'] = request.table_mapping
        if not DaraCore.is_null(request.table_white_list):
            body['tableWhiteList'] = request.table_white_list
        if not DaraCore.is_null(request.tables):
            body['tables'] = request.tables
        if not DaraCore.is_null(request.task_type):
            body['taskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_mms_job_with_options_async(
        self,
        source_id: str,
        request: main_models.CreateMmsJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.column_mapping):
            body['columnMapping'] = request.column_mapping
        if not DaraCore.is_null(request.dst_db_name):
            body['dstDbName'] = request.dst_db_name
        if not DaraCore.is_null(request.dst_schema_name):
            body['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.enable_data_migration):
            body['enableDataMigration'] = request.enable_data_migration
        if not DaraCore.is_null(request.enable_schema_migration):
            body['enableSchemaMigration'] = request.enable_schema_migration
        if not DaraCore.is_null(request.enable_verification):
            body['enableVerification'] = request.enable_verification
        if not DaraCore.is_null(request.eta):
            body['eta'] = request.eta
        if not DaraCore.is_null(request.increment):
            body['increment'] = request.increment
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.others):
            body['others'] = request.others
        if not DaraCore.is_null(request.partition_filters):
            body['partitionFilters'] = request.partition_filters
        if not DaraCore.is_null(request.partitions):
            body['partitions'] = request.partitions
        if not DaraCore.is_null(request.schema_only):
            body['schemaOnly'] = request.schema_only
        if not DaraCore.is_null(request.source_id):
            body['sourceId'] = request.source_id
        if not DaraCore.is_null(request.source_name):
            body['sourceName'] = request.source_name
        if not DaraCore.is_null(request.src_db_name):
            body['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_schema_name):
            body['srcSchemaName'] = request.src_schema_name
        if not DaraCore.is_null(request.table_black_list):
            body['tableBlackList'] = request.table_black_list
        if not DaraCore.is_null(request.table_mapping):
            body['tableMapping'] = request.table_mapping
        if not DaraCore.is_null(request.table_white_list):
            body['tableWhiteList'] = request.table_white_list
        if not DaraCore.is_null(request.tables):
            body['tables'] = request.tables
        if not DaraCore.is_null(request.task_type):
            body['taskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_mms_job(
        self,
        source_id: str,
        request: main_models.CreateMmsJobRequest,
    ) -> main_models.CreateMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_mms_job_with_options(source_id, request, headers, runtime)

    async def create_mms_job_async(
        self,
        source_id: str,
        request: main_models.CreateMmsJobRequest,
    ) -> main_models.CreateMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_mms_job_with_options_async(source_id, request, headers, runtime)

    def create_mms_timer_with_options(
        self,
        source_id: str,
        request: main_models.CreateMmsTimerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsTimerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.column_mapping):
            body['columnMapping'] = request.column_mapping
        if not DaraCore.is_null(request.enable_data_migration):
            body['enableDataMigration'] = request.enable_data_migration
        if not DaraCore.is_null(request.enable_schema_migration):
            body['enableSchemaMigration'] = request.enable_schema_migration
        if not DaraCore.is_null(request.enable_verification):
            body['enableVerification'] = request.enable_verification
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.others):
            body['others'] = request.others
        if not DaraCore.is_null(request.partition_filters):
            body['partitionFilters'] = request.partition_filters
        if not DaraCore.is_null(request.partitions):
            body['partitions'] = request.partitions
        if not DaraCore.is_null(request.schedule_type):
            body['scheduleType'] = request.schedule_type
        if not DaraCore.is_null(request.source_id):
            body['sourceId'] = request.source_id
        if not DaraCore.is_null(request.src_db_name):
            body['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.table_black_list):
            body['tableBlackList'] = request.table_black_list
        if not DaraCore.is_null(request.table_mapping):
            body['tableMapping'] = request.table_mapping
        if not DaraCore.is_null(request.table_white_list):
            body['tableWhiteList'] = request.table_white_list
        if not DaraCore.is_null(request.tables):
            body['tables'] = request.tables
        if not DaraCore.is_null(request.value):
            body['value'] = request.value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsTimerResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_mms_timer_with_options_async(
        self,
        source_id: str,
        request: main_models.CreateMmsTimerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateMmsTimerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.column_mapping):
            body['columnMapping'] = request.column_mapping
        if not DaraCore.is_null(request.enable_data_migration):
            body['enableDataMigration'] = request.enable_data_migration
        if not DaraCore.is_null(request.enable_schema_migration):
            body['enableSchemaMigration'] = request.enable_schema_migration
        if not DaraCore.is_null(request.enable_verification):
            body['enableVerification'] = request.enable_verification
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.others):
            body['others'] = request.others
        if not DaraCore.is_null(request.partition_filters):
            body['partitionFilters'] = request.partition_filters
        if not DaraCore.is_null(request.partitions):
            body['partitions'] = request.partitions
        if not DaraCore.is_null(request.schedule_type):
            body['scheduleType'] = request.schedule_type
        if not DaraCore.is_null(request.source_id):
            body['sourceId'] = request.source_id
        if not DaraCore.is_null(request.src_db_name):
            body['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.table_black_list):
            body['tableBlackList'] = request.table_black_list
        if not DaraCore.is_null(request.table_mapping):
            body['tableMapping'] = request.table_mapping
        if not DaraCore.is_null(request.table_white_list):
            body['tableWhiteList'] = request.table_white_list
        if not DaraCore.is_null(request.tables):
            body['tables'] = request.tables
        if not DaraCore.is_null(request.value):
            body['value'] = request.value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateMmsTimerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_mms_timer(
        self,
        source_id: str,
        request: main_models.CreateMmsTimerRequest,
    ) -> main_models.CreateMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_mms_timer_with_options(source_id, request, headers, runtime)

    async def create_mms_timer_async(
        self,
        source_id: str,
        request: main_models.CreateMmsTimerRequest,
    ) -> main_models.CreateMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_mms_timer_with_options_async(source_id, request, headers, runtime)

    def create_network_link_with_options(
        self,
        request: main_models.CreateNetworkLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNetworkLinkResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateNetworkLink',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNetworkLinkResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_network_link_with_options_async(
        self,
        request: main_models.CreateNetworkLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNetworkLinkResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateNetworkLink',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNetworkLinkResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_network_link(
        self,
        request: main_models.CreateNetworkLinkRequest,
    ) -> main_models.CreateNetworkLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_network_link_with_options(request, headers, runtime)

    async def create_network_link_async(
        self,
        request: main_models.CreateNetworkLinkRequest,
    ) -> main_models.CreateNetworkLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_network_link_with_options_async(request, headers, runtime)

    def create_package_with_options(
        self,
        project_name: str,
        request: main_models.CreatePackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePackageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.is_install):
            query['isInstall'] = request.is_install
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreatePackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePackageResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_package_with_options_async(
        self,
        project_name: str,
        request: main_models.CreatePackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePackageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.is_install):
            query['isInstall'] = request.is_install
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreatePackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePackageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_package(
        self,
        project_name: str,
        request: main_models.CreatePackageRequest,
    ) -> main_models.CreatePackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_package_with_options(project_name, request, headers, runtime)

    async def create_package_async(
        self,
        project_name: str,
        request: main_models.CreatePackageRequest,
    ) -> main_models.CreatePackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_package_with_options_async(project_name, request, headers, runtime)

    def create_project_with_options(
        self,
        request: main_models.CreateProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_project_with_options_async(
        self,
        request: main_models.CreateProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_project(
        self,
        request: main_models.CreateProjectRequest,
    ) -> main_models.CreateProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_project_with_options(request, headers, runtime)

    async def create_project_async(
        self,
        request: main_models.CreateProjectRequest,
    ) -> main_models.CreateProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_project_with_options_async(request, headers, runtime)

    def create_quota_with_options(
        self,
        request: main_models.CreateQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.charge_type):
            query['chargeType'] = request.charge_type
        if not DaraCore.is_null(request.commodity_code):
            query['commodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.commodity_data):
            query['commodityData'] = request.commodity_data
        if not DaraCore.is_null(request.part_nick_name):
            query['partNickName'] = request.part_nick_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_quota_with_options_async(
        self,
        request: main_models.CreateQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.charge_type):
            query['chargeType'] = request.charge_type
        if not DaraCore.is_null(request.commodity_code):
            query['commodityCode'] = request.commodity_code
        if not DaraCore.is_null(request.commodity_data):
            query['commodityData'] = request.commodity_data
        if not DaraCore.is_null(request.part_nick_name):
            query['partNickName'] = request.part_nick_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_quota(
        self,
        request: main_models.CreateQuotaRequest,
    ) -> main_models.CreateQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_quota_with_options(request, headers, runtime)

    async def create_quota_async(
        self,
        request: main_models.CreateQuotaRequest,
    ) -> main_models.CreateQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_quota_with_options_async(request, headers, runtime)

    def create_quota_plan_with_options(
        self,
        nickname: str,
        request: main_models.CreateQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_quota_plan_with_options_async(
        self,
        nickname: str,
        request: main_models.CreateQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_quota_plan(
        self,
        nickname: str,
        request: main_models.CreateQuotaPlanRequest,
    ) -> main_models.CreateQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_quota_plan_with_options(nickname, request, headers, runtime)

    async def create_quota_plan_async(
        self,
        nickname: str,
        request: main_models.CreateQuotaPlanRequest,
    ) -> main_models.CreateQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_quota_plan_with_options_async(nickname, request, headers, runtime)

    def create_quota_routing_rule_with_options(
        self,
        request: main_models.CreateQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateQuotaRoutingRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_quota_routing_rule_with_options_async(
        self,
        request: main_models.CreateQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateQuotaRoutingRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_quota_routing_rule(
        self,
        request: main_models.CreateQuotaRoutingRuleRequest,
    ) -> main_models.CreateQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_quota_routing_rule_with_options(request, headers, runtime)

    async def create_quota_routing_rule_async(
        self,
        request: main_models.CreateQuotaRoutingRuleRequest,
    ) -> main_models.CreateQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_quota_routing_rule_with_options_async(request, headers, runtime)

    def create_role_with_options(
        self,
        project_name: str,
        request: main_models.CreateRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateRoleResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_role_with_options_async(
        self,
        project_name: str,
        request: main_models.CreateRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateRoleResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_role(
        self,
        project_name: str,
        request: main_models.CreateRoleRequest,
    ) -> main_models.CreateRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_role_with_options(project_name, request, headers, runtime)

    async def create_role_async(
        self,
        project_name: str,
        request: main_models.CreateRoleRequest,
    ) -> main_models.CreateRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_role_with_options_async(project_name, request, headers, runtime)

    def create_schema_with_options(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.CreateSchemaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSchemaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.comment):
            query['comment'] = request.comment
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSchema',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/schemas/{DaraURL.percent_encode(schema_name)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSchemaResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_schema_with_options_async(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.CreateSchemaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSchemaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.comment):
            query['comment'] = request.comment
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSchema',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/schemas/{DaraURL.percent_encode(schema_name)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSchemaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_schema(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.CreateSchemaRequest,
    ) -> main_models.CreateSchemaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_schema_with_options(project_name, schema_name, request, headers, runtime)

    async def create_schema_async(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.CreateSchemaRequest,
    ) -> main_models.CreateSchemaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_schema_with_options_async(project_name, schema_name, request, headers, runtime)

    def create_spark_session_with_options(
        self,
        request: main_models.CreateSparkSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSparkSessionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.livy_config):
            body['livyConfig'] = request.livy_config
        if not DaraCore.is_null(request.livy_name):
            body['livyName'] = request.livy_name
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        if not DaraCore.is_null(request.quota_nick_name):
            body['quotaNickName'] = request.quota_nick_name
        if not DaraCore.is_null(request.spark_config):
            body['sparkConfig'] = request.spark_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSparkSession',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/sparksessions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSparkSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_spark_session_with_options_async(
        self,
        request: main_models.CreateSparkSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSparkSessionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.livy_config):
            body['livyConfig'] = request.livy_config
        if not DaraCore.is_null(request.livy_name):
            body['livyName'] = request.livy_name
        if not DaraCore.is_null(request.project_name):
            body['projectName'] = request.project_name
        if not DaraCore.is_null(request.quota_nick_name):
            body['quotaNickName'] = request.quota_nick_name
        if not DaraCore.is_null(request.spark_config):
            body['sparkConfig'] = request.spark_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSparkSession',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/sparksessions',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSparkSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_spark_session(
        self,
        request: main_models.CreateSparkSessionRequest,
    ) -> main_models.CreateSparkSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_spark_session_with_options(request, headers, runtime)

    async def create_spark_session_async(
        self,
        request: main_models.CreateSparkSessionRequest,
    ) -> main_models.CreateSparkSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_spark_session_with_options_async(request, headers, runtime)

    def create_tenant_role_with_options(
        self,
        request: main_models.CreateTenantRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTenantRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateTenantRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTenantRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_tenant_role_with_options_async(
        self,
        request: main_models.CreateTenantRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTenantRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'CreateTenantRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTenantRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_tenant_role(
        self,
        request: main_models.CreateTenantRoleRequest,
    ) -> main_models.CreateTenantRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_tenant_role_with_options(request, headers, runtime)

    async def create_tenant_role_async(
        self,
        request: main_models.CreateTenantRoleRequest,
    ) -> main_models.CreateTenantRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_tenant_role_with_options_async(request, headers, runtime)

    def delete_compute_quota_plan_with_options(
        self,
        nickname: str,
        plan_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan/{DaraURL.percent_encode(plan_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteComputeQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_compute_quota_plan_with_options_async(
        self,
        nickname: str,
        plan_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan/{DaraURL.percent_encode(plan_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteComputeQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_compute_quota_plan(
        self,
        nickname: str,
        plan_name: str,
    ) -> main_models.DeleteComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_compute_quota_plan_with_options(nickname, plan_name, headers, runtime)

    async def delete_compute_quota_plan_async(
        self,
        nickname: str,
        plan_name: str,
    ) -> main_models.DeleteComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_compute_quota_plan_with_options_async(nickname, plan_name, headers, runtime)

    def delete_cross_region_replication_with_options(
        self,
        project_name: str,
        request: main_models.DeleteCrossRegionReplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCrossRegionReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCrossRegionReplication',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCrossRegionReplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_cross_region_replication_with_options_async(
        self,
        project_name: str,
        request: main_models.DeleteCrossRegionReplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCrossRegionReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCrossRegionReplication',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCrossRegionReplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_cross_region_replication(
        self,
        project_name: str,
        request: main_models.DeleteCrossRegionReplicationRequest,
    ) -> main_models.DeleteCrossRegionReplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_cross_region_replication_with_options(project_name, request, headers, runtime)

    async def delete_cross_region_replication_async(
        self,
        project_name: str,
        request: main_models.DeleteCrossRegionReplicationRequest,
    ) -> main_models.DeleteCrossRegionReplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_cross_region_replication_with_options_async(project_name, request, headers, runtime)

    def delete_disaster_recovery_with_options(
        self,
        project_name: str,
        request: main_models.DeleteDisasterRecoveryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDisasterRecoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDisasterRecovery',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDisasterRecoveryResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_disaster_recovery_with_options_async(
        self,
        project_name: str,
        request: main_models.DeleteDisasterRecoveryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDisasterRecoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDisasterRecovery',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDisasterRecoveryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_disaster_recovery(
        self,
        project_name: str,
        request: main_models.DeleteDisasterRecoveryRequest,
    ) -> main_models.DeleteDisasterRecoveryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_disaster_recovery_with_options(project_name, request, headers, runtime)

    async def delete_disaster_recovery_async(
        self,
        project_name: str,
        request: main_models.DeleteDisasterRecoveryRequest,
    ) -> main_models.DeleteDisasterRecoveryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_disaster_recovery_with_options_async(project_name, request, headers, runtime)

    def delete_livy_server_with_options(
        self,
        livy_server_name: str,
        request: main_models.DeleteLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLivyServerResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLivyServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_livy_server_with_options_async(
        self,
        livy_server_name: str,
        request: main_models.DeleteLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLivyServerResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLivyServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_livy_server(
        self,
        livy_server_name: str,
        request: main_models.DeleteLivyServerRequest,
    ) -> main_models.DeleteLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_livy_server_with_options(livy_server_name, request, headers, runtime)

    async def delete_livy_server_async(
        self,
        livy_server_name: str,
        request: main_models.DeleteLivyServerRequest,
    ) -> main_models.DeleteLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_livy_server_with_options_async(livy_server_name, request, headers, runtime)

    def delete_materialized_view_with_options(
        self,
        project_name: str,
        name: str,
        request: main_models.DeleteMaterializedViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMaterializedViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMaterializedView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMaterializedViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_materialized_view_with_options_async(
        self,
        project_name: str,
        name: str,
        request: main_models.DeleteMaterializedViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMaterializedViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMaterializedView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMaterializedViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_materialized_view(
        self,
        project_name: str,
        name: str,
        request: main_models.DeleteMaterializedViewRequest,
    ) -> main_models.DeleteMaterializedViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_materialized_view_with_options(project_name, name, request, headers, runtime)

    async def delete_materialized_view_async(
        self,
        project_name: str,
        name: str,
        request: main_models.DeleteMaterializedViewRequest,
    ) -> main_models.DeleteMaterializedViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_materialized_view_with_options_async(project_name, name, request, headers, runtime)

    def delete_mms_data_source_with_options(
        self,
        source_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMmsDataSourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMmsDataSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_mms_data_source_with_options_async(
        self,
        source_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMmsDataSourceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMmsDataSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_mms_data_source(
        self,
        source_id: str,
    ) -> main_models.DeleteMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_mms_data_source_with_options(source_id, headers, runtime)

    async def delete_mms_data_source_async(
        self,
        source_id: str,
    ) -> main_models.DeleteMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_mms_data_source_with_options_async(source_id, headers, runtime)

    def delete_mms_job_with_options(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMmsJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_mms_job_with_options_async(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMmsJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_mms_job(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.DeleteMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_mms_job_with_options(source_id, job_id, headers, runtime)

    async def delete_mms_job_async(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.DeleteMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_mms_job_with_options_async(source_id, job_id, headers, runtime)

    def delete_mms_timer_with_options(
        self,
        source_id: str,
        timer_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMmsTimerResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMmsTimerResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_mms_timer_with_options_async(
        self,
        source_id: str,
        timer_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMmsTimerResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMmsTimerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_mms_timer(
        self,
        source_id: str,
        timer_id: str,
    ) -> main_models.DeleteMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_mms_timer_with_options(source_id, timer_id, headers, runtime)

    async def delete_mms_timer_async(
        self,
        source_id: str,
        timer_id: str,
    ) -> main_models.DeleteMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_mms_timer_with_options_async(source_id, timer_id, headers, runtime)

    def delete_project_with_options(
        self,
        project_name: str,
        request: main_models.DeleteProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.is_logical):
            query['isLogical'] = request.is_logical
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_project_with_options_async(
        self,
        project_name: str,
        request: main_models.DeleteProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.is_logical):
            query['isLogical'] = request.is_logical
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_project(
        self,
        project_name: str,
        request: main_models.DeleteProjectRequest,
    ) -> main_models.DeleteProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_project_with_options(project_name, request, headers, runtime)

    async def delete_project_async(
        self,
        project_name: str,
        request: main_models.DeleteProjectRequest,
    ) -> main_models.DeleteProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_project_with_options_async(project_name, request, headers, runtime)

    def delete_quota_plan_with_options(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.DeleteQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans/{DaraURL.percent_encode(plan_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_quota_plan_with_options_async(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.DeleteQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans/{DaraURL.percent_encode(plan_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_quota_plan(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.DeleteQuotaPlanRequest,
    ) -> main_models.DeleteQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_quota_plan_with_options(nickname, plan_name, request, headers, runtime)

    async def delete_quota_plan_async(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.DeleteQuotaPlanRequest,
    ) -> main_models.DeleteQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_quota_plan_with_options_async(nickname, plan_name, request, headers, runtime)

    def delete_role_with_options(
        self,
        project_name: str,
        role_name: str,
        request: main_models.DeleteRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRoleResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_role_with_options_async(
        self,
        project_name: str,
        role_name: str,
        request: main_models.DeleteRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRoleResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_role(
        self,
        project_name: str,
        role_name: str,
        request: main_models.DeleteRoleRequest,
    ) -> main_models.DeleteRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_role_with_options(project_name, role_name, request, headers, runtime)

    async def delete_role_async(
        self,
        project_name: str,
        role_name: str,
        request: main_models.DeleteRoleRequest,
    ) -> main_models.DeleteRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_role_with_options_async(project_name, role_name, request, headers, runtime)

    def delete_schema_with_options(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.DeleteSchemaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSchemaResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSchema',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/schemas/{DaraURL.percent_encode(schema_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSchemaResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_schema_with_options_async(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.DeleteSchemaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSchemaResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSchema',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/schemas/{DaraURL.percent_encode(schema_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSchemaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_schema(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.DeleteSchemaRequest,
    ) -> main_models.DeleteSchemaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_schema_with_options(project_name, schema_name, request, headers, runtime)

    async def delete_schema_async(
        self,
        project_name: str,
        schema_name: str,
        request: main_models.DeleteSchemaRequest,
    ) -> main_models.DeleteSchemaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_schema_with_options_async(project_name, schema_name, request, headers, runtime)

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
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/spi/regions',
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
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/spi/regions',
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

    def exist_lx_resources_with_options(
        self,
        commodity_code: str,
        request: main_models.ExistLxResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExistLxResourcesResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ExistLxResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/lxResources/{DaraURL.percent_encode(commodity_code)}/exist',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExistLxResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def exist_lx_resources_with_options_async(
        self,
        commodity_code: str,
        request: main_models.ExistLxResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExistLxResourcesResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ExistLxResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/lxResources/{DaraURL.percent_encode(commodity_code)}/exist',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExistLxResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def exist_lx_resources(
        self,
        commodity_code: str,
        request: main_models.ExistLxResourcesRequest,
    ) -> main_models.ExistLxResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.exist_lx_resources_with_options(commodity_code, request, headers, runtime)

    async def exist_lx_resources_async(
        self,
        commodity_code: str,
        request: main_models.ExistLxResourcesRequest,
    ) -> main_models.ExistLxResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.exist_lx_resources_with_options_async(commodity_code, request, headers, runtime)

    def get_acl_auth_info_with_options(
        self,
        project_name: str,
        request: main_models.GetAclAuthInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAclAuthInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_type):
            query['actionType'] = request.action_type
        if not DaraCore.is_null(request.object_type):
            query['objectType'] = request.object_type
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'GetAclAuthInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/auth',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAclAuthInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_acl_auth_info_with_options_async(
        self,
        project_name: str,
        request: main_models.GetAclAuthInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAclAuthInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action_type):
            query['actionType'] = request.action_type
        if not DaraCore.is_null(request.object_type):
            query['objectType'] = request.object_type
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'GetAclAuthInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/auth',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAclAuthInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_acl_auth_info(
        self,
        project_name: str,
        request: main_models.GetAclAuthInfoRequest,
    ) -> main_models.GetAclAuthInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_acl_auth_info_with_options(project_name, request, headers, runtime)

    async def get_acl_auth_info_async(
        self,
        project_name: str,
        request: main_models.GetAclAuthInfoRequest,
    ) -> main_models.GetAclAuthInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_acl_auth_info_with_options_async(project_name, request, headers, runtime)

    def get_auto_cluster_estimated_utility_with_options(
        self,
        request: main_models.GetAutoClusterEstimatedUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterEstimatedUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterEstimatedUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/estimatedUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterEstimatedUtilityResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_cluster_estimated_utility_with_options_async(
        self,
        request: main_models.GetAutoClusterEstimatedUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterEstimatedUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterEstimatedUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/estimatedUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterEstimatedUtilityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_cluster_estimated_utility(
        self,
        request: main_models.GetAutoClusterEstimatedUtilityRequest,
    ) -> main_models.GetAutoClusterEstimatedUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_cluster_estimated_utility_with_options(request, headers, runtime)

    async def get_auto_cluster_estimated_utility_async(
        self,
        request: main_models.GetAutoClusterEstimatedUtilityRequest,
    ) -> main_models.GetAutoClusterEstimatedUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_cluster_estimated_utility_with_options_async(request, headers, runtime)

    def get_auto_cluster_estimated_utility_by_project_with_options(
        self,
        project: str,
        request: main_models.GetAutoClusterEstimatedUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterEstimatedUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterEstimatedUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/estimatedUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterEstimatedUtilityByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_cluster_estimated_utility_by_project_with_options_async(
        self,
        project: str,
        request: main_models.GetAutoClusterEstimatedUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterEstimatedUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterEstimatedUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/estimatedUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterEstimatedUtilityByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_cluster_estimated_utility_by_project(
        self,
        project: str,
        request: main_models.GetAutoClusterEstimatedUtilityByProjectRequest,
    ) -> main_models.GetAutoClusterEstimatedUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_cluster_estimated_utility_by_project_with_options(project, request, headers, runtime)

    async def get_auto_cluster_estimated_utility_by_project_async(
        self,
        project: str,
        request: main_models.GetAutoClusterEstimatedUtilityByProjectRequest,
    ) -> main_models.GetAutoClusterEstimatedUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_cluster_estimated_utility_by_project_with_options_async(project, request, headers, runtime)

    def get_auto_cluster_info_with_options(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_cluster_info_with_options_async(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_cluster_info(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterInfoRequest,
    ) -> main_models.GetAutoClusterInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_cluster_info_with_options(project, table, request, headers, runtime)

    async def get_auto_cluster_info_async(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterInfoRequest,
    ) -> main_models.GetAutoClusterInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_cluster_info_with_options_async(project, table, request, headers, runtime)

    def get_auto_cluster_suggestion_with_options(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterSuggestionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterSuggestionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterSuggestion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/suggestion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterSuggestionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_cluster_suggestion_with_options_async(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterSuggestionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterSuggestionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterSuggestion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/suggestion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterSuggestionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_cluster_suggestion(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterSuggestionRequest,
    ) -> main_models.GetAutoClusterSuggestionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_cluster_suggestion_with_options(project, table, request, headers, runtime)

    async def get_auto_cluster_suggestion_async(
        self,
        project: str,
        table: str,
        request: main_models.GetAutoClusterSuggestionRequest,
    ) -> main_models.GetAutoClusterSuggestionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_cluster_suggestion_with_options_async(project, table, request, headers, runtime)

    def get_auto_cluster_utility_with_options(
        self,
        request: main_models.GetAutoClusterUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterUtilityResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_cluster_utility_with_options_async(
        self,
        request: main_models.GetAutoClusterUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterUtilityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_cluster_utility(
        self,
        request: main_models.GetAutoClusterUtilityRequest,
    ) -> main_models.GetAutoClusterUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_cluster_utility_with_options(request, headers, runtime)

    async def get_auto_cluster_utility_async(
        self,
        request: main_models.GetAutoClusterUtilityRequest,
    ) -> main_models.GetAutoClusterUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_cluster_utility_with_options_async(request, headers, runtime)

    def get_auto_cluster_utility_by_project_with_options(
        self,
        project: str,
        request: main_models.GetAutoClusterUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterUtilityByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_cluster_utility_by_project_with_options_async(
        self,
        project: str,
        request: main_models.GetAutoClusterUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoClusterUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoClusterUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoClusterUtilityByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_cluster_utility_by_project(
        self,
        project: str,
        request: main_models.GetAutoClusterUtilityByProjectRequest,
    ) -> main_models.GetAutoClusterUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_cluster_utility_by_project_with_options(project, request, headers, runtime)

    async def get_auto_cluster_utility_by_project_async(
        self,
        project: str,
        request: main_models.GetAutoClusterUtilityByProjectRequest,
    ) -> main_models.GetAutoClusterUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_cluster_utility_by_project_with_options_async(project, request, headers, runtime)

    def get_auto_mv_detail_with_options(
        self,
        project: str,
        name: str,
        request: main_models.GetAutoMvDetailRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvDetail',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/{DaraURL.percent_encode(name)}/detail',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_mv_detail_with_options_async(
        self,
        project: str,
        name: str,
        request: main_models.GetAutoMvDetailRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvDetail',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/{DaraURL.percent_encode(name)}/detail',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_mv_detail(
        self,
        project: str,
        name: str,
        request: main_models.GetAutoMvDetailRequest,
    ) -> main_models.GetAutoMvDetailResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_mv_detail_with_options(project, name, request, headers, runtime)

    async def get_auto_mv_detail_async(
        self,
        project: str,
        name: str,
        request: main_models.GetAutoMvDetailRequest,
    ) -> main_models.GetAutoMvDetailResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_mv_detail_with_options_async(project, name, request, headers, runtime)

    def get_auto_mv_utility_with_options(
        self,
        request: main_models.GetAutoMvUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_mv_utility_with_options_async(
        self,
        request: main_models.GetAutoMvUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_mv_utility(
        self,
        request: main_models.GetAutoMvUtilityRequest,
    ) -> main_models.GetAutoMvUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_mv_utility_with_options(request, headers, runtime)

    async def get_auto_mv_utility_async(
        self,
        request: main_models.GetAutoMvUtilityRequest,
    ) -> main_models.GetAutoMvUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_mv_utility_with_options_async(request, headers, runtime)

    def get_auto_mv_utility_by_project_with_options(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_mv_utility_by_project_with_options_async(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/utility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_mv_utility_by_project(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityByProjectRequest,
    ) -> main_models.GetAutoMvUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_mv_utility_by_project_with_options(project, request, headers, runtime)

    async def get_auto_mv_utility_by_project_async(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityByProjectRequest,
    ) -> main_models.GetAutoMvUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_mv_utility_by_project_with_options_async(project, request, headers, runtime)

    def get_auto_mv_utility_trend_with_options(
        self,
        request: main_models.GetAutoMvUtilityTrendRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityTrendResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.is_accumulate):
            query['isAccumulate'] = request.is_accumulate
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtilityTrend',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/trend',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityTrendResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_mv_utility_trend_with_options_async(
        self,
        request: main_models.GetAutoMvUtilityTrendRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityTrendResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.is_accumulate):
            query['isAccumulate'] = request.is_accumulate
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtilityTrend',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/trend',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityTrendResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_mv_utility_trend(
        self,
        request: main_models.GetAutoMvUtilityTrendRequest,
    ) -> main_models.GetAutoMvUtilityTrendResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_mv_utility_trend_with_options(request, headers, runtime)

    async def get_auto_mv_utility_trend_async(
        self,
        request: main_models.GetAutoMvUtilityTrendRequest,
    ) -> main_models.GetAutoMvUtilityTrendResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_mv_utility_trend_with_options_async(request, headers, runtime)

    def get_auto_mv_utility_trend_by_project_with_options(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityTrendByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityTrendByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.is_accumulate):
            query['isAccumulate'] = request.is_accumulate
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtilityTrendByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/trend',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityTrendByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auto_mv_utility_trend_by_project_with_options_async(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityTrendByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAutoMvUtilityTrendByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.is_accumulate):
            query['isAccumulate'] = request.is_accumulate
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAutoMvUtilityTrendByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/trend',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAutoMvUtilityTrendByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auto_mv_utility_trend_by_project(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityTrendByProjectRequest,
    ) -> main_models.GetAutoMvUtilityTrendByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_auto_mv_utility_trend_by_project_with_options(project, request, headers, runtime)

    async def get_auto_mv_utility_trend_by_project_async(
        self,
        project: str,
        request: main_models.GetAutoMvUtilityTrendByProjectRequest,
    ) -> main_models.GetAutoMvUtilityTrendByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_auto_mv_utility_trend_by_project_with_options_async(project, request, headers, runtime)

    def get_compute_effective_plan_with_options(
        self,
        nickname: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetComputeEffectivePlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetComputeEffectivePlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeEffectivePlan/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetComputeEffectivePlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_compute_effective_plan_with_options_async(
        self,
        nickname: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetComputeEffectivePlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetComputeEffectivePlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeEffectivePlan/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetComputeEffectivePlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_compute_effective_plan(
        self,
        nickname: str,
    ) -> main_models.GetComputeEffectivePlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_compute_effective_plan_with_options(nickname, headers, runtime)

    async def get_compute_effective_plan_async(
        self,
        nickname: str,
    ) -> main_models.GetComputeEffectivePlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_compute_effective_plan_with_options_async(nickname, headers, runtime)

    def get_compute_quota_plan_with_options(
        self,
        nickname: str,
        plan_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan/{DaraURL.percent_encode(plan_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetComputeQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_compute_quota_plan_with_options_async(
        self,
        nickname: str,
        plan_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan/{DaraURL.percent_encode(plan_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetComputeQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_compute_quota_plan(
        self,
        nickname: str,
        plan_name: str,
    ) -> main_models.GetComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_compute_quota_plan_with_options(nickname, plan_name, headers, runtime)

    async def get_compute_quota_plan_async(
        self,
        nickname: str,
        plan_name: str,
    ) -> main_models.GetComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_compute_quota_plan_with_options_async(nickname, plan_name, headers, runtime)

    def get_compute_quota_schedule_with_options(
        self,
        nickname: str,
        request: main_models.GetComputeQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetComputeQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.display_timezone):
            query['displayTimezone'] = request.display_timezone
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetComputeQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaSchedule',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetComputeQuotaScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_compute_quota_schedule_with_options_async(
        self,
        nickname: str,
        request: main_models.GetComputeQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetComputeQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.display_timezone):
            query['displayTimezone'] = request.display_timezone
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetComputeQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaSchedule',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetComputeQuotaScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_compute_quota_schedule(
        self,
        nickname: str,
        request: main_models.GetComputeQuotaScheduleRequest,
    ) -> main_models.GetComputeQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_compute_quota_schedule_with_options(nickname, request, headers, runtime)

    async def get_compute_quota_schedule_async(
        self,
        nickname: str,
        request: main_models.GetComputeQuotaScheduleRequest,
    ) -> main_models.GetComputeQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_compute_quota_schedule_with_options_async(nickname, request, headers, runtime)

    def get_conversation_messages_with_options(
        self,
        conversation_id: str,
        request: main_models.GetConversationMessagesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetConversationMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.refresh_runs):
            query['refreshRuns'] = request.refresh_runs
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetConversationMessages',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/conversations/{DaraURL.percent_encode(conversation_id)}/messages',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetConversationMessagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_conversation_messages_with_options_async(
        self,
        conversation_id: str,
        request: main_models.GetConversationMessagesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetConversationMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.refresh_runs):
            query['refreshRuns'] = request.refresh_runs
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetConversationMessages',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/conversations/{DaraURL.percent_encode(conversation_id)}/messages',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetConversationMessagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_conversation_messages(
        self,
        conversation_id: str,
        request: main_models.GetConversationMessagesRequest,
    ) -> main_models.GetConversationMessagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_conversation_messages_with_options(conversation_id, request, headers, runtime)

    async def get_conversation_messages_async(
        self,
        conversation_id: str,
        request: main_models.GetConversationMessagesRequest,
    ) -> main_models.GetConversationMessagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_conversation_messages_with_options_async(conversation_id, request, headers, runtime)

    def get_cross_region_replication_trends_with_options(
        self,
        project_name: str,
        request: main_models.GetCrossRegionReplicationTrendsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCrossRegionReplicationTrendsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_region):
            query['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.start_date):
            query['startDate'] = request.start_date
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCrossRegionReplicationTrends',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/repTrends',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCrossRegionReplicationTrendsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_cross_region_replication_trends_with_options_async(
        self,
        project_name: str,
        request: main_models.GetCrossRegionReplicationTrendsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCrossRegionReplicationTrendsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_region):
            query['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.start_date):
            query['startDate'] = request.start_date
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCrossRegionReplicationTrends',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/repTrends',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCrossRegionReplicationTrendsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_cross_region_replication_trends(
        self,
        project_name: str,
        request: main_models.GetCrossRegionReplicationTrendsRequest,
    ) -> main_models.GetCrossRegionReplicationTrendsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_cross_region_replication_trends_with_options(project_name, request, headers, runtime)

    async def get_cross_region_replication_trends_async(
        self,
        project_name: str,
        request: main_models.GetCrossRegionReplicationTrendsRequest,
    ) -> main_models.GetCrossRegionReplicationTrendsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_cross_region_replication_trends_with_options_async(project_name, request, headers, runtime)

    def get_diagnosis_count_with_options(
        self,
        request: main_models.GetDiagnosisCountRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDiagnosisCountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDiagnosisCount',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobinsight/count',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDiagnosisCountResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_diagnosis_count_with_options_async(
        self,
        request: main_models.GetDiagnosisCountRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDiagnosisCountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDiagnosisCount',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobinsight/count',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDiagnosisCountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_diagnosis_count(
        self,
        request: main_models.GetDiagnosisCountRequest,
    ) -> main_models.GetDiagnosisCountResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_diagnosis_count_with_options(request, headers, runtime)

    async def get_diagnosis_count_async(
        self,
        request: main_models.GetDiagnosisCountRequest,
    ) -> main_models.GetDiagnosisCountResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_diagnosis_count_with_options_async(request, headers, runtime)

    def get_disaster_recovery_with_options(
        self,
        project_name: str,
        request: main_models.GetDisasterRecoveryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDisasterRecoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDisasterRecovery',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDisasterRecoveryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_disaster_recovery_with_options_async(
        self,
        project_name: str,
        request: main_models.GetDisasterRecoveryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDisasterRecoveryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDisasterRecovery',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDisasterRecoveryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_disaster_recovery(
        self,
        project_name: str,
        request: main_models.GetDisasterRecoveryRequest,
    ) -> main_models.GetDisasterRecoveryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_disaster_recovery_with_options(project_name, request, headers, runtime)

    async def get_disaster_recovery_async(
        self,
        project_name: str,
        request: main_models.GetDisasterRecoveryRequest,
    ) -> main_models.GetDisasterRecoveryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_disaster_recovery_with_options_async(project_name, request, headers, runtime)

    def get_ecs_quota_usage_with_options(
        self,
        nickname: str,
        request: main_models.GetEcsQuotaUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEcsQuotaUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agg_method):
            query['aggMethod'] = request.agg_method
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sub_quota_nickname):
            query['subQuotaNickname'] = request.sub_quota_nickname
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEcsQuotaUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/ecs/{DaraURL.percent_encode(nickname)}/usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEcsQuotaUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ecs_quota_usage_with_options_async(
        self,
        nickname: str,
        request: main_models.GetEcsQuotaUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEcsQuotaUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agg_method):
            query['aggMethod'] = request.agg_method
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sub_quota_nickname):
            query['subQuotaNickname'] = request.sub_quota_nickname
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEcsQuotaUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/ecs/{DaraURL.percent_encode(nickname)}/usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEcsQuotaUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ecs_quota_usage(
        self,
        nickname: str,
        request: main_models.GetEcsQuotaUsageRequest,
    ) -> main_models.GetEcsQuotaUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_ecs_quota_usage_with_options(nickname, request, headers, runtime)

    async def get_ecs_quota_usage_async(
        self,
        nickname: str,
        request: main_models.GetEcsQuotaUsageRequest,
    ) -> main_models.GetEcsQuotaUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_ecs_quota_usage_with_options_async(nickname, request, headers, runtime)

    def get_effective_plan_with_options(
        self,
        nickname: str,
        request: main_models.GetEffectivePlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEffectivePlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEffectivePlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/effectivePlan/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEffectivePlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_effective_plan_with_options_async(
        self,
        nickname: str,
        request: main_models.GetEffectivePlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetEffectivePlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEffectivePlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/effectivePlan/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEffectivePlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_effective_plan(
        self,
        nickname: str,
        request: main_models.GetEffectivePlanRequest,
    ) -> main_models.GetEffectivePlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_effective_plan_with_options(nickname, request, headers, runtime)

    async def get_effective_plan_async(
        self,
        nickname: str,
        request: main_models.GetEffectivePlanRequest,
    ) -> main_models.GetEffectivePlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_effective_plan_with_options_async(nickname, request, headers, runtime)

    def get_error_msg_with_options(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetErrorMsgRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetErrorMsgResponse:
        tmp_req.validate()
        request = main_models.GetErrorMsgShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetErrorMsg',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/errorMsg',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetErrorMsgResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_error_msg_with_options_async(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetErrorMsgRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetErrorMsgResponse:
        tmp_req.validate()
        request = main_models.GetErrorMsgShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetErrorMsg',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/errorMsg',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetErrorMsgResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_error_msg(
        self,
        project: str,
        instance: str,
        request: main_models.GetErrorMsgRequest,
    ) -> main_models.GetErrorMsgResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_error_msg_with_options(project, instance, request, headers, runtime)

    async def get_error_msg_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetErrorMsgRequest,
    ) -> main_models.GetErrorMsgResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_error_msg_with_options_async(project, instance, request, headers, runtime)

    def get_exist_user_resource_region_with_options(
        self,
        request: main_models.GetExistUserResourceRegionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetExistUserResourceRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_method):
            query['billingMethod'] = request.billing_method
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetExistUserResourceRegion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/userResources/regions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExistUserResourceRegionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_exist_user_resource_region_with_options_async(
        self,
        request: main_models.GetExistUserResourceRegionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetExistUserResourceRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_method):
            query['billingMethod'] = request.billing_method
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetExistUserResourceRegion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/userResources/regions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetExistUserResourceRegionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_exist_user_resource_region(
        self,
        request: main_models.GetExistUserResourceRegionRequest,
    ) -> main_models.GetExistUserResourceRegionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_exist_user_resource_region_with_options(request, headers, runtime)

    async def get_exist_user_resource_region_async(
        self,
        request: main_models.GetExistUserResourceRegionRequest,
    ) -> main_models.GetExistUserResourceRegionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_exist_user_resource_region_with_options_async(request, headers, runtime)

    def get_function_info_with_options(
        self,
        project_name: str,
        function_name: str,
        request: main_models.GetFunctionInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetFunctionInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFunctionInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/functions/{DaraURL.percent_encode(function_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFunctionInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_function_info_with_options_async(
        self,
        project_name: str,
        function_name: str,
        request: main_models.GetFunctionInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetFunctionInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFunctionInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/functions/{DaraURL.percent_encode(function_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFunctionInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_function_info(
        self,
        project_name: str,
        function_name: str,
        request: main_models.GetFunctionInfoRequest,
    ) -> main_models.GetFunctionInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_function_info_with_options(project_name, function_name, request, headers, runtime)

    async def get_function_info_async(
        self,
        project_name: str,
        function_name: str,
        request: main_models.GetFunctionInfoRequest,
    ) -> main_models.GetFunctionInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_function_info_with_options_async(project_name, function_name, request, headers, runtime)

    def get_fuxi_sensor_with_options(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetFuxiSensorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetFuxiSensorResponse:
        tmp_req.validate()
        request = main_models.GetFuxiSensorShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFuxiSensor',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/fuxisensor',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFuxiSensorResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_fuxi_sensor_with_options_async(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetFuxiSensorRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetFuxiSensorResponse:
        tmp_req.validate()
        request = main_models.GetFuxiSensorShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFuxiSensor',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/fuxisensor',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFuxiSensorResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_fuxi_sensor(
        self,
        project: str,
        instance: str,
        request: main_models.GetFuxiSensorRequest,
    ) -> main_models.GetFuxiSensorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_fuxi_sensor_with_options(project, instance, request, headers, runtime)

    async def get_fuxi_sensor_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetFuxiSensorRequest,
    ) -> main_models.GetFuxiSensorResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_fuxi_sensor_with_options_async(project, instance, request, headers, runtime)

    def get_if_support_multi_az_with_options(
        self,
        request: main_models.GetIfSupportMultiAzRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIfSupportMultiAzResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetIfSupportMultiAz',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/multiAz/support',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIfSupportMultiAzResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_if_support_multi_az_with_options_async(
        self,
        request: main_models.GetIfSupportMultiAzRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetIfSupportMultiAzResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetIfSupportMultiAz',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/multiAz/support',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIfSupportMultiAzResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_if_support_multi_az(
        self,
        request: main_models.GetIfSupportMultiAzRequest,
    ) -> main_models.GetIfSupportMultiAzResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_if_support_multi_az_with_options(request, headers, runtime)

    async def get_if_support_multi_az_async(
        self,
        request: main_models.GetIfSupportMultiAzRequest,
    ) -> main_models.GetIfSupportMultiAzResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_if_support_multi_az_with_options_async(request, headers, runtime)

    def get_image_with_options(
        self,
        name: str,
        request: main_models.GetImageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_image_with_options_async(
        self,
        name: str,
        request: main_models.GetImageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetImageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_image(
        self,
        name: str,
        request: main_models.GetImageRequest,
    ) -> main_models.GetImageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_image_with_options(name, request, headers, runtime)

    async def get_image_async(
        self,
        name: str,
        request: main_models.GetImageRequest,
    ) -> main_models.GetImageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_image_with_options_async(name, request, headers, runtime)

    def get_job_analyze_quota_distribution_with_options(
        self,
        request: main_models.GetJobAnalyzeQuotaDistributionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobAnalyzeQuotaDistributionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project):
            query['project'] = request.project
        if not DaraCore.is_null(request.quota_nickname):
            query['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.timestamp):
            query['timestamp'] = request.timestamp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobAnalyzeQuotaDistribution',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/analyze/quota/distribution',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobAnalyzeQuotaDistributionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_analyze_quota_distribution_with_options_async(
        self,
        request: main_models.GetJobAnalyzeQuotaDistributionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobAnalyzeQuotaDistributionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project):
            query['project'] = request.project
        if not DaraCore.is_null(request.quota_nickname):
            query['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.timestamp):
            query['timestamp'] = request.timestamp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobAnalyzeQuotaDistribution',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/analyze/quota/distribution',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobAnalyzeQuotaDistributionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_analyze_quota_distribution(
        self,
        request: main_models.GetJobAnalyzeQuotaDistributionRequest,
    ) -> main_models.GetJobAnalyzeQuotaDistributionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_analyze_quota_distribution_with_options(request, headers, runtime)

    async def get_job_analyze_quota_distribution_async(
        self,
        request: main_models.GetJobAnalyzeQuotaDistributionRequest,
    ) -> main_models.GetJobAnalyzeQuotaDistributionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_analyze_quota_distribution_with_options_async(request, headers, runtime)

    def get_job_analyze_quota_usage_with_options(
        self,
        request: main_models.GetJobAnalyzeQuotaUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobAnalyzeQuotaUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project):
            query['project'] = request.project
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobAnalyzeQuotaUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/analyze/quota/usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobAnalyzeQuotaUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_analyze_quota_usage_with_options_async(
        self,
        request: main_models.GetJobAnalyzeQuotaUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobAnalyzeQuotaUsageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project):
            query['project'] = request.project
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobAnalyzeQuotaUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/analyze/quota/usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobAnalyzeQuotaUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_analyze_quota_usage(
        self,
        request: main_models.GetJobAnalyzeQuotaUsageRequest,
    ) -> main_models.GetJobAnalyzeQuotaUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_analyze_quota_usage_with_options(request, headers, runtime)

    async def get_job_analyze_quota_usage_async(
        self,
        request: main_models.GetJobAnalyzeQuotaUsageRequest,
    ) -> main_models.GetJobAnalyzeQuotaUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_analyze_quota_usage_with_options_async(request, headers, runtime)

    def get_job_count_with_options(
        self,
        request: main_models.GetJobCountRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobCountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobCount',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/count',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobCountResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_count_with_options_async(
        self,
        request: main_models.GetJobCountRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobCountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobCount',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/count',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobCountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_count(
        self,
        request: main_models.GetJobCountRequest,
    ) -> main_models.GetJobCountResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_count_with_options(request, headers, runtime)

    async def get_job_count_async(
        self,
        request: main_models.GetJobCountRequest,
    ) -> main_models.GetJobCountResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_count_with_options_async(request, headers, runtime)

    def get_job_info_with_options(
        self,
        instance_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobInfoResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/{DaraURL.percent_encode(instance_id)}/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_info_with_options_async(
        self,
        instance_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobInfoResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/{DaraURL.percent_encode(instance_id)}/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_info(
        self,
        instance_id: str,
    ) -> main_models.GetJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_info_with_options(instance_id, headers, runtime)

    async def get_job_info_async(
        self,
        instance_id: str,
    ) -> main_models.GetJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_info_with_options_async(instance_id, headers, runtime)

    def get_job_log_view_with_options(
        self,
        instance_id: str,
        request: main_models.GetJobLogViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobLogViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobLogView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/{DaraURL.percent_encode(instance_id)}/logView',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobLogViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_log_view_with_options_async(
        self,
        instance_id: str,
        request: main_models.GetJobLogViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobLogViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobLogView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/{DaraURL.percent_encode(instance_id)}/logView',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobLogViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_log_view(
        self,
        instance_id: str,
        request: main_models.GetJobLogViewRequest,
    ) -> main_models.GetJobLogViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_log_view_with_options(instance_id, request, headers, runtime)

    async def get_job_log_view_async(
        self,
        instance_id: str,
        request: main_models.GetJobLogViewRequest,
    ) -> main_models.GetJobLogViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_log_view_with_options_async(instance_id, request, headers, runtime)

    def get_job_resource_usage_with_options(
        self,
        tmp_req: main_models.GetJobResourceUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobResourceUsageResponse:
        tmp_req.validate()
        request = main_models.GetJobResourceUsageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_owner_list):
            request.job_owner_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_owner_list, 'jobOwnerList', 'simple')
        if not DaraCore.is_null(tmp_req.quota_nickname_list):
            request.quota_nickname_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.quota_nickname_list, 'quotaNicknameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.job_owner_list_shrink):
            query['jobOwnerList'] = request.job_owner_list_shrink
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.quota_nickname_list_shrink):
            query['quotaNicknameList'] = request.quota_nickname_list_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobResourceUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/resourceUsage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobResourceUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_resource_usage_with_options_async(
        self,
        tmp_req: main_models.GetJobResourceUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobResourceUsageResponse:
        tmp_req.validate()
        request = main_models.GetJobResourceUsageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_owner_list):
            request.job_owner_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_owner_list, 'jobOwnerList', 'simple')
        if not DaraCore.is_null(tmp_req.quota_nickname_list):
            request.quota_nickname_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.quota_nickname_list, 'quotaNicknameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.job_owner_list_shrink):
            query['jobOwnerList'] = request.job_owner_list_shrink
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.quota_nickname_list_shrink):
            query['quotaNicknameList'] = request.quota_nickname_list_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobResourceUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/resourceUsage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobResourceUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_resource_usage(
        self,
        request: main_models.GetJobResourceUsageRequest,
    ) -> main_models.GetJobResourceUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_resource_usage_with_options(request, headers, runtime)

    async def get_job_resource_usage_async(
        self,
        request: main_models.GetJobResourceUsageRequest,
    ) -> main_models.GetJobResourceUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_resource_usage_with_options_async(request, headers, runtime)

    def get_job_summary_by_pre_compute_with_options(
        self,
        request: main_models.GetJobSummaryByPreComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobSummaryByPreComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'GetJobSummaryByPreCompute',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/summarizeByPreCompute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobSummaryByPreComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_summary_by_pre_compute_with_options_async(
        self,
        request: main_models.GetJobSummaryByPreComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobSummaryByPreComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'GetJobSummaryByPreCompute',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/summarizeByPreCompute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobSummaryByPreComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_summary_by_pre_compute(
        self,
        request: main_models.GetJobSummaryByPreComputeRequest,
    ) -> main_models.GetJobSummaryByPreComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_summary_by_pre_compute_with_options(request, headers, runtime)

    async def get_job_summary_by_pre_compute_async(
        self,
        request: main_models.GetJobSummaryByPreComputeRequest,
    ) -> main_models.GetJobSummaryByPreComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_summary_by_pre_compute_with_options_async(request, headers, runtime)

    def get_livy_server_with_options(
        self,
        livy_server_name: str,
        request: main_models.GetLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLivyServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.refresh_token):
            query['refresh_token'] = request.refresh_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLivyServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_livy_server_with_options_async(
        self,
        livy_server_name: str,
        request: main_models.GetLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLivyServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.refresh_token):
            query['refresh_token'] = request.refresh_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLivyServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_livy_server(
        self,
        livy_server_name: str,
        request: main_models.GetLivyServerRequest,
    ) -> main_models.GetLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_livy_server_with_options(livy_server_name, request, headers, runtime)

    async def get_livy_server_async(
        self,
        livy_server_name: str,
        request: main_models.GetLivyServerRequest,
    ) -> main_models.GetLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_livy_server_with_options_async(livy_server_name, request, headers, runtime)

    def get_logview_download_url_with_options(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLogviewDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.use_vpc_endpoint):
            query['useVpcEndpoint'] = request.use_vpc_endpoint
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLogviewDownloadUrl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLogviewDownloadUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_logview_download_url_with_options_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLogviewDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.use_vpc_endpoint):
            query['useVpcEndpoint'] = request.use_vpc_endpoint
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLogviewDownloadUrl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLogviewDownloadUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_logview_download_url(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewDownloadUrlRequest,
    ) -> main_models.GetLogviewDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_logview_download_url_with_options(project, instance, request, headers, runtime)

    async def get_logview_download_url_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewDownloadUrlRequest,
    ) -> main_models.GetLogviewDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_logview_download_url_with_options_async(project, instance, request, headers, runtime)

    def get_logview_table_download_url_with_options(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewTableDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLogviewTableDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extend_params):
            query['extendParams'] = request.extend_params
        if not DaraCore.is_null(request.use_vpc_endpoint):
            query['useVpcEndpoint'] = request.use_vpc_endpoint
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLogviewTableDownloadUrl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/logviewTable/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLogviewTableDownloadUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_logview_table_download_url_with_options_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewTableDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLogviewTableDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extend_params):
            query['extendParams'] = request.extend_params
        if not DaraCore.is_null(request.use_vpc_endpoint):
            query['useVpcEndpoint'] = request.use_vpc_endpoint
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLogviewTableDownloadUrl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/logviewTable/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLogviewTableDownloadUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_logview_table_download_url(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewTableDownloadUrlRequest,
    ) -> main_models.GetLogviewTableDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_logview_table_download_url_with_options(project, instance, request, headers, runtime)

    async def get_logview_table_download_url_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetLogviewTableDownloadUrlRequest,
    ) -> main_models.GetLogviewTableDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_logview_table_download_url_with_options_async(project, instance, request, headers, runtime)

    def get_materialized_view_with_options(
        self,
        project_name: str,
        name: str,
        request: main_models.GetMaterializedViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaterializedViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaterializedView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaterializedViewResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_materialized_view_with_options_async(
        self,
        project_name: str,
        name: str,
        request: main_models.GetMaterializedViewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaterializedViewResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaterializedView',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaterializedViewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_materialized_view(
        self,
        project_name: str,
        name: str,
        request: main_models.GetMaterializedViewRequest,
    ) -> main_models.GetMaterializedViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_materialized_view_with_options(project_name, name, request, headers, runtime)

    async def get_materialized_view_async(
        self,
        project_name: str,
        name: str,
        request: main_models.GetMaterializedViewRequest,
    ) -> main_models.GetMaterializedViewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_materialized_view_with_options_async(project_name, name, request, headers, runtime)

    def get_materialized_views_utility_with_options(
        self,
        request: main_models.GetMaterializedViewsUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaterializedViewsUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaterializedViewsUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/materializedViewsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaterializedViewsUtilityResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_materialized_views_utility_with_options_async(
        self,
        request: main_models.GetMaterializedViewsUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaterializedViewsUtilityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaterializedViewsUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/materializedViewsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaterializedViewsUtilityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_materialized_views_utility(
        self,
        request: main_models.GetMaterializedViewsUtilityRequest,
    ) -> main_models.GetMaterializedViewsUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_materialized_views_utility_with_options(request, headers, runtime)

    async def get_materialized_views_utility_async(
        self,
        request: main_models.GetMaterializedViewsUtilityRequest,
    ) -> main_models.GetMaterializedViewsUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_materialized_views_utility_with_options_async(request, headers, runtime)

    def get_materialized_views_utility_by_project_with_options(
        self,
        project_name: str,
        request: main_models.GetMaterializedViewsUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaterializedViewsUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaterializedViewsUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViewsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaterializedViewsUtilityByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_materialized_views_utility_by_project_with_options_async(
        self,
        project_name: str,
        request: main_models.GetMaterializedViewsUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMaterializedViewsUtilityByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMaterializedViewsUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViewsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMaterializedViewsUtilityByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_materialized_views_utility_by_project(
        self,
        project_name: str,
        request: main_models.GetMaterializedViewsUtilityByProjectRequest,
    ) -> main_models.GetMaterializedViewsUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_materialized_views_utility_by_project_with_options(project_name, request, headers, runtime)

    async def get_materialized_views_utility_by_project_async(
        self,
        project_name: str,
        request: main_models.GetMaterializedViewsUtilityByProjectRequest,
    ) -> main_models.GetMaterializedViewsUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_materialized_views_utility_by_project_with_options_async(project_name, request, headers, runtime)

    def get_matrix_by_parser_type_and_id_with_options(
        self,
        project: str,
        instance: str,
        parser_type: str,
        matrix_item: str,
        tmp_req: main_models.GetMatrixByParserTypeAndIdRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMatrixByParserTypeAndIdResponse:
        tmp_req.validate()
        request = main_models.GetMatrixByParserTypeAndIdShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMatrixByParserTypeAndId',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/type/{DaraURL.percent_encode(parser_type)}/matrix/{DaraURL.percent_encode(matrix_item)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMatrixByParserTypeAndIdResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_matrix_by_parser_type_and_id_with_options_async(
        self,
        project: str,
        instance: str,
        parser_type: str,
        matrix_item: str,
        tmp_req: main_models.GetMatrixByParserTypeAndIdRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMatrixByParserTypeAndIdResponse:
        tmp_req.validate()
        request = main_models.GetMatrixByParserTypeAndIdShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMatrixByParserTypeAndId',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/type/{DaraURL.percent_encode(parser_type)}/matrix/{DaraURL.percent_encode(matrix_item)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMatrixByParserTypeAndIdResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_matrix_by_parser_type_and_id(
        self,
        project: str,
        instance: str,
        parser_type: str,
        matrix_item: str,
        request: main_models.GetMatrixByParserTypeAndIdRequest,
    ) -> main_models.GetMatrixByParserTypeAndIdResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_matrix_by_parser_type_and_id_with_options(project, instance, parser_type, matrix_item, request, headers, runtime)

    async def get_matrix_by_parser_type_and_id_async(
        self,
        project: str,
        instance: str,
        parser_type: str,
        matrix_item: str,
        request: main_models.GetMatrixByParserTypeAndIdRequest,
    ) -> main_models.GetMatrixByParserTypeAndIdResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_matrix_by_parser_type_and_id_with_options_async(project, instance, parser_type, matrix_item, request, headers, runtime)

    def get_metric_with_options(
        self,
        category: str,
        metric: str,
        request: main_models.GetMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.period):
            query['period'] = request.period
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.select_info):
            query['selectInfo'] = request.select_info
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/metric/{DaraURL.percent_encode(category)}/{DaraURL.percent_encode(metric)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMetricResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_metric_with_options_async(
        self,
        category: str,
        metric: str,
        request: main_models.GetMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.period):
            query['period'] = request.period
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.select_info):
            query['selectInfo'] = request.select_info
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/metric/{DaraURL.percent_encode(category)}/{DaraURL.percent_encode(metric)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMetricResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_metric(
        self,
        category: str,
        metric: str,
        request: main_models.GetMetricRequest,
    ) -> main_models.GetMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_metric_with_options(category, metric, request, headers, runtime)

    async def get_metric_async(
        self,
        category: str,
        metric: str,
        request: main_models.GetMetricRequest,
    ) -> main_models.GetMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_metric_with_options_async(category, metric, request, headers, runtime)

    def get_mms_async_task_with_options(
        self,
        source_id: str,
        async_task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsAsyncTaskResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsAsyncTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/asyncTasks/{DaraURL.percent_encode(async_task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsAsyncTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_async_task_with_options_async(
        self,
        source_id: str,
        async_task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsAsyncTaskResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsAsyncTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/asyncTasks/{DaraURL.percent_encode(async_task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsAsyncTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_async_task(
        self,
        source_id: str,
        async_task_id: str,
    ) -> main_models.GetMmsAsyncTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_async_task_with_options(source_id, async_task_id, headers, runtime)

    async def get_mms_async_task_async(
        self,
        source_id: str,
        async_task_id: str,
    ) -> main_models.GetMmsAsyncTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_async_task_with_options_async(source_id, async_task_id, headers, runtime)

    def get_mms_data_source_with_options(
        self,
        source_id: str,
        request: main_models.GetMmsDataSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsDataSourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.with_config):
            query['withConfig'] = request.with_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsDataSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_data_source_with_options_async(
        self,
        source_id: str,
        request: main_models.GetMmsDataSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsDataSourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.with_config):
            query['withConfig'] = request.with_config
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsDataSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_data_source(
        self,
        source_id: str,
        request: main_models.GetMmsDataSourceRequest,
    ) -> main_models.GetMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_data_source_with_options(source_id, request, headers, runtime)

    async def get_mms_data_source_async(
        self,
        source_id: str,
        request: main_models.GetMmsDataSourceRequest,
    ) -> main_models.GetMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_data_source_with_options_async(source_id, request, headers, runtime)

    def get_mms_db_with_options(
        self,
        source_id: str,
        db_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsDbResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsDb',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/dbs/{DaraURL.percent_encode(db_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsDbResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_db_with_options_async(
        self,
        source_id: str,
        db_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsDbResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsDb',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/dbs/{DaraURL.percent_encode(db_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsDbResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_db(
        self,
        source_id: str,
        db_id: str,
    ) -> main_models.GetMmsDbResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_db_with_options(source_id, db_id, headers, runtime)

    async def get_mms_db_async(
        self,
        source_id: str,
        db_id: str,
    ) -> main_models.GetMmsDbResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_db_with_options_async(source_id, db_id, headers, runtime)

    def get_mms_fetch_metadata_job_with_options(
        self,
        source_id: str,
        scan_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsFetchMetadataJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsFetchMetadataJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/scans/{DaraURL.percent_encode(scan_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsFetchMetadataJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_fetch_metadata_job_with_options_async(
        self,
        source_id: str,
        scan_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsFetchMetadataJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsFetchMetadataJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/scans/{DaraURL.percent_encode(scan_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsFetchMetadataJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_fetch_metadata_job(
        self,
        source_id: str,
        scan_id: str,
    ) -> main_models.GetMmsFetchMetadataJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_fetch_metadata_job_with_options(source_id, scan_id, headers, runtime)

    async def get_mms_fetch_metadata_job_async(
        self,
        source_id: str,
        scan_id: str,
    ) -> main_models.GetMmsFetchMetadataJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_fetch_metadata_job_with_options_async(source_id, scan_id, headers, runtime)

    def get_mms_job_with_options(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_job_with_options_async(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_job(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.GetMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_job_with_options(source_id, job_id, headers, runtime)

    async def get_mms_job_async(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.GetMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_job_with_options_async(source_id, job_id, headers, runtime)

    def get_mms_network_bandwidth_with_options(
        self,
        request: main_models.GetMmsNetworkBandwidthRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsNetworkBandwidthResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.networklink):
            query['networklink'] = request.networklink
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMmsNetworkBandwidth',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/observation/networkBandwidth',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsNetworkBandwidthResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_network_bandwidth_with_options_async(
        self,
        request: main_models.GetMmsNetworkBandwidthRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsNetworkBandwidthResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.networklink):
            query['networklink'] = request.networklink
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMmsNetworkBandwidth',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/observation/networkBandwidth',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsNetworkBandwidthResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_network_bandwidth(
        self,
        request: main_models.GetMmsNetworkBandwidthRequest,
    ) -> main_models.GetMmsNetworkBandwidthResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_network_bandwidth_with_options(request, headers, runtime)

    async def get_mms_network_bandwidth_async(
        self,
        request: main_models.GetMmsNetworkBandwidthRequest,
    ) -> main_models.GetMmsNetworkBandwidthResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_network_bandwidth_with_options_async(request, headers, runtime)

    def get_mms_partition_with_options(
        self,
        source_id: str,
        partition_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsPartitionResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsPartition',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/partitions/{DaraURL.percent_encode(partition_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsPartitionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_partition_with_options_async(
        self,
        source_id: str,
        partition_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsPartitionResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsPartition',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/partitions/{DaraURL.percent_encode(partition_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsPartitionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_partition(
        self,
        source_id: str,
        partition_id: str,
    ) -> main_models.GetMmsPartitionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_partition_with_options(source_id, partition_id, headers, runtime)

    async def get_mms_partition_async(
        self,
        source_id: str,
        partition_id: str,
    ) -> main_models.GetMmsPartitionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_partition_with_options_async(source_id, partition_id, headers, runtime)

    def get_mms_table_with_options(
        self,
        source_id: str,
        table_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsTableResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsTable',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables/{DaraURL.percent_encode(table_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsTableResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_table_with_options_async(
        self,
        source_id: str,
        table_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsTableResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsTable',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables/{DaraURL.percent_encode(table_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsTableResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_table(
        self,
        source_id: str,
        table_id: str,
    ) -> main_models.GetMmsTableResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_table_with_options(source_id, table_id, headers, runtime)

    async def get_mms_table_async(
        self,
        source_id: str,
        table_id: str,
    ) -> main_models.GetMmsTableResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_table_with_options_async(source_id, table_id, headers, runtime)

    def get_mms_task_with_options(
        self,
        source_id: str,
        task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsTaskResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_task_with_options_async(
        self,
        source_id: str,
        task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsTaskResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks/{DaraURL.percent_encode(task_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_task(
        self,
        source_id: str,
        task_id: str,
    ) -> main_models.GetMmsTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_task_with_options(source_id, task_id, headers, runtime)

    async def get_mms_task_async(
        self,
        source_id: str,
        task_id: str,
    ) -> main_models.GetMmsTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_task_with_options_async(source_id, task_id, headers, runtime)

    def get_mms_timer_with_options(
        self,
        source_id: str,
        timer_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsTimerResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsTimerResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mms_timer_with_options_async(
        self,
        source_id: str,
        timer_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMmsTimerResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMmsTimerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mms_timer(
        self,
        source_id: str,
        timer_id: str,
    ) -> main_models.GetMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mms_timer_with_options(source_id, timer_id, headers, runtime)

    async def get_mms_timer_async(
        self,
        source_id: str,
        timer_id: str,
    ) -> main_models.GetMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mms_timer_with_options_async(source_id, timer_id, headers, runtime)

    def get_mv_recommendation_with_options(
        self,
        id: str,
        request: main_models.GetMvRecommendationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMvRecommendationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMvRecommendation',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/mvRecommendations/{DaraURL.percent_encode(id)}/projects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMvRecommendationResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mv_recommendation_with_options_async(
        self,
        id: str,
        request: main_models.GetMvRecommendationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMvRecommendationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMvRecommendation',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/mvRecommendations/{DaraURL.percent_encode(id)}/projects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMvRecommendationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mv_recommendation(
        self,
        id: str,
        request: main_models.GetMvRecommendationRequest,
    ) -> main_models.GetMvRecommendationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mv_recommendation_with_options(id, request, headers, runtime)

    async def get_mv_recommendation_async(
        self,
        id: str,
        request: main_models.GetMvRecommendationRequest,
    ) -> main_models.GetMvRecommendationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mv_recommendation_with_options_async(id, request, headers, runtime)

    def get_mv_recommendations_utility_with_options(
        self,
        request: main_models.GetMvRecommendationsUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMvRecommendationsUtilityResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMvRecommendationsUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/mvRecommendationsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMvRecommendationsUtilityResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mv_recommendations_utility_with_options_async(
        self,
        request: main_models.GetMvRecommendationsUtilityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMvRecommendationsUtilityResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMvRecommendationsUtility',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/mvRecommendationsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMvRecommendationsUtilityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mv_recommendations_utility(
        self,
        request: main_models.GetMvRecommendationsUtilityRequest,
    ) -> main_models.GetMvRecommendationsUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mv_recommendations_utility_with_options(request, headers, runtime)

    async def get_mv_recommendations_utility_async(
        self,
        request: main_models.GetMvRecommendationsUtilityRequest,
    ) -> main_models.GetMvRecommendationsUtilityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mv_recommendations_utility_with_options_async(request, headers, runtime)

    def get_mv_recommendations_utility_by_project_with_options(
        self,
        project_name: str,
        request: main_models.GetMvRecommendationsUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMvRecommendationsUtilityByProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMvRecommendationsUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/mvRecommendationsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMvRecommendationsUtilityByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mv_recommendations_utility_by_project_with_options_async(
        self,
        project_name: str,
        request: main_models.GetMvRecommendationsUtilityByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMvRecommendationsUtilityByProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetMvRecommendationsUtilityByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/mvRecommendationsUtility',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMvRecommendationsUtilityByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mv_recommendations_utility_by_project(
        self,
        project_name: str,
        request: main_models.GetMvRecommendationsUtilityByProjectRequest,
    ) -> main_models.GetMvRecommendationsUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_mv_recommendations_utility_by_project_with_options(project_name, request, headers, runtime)

    async def get_mv_recommendations_utility_by_project_async(
        self,
        project_name: str,
        request: main_models.GetMvRecommendationsUtilityByProjectRequest,
    ) -> main_models.GetMvRecommendationsUtilityByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_mv_recommendations_utility_by_project_with_options_async(project_name, request, headers, runtime)

    def get_network_link_with_options(
        self,
        network_link_name: str,
        request: main_models.GetNetworkLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetNetworkLinkResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetNetworkLink',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks/{DaraURL.percent_encode(network_link_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetNetworkLinkResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_network_link_with_options_async(
        self,
        network_link_name: str,
        request: main_models.GetNetworkLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetNetworkLinkResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetNetworkLink',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks/{DaraURL.percent_encode(network_link_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetNetworkLinkResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_network_link(
        self,
        network_link_name: str,
        request: main_models.GetNetworkLinkRequest,
    ) -> main_models.GetNetworkLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_network_link_with_options(network_link_name, request, headers, runtime)

    async def get_network_link_async(
        self,
        network_link_name: str,
        request: main_models.GetNetworkLinkRequest,
    ) -> main_models.GetNetworkLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_network_link_with_options_async(network_link_name, request, headers, runtime)

    def get_operation_history_with_options(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetOperationHistoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOperationHistoryResponse:
        tmp_req.validate()
        request = main_models.GetOperationHistoryShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOperationHistory',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/operationHistory',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOperationHistoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_operation_history_with_options_async(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetOperationHistoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetOperationHistoryResponse:
        tmp_req.validate()
        request = main_models.GetOperationHistoryShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetOperationHistory',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/operationHistory',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetOperationHistoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_operation_history(
        self,
        project: str,
        instance: str,
        request: main_models.GetOperationHistoryRequest,
    ) -> main_models.GetOperationHistoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_operation_history_with_options(project, instance, request, headers, runtime)

    async def get_operation_history_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetOperationHistoryRequest,
    ) -> main_models.GetOperationHistoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_operation_history_with_options_async(project, instance, request, headers, runtime)

    def get_package_with_options(
        self,
        project_name: str,
        package_name: str,
        request: main_models.GetPackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPackageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_project):
            query['sourceProject'] = request.source_project
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages/{DaraURL.percent_encode(package_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPackageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_package_with_options_async(
        self,
        project_name: str,
        package_name: str,
        request: main_models.GetPackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPackageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.source_project):
            query['sourceProject'] = request.source_project
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages/{DaraURL.percent_encode(package_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPackageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_package(
        self,
        project_name: str,
        package_name: str,
        request: main_models.GetPackageRequest,
    ) -> main_models.GetPackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_package_with_options(project_name, package_name, request, headers, runtime)

    async def get_package_async(
        self,
        project_name: str,
        package_name: str,
        request: main_models.GetPackageRequest,
    ) -> main_models.GetPackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_package_with_options_async(project_name, package_name, request, headers, runtime)

    def get_periodic_task_with_options(
        self,
        project: str,
        name: str,
        request: main_models.GetPeriodicTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPeriodicTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPeriodicTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/periodicTasks/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPeriodicTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_periodic_task_with_options_async(
        self,
        project: str,
        name: str,
        request: main_models.GetPeriodicTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetPeriodicTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPeriodicTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/periodicTasks/{DaraURL.percent_encode(name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPeriodicTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_periodic_task(
        self,
        project: str,
        name: str,
        request: main_models.GetPeriodicTaskRequest,
    ) -> main_models.GetPeriodicTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_periodic_task_with_options(project, name, request, headers, runtime)

    async def get_periodic_task_async(
        self,
        project: str,
        name: str,
        request: main_models.GetPeriodicTaskRequest,
    ) -> main_models.GetPeriodicTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_periodic_task_with_options_async(project, name, request, headers, runtime)

    def get_progress_with_options(
        self,
        request: main_models.GetProgressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetProgress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/observation/progress',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProgressResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_progress_with_options_async(
        self,
        request: main_models.GetProgressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetProgress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/observation/progress',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProgressResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_progress(
        self,
        request: main_models.GetProgressRequest,
    ) -> main_models.GetProgressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_progress_with_options(request, headers, runtime)

    async def get_progress_async(
        self,
        request: main_models.GetProgressRequest,
    ) -> main_models.GetProgressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_progress_with_options_async(request, headers, runtime)

    def get_project_with_options(
        self,
        project_name: str,
        request: main_models.GetProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.verbose):
            query['verbose'] = request.verbose
        if not DaraCore.is_null(request.with_quota_product_type):
            query['withQuotaProductType'] = request.with_quota_product_type
        if not DaraCore.is_null(request.with_storage_tier_info):
            query['withStorageTierInfo'] = request.with_storage_tier_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_project_with_options_async(
        self,
        project_name: str,
        request: main_models.GetProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.verbose):
            query['verbose'] = request.verbose
        if not DaraCore.is_null(request.with_quota_product_type):
            query['withQuotaProductType'] = request.with_quota_product_type
        if not DaraCore.is_null(request.with_storage_tier_info):
            query['withStorageTierInfo'] = request.with_storage_tier_info
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_project(
        self,
        project_name: str,
        request: main_models.GetProjectRequest,
    ) -> main_models.GetProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_project_with_options(project_name, request, headers, runtime)

    async def get_project_async(
        self,
        project_name: str,
        request: main_models.GetProjectRequest,
    ) -> main_models.GetProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_project_with_options_async(project_name, request, headers, runtime)

    def get_quota_with_options(
        self,
        nickname: str,
        request: main_models.GetQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ak_proven):
            query['AkProven'] = request.ak_proven
        if not DaraCore.is_null(request.mock):
            query['mock'] = request.mock
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_quota_with_options_async(
        self,
        nickname: str,
        request: main_models.GetQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ak_proven):
            query['AkProven'] = request.ak_proven
        if not DaraCore.is_null(request.mock):
            query['mock'] = request.mock
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_quota(
        self,
        nickname: str,
        request: main_models.GetQuotaRequest,
    ) -> main_models.GetQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_quota_with_options(nickname, request, headers, runtime)

    async def get_quota_async(
        self,
        nickname: str,
        request: main_models.GetQuotaRequest,
    ) -> main_models.GetQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_quota_with_options_async(nickname, request, headers, runtime)

    def get_quota_plan_with_options(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.GetQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans/{DaraURL.percent_encode(plan_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_quota_plan_with_options_async(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.GetQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans/{DaraURL.percent_encode(plan_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_quota_plan(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.GetQuotaPlanRequest,
    ) -> main_models.GetQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_quota_plan_with_options(nickname, plan_name, request, headers, runtime)

    async def get_quota_plan_async(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.GetQuotaPlanRequest,
    ) -> main_models.GetQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_quota_plan_with_options_async(nickname, plan_name, request, headers, runtime)

    def get_quota_routing_rule_with_options(
        self,
        rule_name: str,
        request: main_models.GetQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules/{DaraURL.percent_encode(rule_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaRoutingRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_quota_routing_rule_with_options_async(
        self,
        rule_name: str,
        request: main_models.GetQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules/{DaraURL.percent_encode(rule_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaRoutingRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_quota_routing_rule(
        self,
        rule_name: str,
        request: main_models.GetQuotaRoutingRuleRequest,
    ) -> main_models.GetQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_quota_routing_rule_with_options(rule_name, request, headers, runtime)

    async def get_quota_routing_rule_async(
        self,
        rule_name: str,
        request: main_models.GetQuotaRoutingRuleRequest,
    ) -> main_models.GetQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_quota_routing_rule_with_options_async(rule_name, request, headers, runtime)

    def get_quota_schedule_with_options(
        self,
        nickname: str,
        request: main_models.GetQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.display_timezone):
            query['displayTimezone'] = request.display_timezone
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/schedule',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_quota_schedule_with_options_async(
        self,
        nickname: str,
        request: main_models.GetQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.display_timezone):
            query['displayTimezone'] = request.display_timezone
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/schedule',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_quota_schedule(
        self,
        nickname: str,
        request: main_models.GetQuotaScheduleRequest,
    ) -> main_models.GetQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_quota_schedule_with_options(nickname, request, headers, runtime)

    async def get_quota_schedule_async(
        self,
        nickname: str,
        request: main_models.GetQuotaScheduleRequest,
    ) -> main_models.GetQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_quota_schedule_with_options_async(nickname, request, headers, runtime)

    def get_quota_usage_with_options(
        self,
        nickname: str,
        tmp_req: main_models.GetQuotaUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaUsageResponse:
        tmp_req.validate()
        request = main_models.GetQuotaUsageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.plot_types):
            request.plot_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.plot_types, 'plotTypes', 'simple')
        if not DaraCore.is_null(tmp_req.y_axis_types):
            request.y_axis_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.y_axis_types, 'yAxisTypes', 'simple')
        query = {}
        if not DaraCore.is_null(request.agg_method):
            query['aggMethod'] = request.agg_method
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.plot_types_shrink):
            query['plotTypes'] = request.plot_types_shrink
        if not DaraCore.is_null(request.product_id):
            query['productId'] = request.product_id
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sub_quota_nickname):
            query['subQuotaNickname'] = request.sub_quota_nickname
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.y_axis_types_shrink):
            query['yAxisTypes'] = request.y_axis_types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_quota_usage_with_options_async(
        self,
        nickname: str,
        tmp_req: main_models.GetQuotaUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetQuotaUsageResponse:
        tmp_req.validate()
        request = main_models.GetQuotaUsageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.plot_types):
            request.plot_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.plot_types, 'plotTypes', 'simple')
        if not DaraCore.is_null(tmp_req.y_axis_types):
            request.y_axis_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.y_axis_types, 'yAxisTypes', 'simple')
        query = {}
        if not DaraCore.is_null(request.agg_method):
            query['aggMethod'] = request.agg_method
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.plot_types_shrink):
            query['plotTypes'] = request.plot_types_shrink
        if not DaraCore.is_null(request.product_id):
            query['productId'] = request.product_id
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sub_quota_nickname):
            query['subQuotaNickname'] = request.sub_quota_nickname
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.y_axis_types_shrink):
            query['yAxisTypes'] = request.y_axis_types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetQuotaUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetQuotaUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_quota_usage(
        self,
        nickname: str,
        request: main_models.GetQuotaUsageRequest,
    ) -> main_models.GetQuotaUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_quota_usage_with_options(nickname, request, headers, runtime)

    async def get_quota_usage_async(
        self,
        nickname: str,
        request: main_models.GetQuotaUsageRequest,
    ) -> main_models.GetQuotaUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_quota_usage_with_options_async(nickname, request, headers, runtime)

    def get_resource_info_with_options(
        self,
        project_name: str,
        resource_name: str,
        request: main_models.GetResourceInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/resources/{DaraURL.percent_encode(resource_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_info_with_options_async(
        self,
        project_name: str,
        resource_name: str,
        request: main_models.GetResourceInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/resources/{DaraURL.percent_encode(resource_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_info(
        self,
        project_name: str,
        resource_name: str,
        request: main_models.GetResourceInfoRequest,
    ) -> main_models.GetResourceInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_resource_info_with_options(project_name, resource_name, request, headers, runtime)

    async def get_resource_info_async(
        self,
        project_name: str,
        resource_name: str,
        request: main_models.GetResourceInfoRequest,
    ) -> main_models.GetResourceInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_resource_info_with_options_async(project_name, resource_name, request, headers, runtime)

    def get_role_acl_with_options(
        self,
        project_name: str,
        role_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRoleAclResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRoleAcl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/roleAcl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRoleAclResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_role_acl_with_options_async(
        self,
        project_name: str,
        role_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRoleAclResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRoleAcl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/roleAcl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRoleAclResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_role_acl(
        self,
        project_name: str,
        role_name: str,
    ) -> main_models.GetRoleAclResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_role_acl_with_options(project_name, role_name, headers, runtime)

    async def get_role_acl_async(
        self,
        project_name: str,
        role_name: str,
    ) -> main_models.GetRoleAclResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_role_acl_with_options_async(project_name, role_name, headers, runtime)

    def get_role_acl_on_object_with_options(
        self,
        project_name: str,
        role_name: str,
        request: main_models.GetRoleAclOnObjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRoleAclOnObjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.object_name):
            query['objectName'] = request.object_name
        if not DaraCore.is_null(request.object_type):
            query['objectType'] = request.object_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRoleAclOnObject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/acl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRoleAclOnObjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_role_acl_on_object_with_options_async(
        self,
        project_name: str,
        role_name: str,
        request: main_models.GetRoleAclOnObjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRoleAclOnObjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.object_name):
            query['objectName'] = request.object_name
        if not DaraCore.is_null(request.object_type):
            query['objectType'] = request.object_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRoleAclOnObject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/acl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRoleAclOnObjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_role_acl_on_object(
        self,
        project_name: str,
        role_name: str,
        request: main_models.GetRoleAclOnObjectRequest,
    ) -> main_models.GetRoleAclOnObjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_role_acl_on_object_with_options(project_name, role_name, request, headers, runtime)

    async def get_role_acl_on_object_async(
        self,
        project_name: str,
        role_name: str,
        request: main_models.GetRoleAclOnObjectRequest,
    ) -> main_models.GetRoleAclOnObjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_role_acl_on_object_with_options_async(project_name, role_name, request, headers, runtime)

    def get_role_policy_with_options(
        self,
        project_name: str,
        role_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRolePolicyResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRolePolicy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/policy',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRolePolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_role_policy_with_options_async(
        self,
        project_name: str,
        role_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRolePolicyResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRolePolicy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/policy',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRolePolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_role_policy(
        self,
        project_name: str,
        role_name: str,
    ) -> main_models.GetRolePolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_role_policy_with_options(project_name, role_name, headers, runtime)

    async def get_role_policy_async(
        self,
        project_name: str,
        role_name: str,
    ) -> main_models.GetRolePolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_role_policy_with_options_async(project_name, role_name, headers, runtime)

    def get_running_jobs_with_options(
        self,
        tmp_req: main_models.GetRunningJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRunningJobsResponse:
        tmp_req.validate()
        request = main_models.GetRunningJobsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_owner_list):
            request.job_owner_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_owner_list, 'jobOwnerList', 'simple')
        if not DaraCore.is_null(tmp_req.quota_nickname_list):
            request.quota_nickname_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.quota_nickname_list, 'quotaNicknameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.job_owner_list_shrink):
            query['jobOwnerList'] = request.job_owner_list_shrink
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.quota_nickname_list_shrink):
            query['quotaNicknameList'] = request.quota_nickname_list_shrink
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRunningJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/runningJobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRunningJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_running_jobs_with_options_async(
        self,
        tmp_req: main_models.GetRunningJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRunningJobsResponse:
        tmp_req.validate()
        request = main_models.GetRunningJobsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.job_owner_list):
            request.job_owner_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_owner_list, 'jobOwnerList', 'simple')
        if not DaraCore.is_null(tmp_req.quota_nickname_list):
            request.quota_nickname_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.quota_nickname_list, 'quotaNicknameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.job_owner_list_shrink):
            query['jobOwnerList'] = request.job_owner_list_shrink
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.quota_nickname_list_shrink):
            query['quotaNicknameList'] = request.quota_nickname_list_shrink
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRunningJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/runningJobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRunningJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_running_jobs(
        self,
        request: main_models.GetRunningJobsRequest,
    ) -> main_models.GetRunningJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_running_jobs_with_options(request, headers, runtime)

    async def get_running_jobs_async(
        self,
        request: main_models.GetRunningJobsRequest,
    ) -> main_models.GetRunningJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_running_jobs_with_options_async(request, headers, runtime)

    def get_sqljob_diagnosis_with_options(
        self,
        request: main_models.GetSQLJobDiagnosisRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSQLJobDiagnosisResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_insight_id):
            query['jobInsightId'] = request.job_insight_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSQLJobDiagnosis',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobinsight/sql',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSQLJobDiagnosisResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_sqljob_diagnosis_with_options_async(
        self,
        request: main_models.GetSQLJobDiagnosisRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSQLJobDiagnosisResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_insight_id):
            query['jobInsightId'] = request.job_insight_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSQLJobDiagnosis',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobinsight/sql',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSQLJobDiagnosisResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_sqljob_diagnosis(
        self,
        request: main_models.GetSQLJobDiagnosisRequest,
    ) -> main_models.GetSQLJobDiagnosisResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_sqljob_diagnosis_with_options(request, headers, runtime)

    async def get_sqljob_diagnosis_async(
        self,
        request: main_models.GetSQLJobDiagnosisRequest,
    ) -> main_models.GetSQLJobDiagnosisResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_sqljob_diagnosis_with_options_async(request, headers, runtime)

    def get_spark_session_with_options(
        self,
        ticket_id: str,
        request: main_models.GetSparkSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSparkSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSparkSession',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/sparksessions/{DaraURL.percent_encode(ticket_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSparkSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_spark_session_with_options_async(
        self,
        ticket_id: str,
        request: main_models.GetSparkSessionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSparkSessionResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSparkSession',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/sparksessions/{DaraURL.percent_encode(ticket_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSparkSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_spark_session(
        self,
        ticket_id: str,
        request: main_models.GetSparkSessionRequest,
    ) -> main_models.GetSparkSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_spark_session_with_options(ticket_id, request, headers, runtime)

    async def get_spark_session_async(
        self,
        ticket_id: str,
        request: main_models.GetSparkSessionRequest,
    ) -> main_models.GetSparkSessionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_spark_session_with_options_async(ticket_id, request, headers, runtime)

    def get_speed_with_options(
        self,
        request: main_models.GetSpeedRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSpeedResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end):
            query['end'] = request.end
        if not DaraCore.is_null(request.interval):
            query['interval'] = request.interval
        if not DaraCore.is_null(request.start):
            query['start'] = request.start
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSpeed',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/observation/speed',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSpeedResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_speed_with_options_async(
        self,
        request: main_models.GetSpeedRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSpeedResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end):
            query['end'] = request.end
        if not DaraCore.is_null(request.interval):
            query['interval'] = request.interval
        if not DaraCore.is_null(request.start):
            query['start'] = request.start
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSpeed',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/observation/speed',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSpeedResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_speed(
        self,
        request: main_models.GetSpeedRequest,
    ) -> main_models.GetSpeedResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_speed_with_options(request, headers, runtime)

    async def get_speed_async(
        self,
        request: main_models.GetSpeedRequest,
    ) -> main_models.GetSpeedResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_speed_with_options_async(request, headers, runtime)

    def get_storage_amount_summary_with_options(
        self,
        request: main_models.GetStorageAmountSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageAmountSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageAmountSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/amount',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageAmountSummaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_amount_summary_with_options_async(
        self,
        request: main_models.GetStorageAmountSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageAmountSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageAmountSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/amount',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageAmountSummaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_amount_summary(
        self,
        request: main_models.GetStorageAmountSummaryRequest,
    ) -> main_models.GetStorageAmountSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_amount_summary_with_options(request, headers, runtime)

    async def get_storage_amount_summary_async(
        self,
        request: main_models.GetStorageAmountSummaryRequest,
    ) -> main_models.GetStorageAmountSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_amount_summary_with_options_async(request, headers, runtime)

    def get_storage_size_summary_with_options(
        self,
        request: main_models.GetStorageSizeSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSizeSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSizeSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/size',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSizeSummaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_size_summary_with_options_async(
        self,
        request: main_models.GetStorageSizeSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSizeSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSizeSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/size',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSizeSummaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_size_summary(
        self,
        request: main_models.GetStorageSizeSummaryRequest,
    ) -> main_models.GetStorageSizeSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_size_summary_with_options(request, headers, runtime)

    async def get_storage_size_summary_async(
        self,
        request: main_models.GetStorageSizeSummaryRequest,
    ) -> main_models.GetStorageSizeSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_size_summary_with_options_async(request, headers, runtime)

    def get_storage_suggestion_with_options(
        self,
        request: main_models.GetStorageSuggestionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_prefix):
            query['projectPrefix'] = request.project_prefix
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_suggestion_with_options_async(
        self,
        request: main_models.GetStorageSuggestionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_prefix):
            query['projectPrefix'] = request.project_prefix
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_suggestion(
        self,
        request: main_models.GetStorageSuggestionRequest,
    ) -> main_models.GetStorageSuggestionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_suggestion_with_options(request, headers, runtime)

    async def get_storage_suggestion_async(
        self,
        request: main_models.GetStorageSuggestionRequest,
    ) -> main_models.GetStorageSuggestionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_suggestion_with_options_async(request, headers, runtime)

    def get_storage_suggestion_by_project_with_options(
        self,
        project: str,
        request: main_models.GetStorageSuggestionByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.suggest_type):
            query['suggestType'] = request.suggest_type
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_suggestion_by_project_with_options_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.suggest_type):
            query['suggestType'] = request.suggest_type
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_suggestion_by_project(
        self,
        project: str,
        request: main_models.GetStorageSuggestionByProjectRequest,
    ) -> main_models.GetStorageSuggestionByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_suggestion_by_project_with_options(project, request, headers, runtime)

    async def get_storage_suggestion_by_project_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionByProjectRequest,
    ) -> main_models.GetStorageSuggestionByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_suggestion_by_project_with_options_async(project, request, headers, runtime)

    def get_storage_suggestion_download_url_with_options(
        self,
        project: str,
        request: main_models.GetStorageSuggestionDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.day_to_long_term):
            query['dayToLongTerm'] = request.day_to_long_term
        if not DaraCore.is_null(request.day_to_low_frequency):
            query['dayToLowFrequency'] = request.day_to_low_frequency
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.suggest_type):
            query['suggestType'] = request.suggest_type
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        if not DaraCore.is_null(request.use_vpc_endpoint):
            query['useVpcEndpoint'] = request.use_vpc_endpoint
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionDownloadUrl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionDownloadUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_suggestion_download_url_with_options_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionDownloadUrlRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionDownloadUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.day_to_long_term):
            query['dayToLongTerm'] = request.day_to_long_term
        if not DaraCore.is_null(request.day_to_low_frequency):
            query['dayToLowFrequency'] = request.day_to_low_frequency
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.suggest_type):
            query['suggestType'] = request.suggest_type
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        if not DaraCore.is_null(request.use_vpc_endpoint):
            query['useVpcEndpoint'] = request.use_vpc_endpoint
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionDownloadUrl',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/downloadUrl',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionDownloadUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_suggestion_download_url(
        self,
        project: str,
        request: main_models.GetStorageSuggestionDownloadUrlRequest,
    ) -> main_models.GetStorageSuggestionDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_suggestion_download_url_with_options(project, request, headers, runtime)

    async def get_storage_suggestion_download_url_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionDownloadUrlRequest,
    ) -> main_models.GetStorageSuggestionDownloadUrlResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_suggestion_download_url_with_options_async(project, request, headers, runtime)

    def get_storage_suggestion_estimate_info_with_options(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionEstimateInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.day_to_long_term):
            query['dayToLongTerm'] = request.day_to_long_term
        if not DaraCore.is_null(request.day_to_low_frequency):
            query['dayToLowFrequency'] = request.day_to_low_frequency
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.suggest_type):
            query['suggestType'] = request.suggest_type
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionEstimateInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/estimateInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionEstimateInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_suggestion_estimate_info_with_options_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionEstimateInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.day_to_long_term):
            query['dayToLongTerm'] = request.day_to_long_term
        if not DaraCore.is_null(request.day_to_low_frequency):
            query['dayToLowFrequency'] = request.day_to_low_frequency
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.suggest_type):
            query['suggestType'] = request.suggest_type
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionEstimateInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/estimateInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionEstimateInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_suggestion_estimate_info(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateInfoRequest,
    ) -> main_models.GetStorageSuggestionEstimateInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_suggestion_estimate_info_with_options(project, request, headers, runtime)

    async def get_storage_suggestion_estimate_info_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateInfoRequest,
    ) -> main_models.GetStorageSuggestionEstimateInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_suggestion_estimate_info_with_options_async(project, request, headers, runtime)

    def get_storage_suggestion_estimate_summary_with_options(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionEstimateSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.day_to_long_term):
            query['dayToLongTerm'] = request.day_to_long_term
        if not DaraCore.is_null(request.day_to_low_frequency):
            query['dayToLowFrequency'] = request.day_to_low_frequency
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionEstimateSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/estimateSummary',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionEstimateSummaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_suggestion_estimate_summary_with_options_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionEstimateSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.day_to_long_term):
            query['dayToLongTerm'] = request.day_to_long_term
        if not DaraCore.is_null(request.day_to_low_frequency):
            query['dayToLowFrequency'] = request.day_to_low_frequency
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionEstimateSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/estimateSummary',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionEstimateSummaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_suggestion_estimate_summary(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateSummaryRequest,
    ) -> main_models.GetStorageSuggestionEstimateSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_suggestion_estimate_summary_with_options(project, request, headers, runtime)

    async def get_storage_suggestion_estimate_summary_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionEstimateSummaryRequest,
    ) -> main_models.GetStorageSuggestionEstimateSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_suggestion_estimate_summary_with_options_async(project, request, headers, runtime)

    def get_storage_suggestion_summary_with_options(
        self,
        request: main_models.GetStorageSuggestionSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/summary',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionSummaryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_suggestion_summary_with_options_async(
        self,
        request: main_models.GetStorageSuggestionSummaryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionSummaryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionSummary',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/summary',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionSummaryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_suggestion_summary(
        self,
        request: main_models.GetStorageSuggestionSummaryRequest,
    ) -> main_models.GetStorageSuggestionSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_suggestion_summary_with_options(request, headers, runtime)

    async def get_storage_suggestion_summary_async(
        self,
        request: main_models.GetStorageSuggestionSummaryRequest,
    ) -> main_models.GetStorageSuggestionSummaryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_suggestion_summary_with_options_async(request, headers, runtime)

    def get_storage_suggestion_summary_by_project_with_options(
        self,
        project: str,
        request: main_models.GetStorageSuggestionSummaryByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionSummaryByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionSummaryByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/summary',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionSummaryByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_suggestion_summary_by_project_with_options_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionSummaryByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSuggestionSummaryByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSuggestionSummaryByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/cost/{DaraURL.percent_encode(project)}/summary',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSuggestionSummaryByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_suggestion_summary_by_project(
        self,
        project: str,
        request: main_models.GetStorageSuggestionSummaryByProjectRequest,
    ) -> main_models.GetStorageSuggestionSummaryByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_suggestion_summary_by_project_with_options(project, request, headers, runtime)

    async def get_storage_suggestion_summary_by_project_async(
        self,
        project: str,
        request: main_models.GetStorageSuggestionSummaryByProjectRequest,
    ) -> main_models.GetStorageSuggestionSummaryByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_suggestion_summary_by_project_with_options_async(project, request, headers, runtime)

    def get_storage_summary_compared_with_options(
        self,
        type: str,
        tmp_req: main_models.GetStorageSummaryComparedRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSummaryComparedResponse:
        tmp_req.validate()
        request = main_models.GetStorageSummaryComparedShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.projects):
            request.projects_shrink = Utils.array_to_string_with_specified_style(tmp_req.projects, 'projects', 'simple')
        query = {}
        if not DaraCore.is_null(request.begin_date):
            query['beginDate'] = request.begin_date
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.projects_shrink):
            query['projects'] = request.projects_shrink
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSummaryCompared',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/{DaraURL.percent_encode(type)}/compared',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSummaryComparedResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storage_summary_compared_with_options_async(
        self,
        type: str,
        tmp_req: main_models.GetStorageSummaryComparedRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetStorageSummaryComparedResponse:
        tmp_req.validate()
        request = main_models.GetStorageSummaryComparedShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.projects):
            request.projects_shrink = Utils.array_to_string_with_specified_style(tmp_req.projects, 'projects', 'simple')
        query = {}
        if not DaraCore.is_null(request.begin_date):
            query['beginDate'] = request.begin_date
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.projects_shrink):
            query['projects'] = request.projects_shrink
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStorageSummaryCompared',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/{DaraURL.percent_encode(type)}/compared',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStorageSummaryComparedResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storage_summary_compared(
        self,
        type: str,
        request: main_models.GetStorageSummaryComparedRequest,
    ) -> main_models.GetStorageSummaryComparedResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_storage_summary_compared_with_options(type, request, headers, runtime)

    async def get_storage_summary_compared_async(
        self,
        type: str,
        request: main_models.GetStorageSummaryComparedRequest,
    ) -> main_models.GetStorageSummaryComparedResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_storage_summary_compared_with_options_async(type, request, headers, runtime)

    def get_sub_status_history_with_options(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetSubStatusHistoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSubStatusHistoryResponse:
        tmp_req.validate()
        request = main_models.GetSubStatusHistoryShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubStatusHistory',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/subStatusHistory',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubStatusHistoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_sub_status_history_with_options_async(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetSubStatusHistoryRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSubStatusHistoryResponse:
        tmp_req.validate()
        request = main_models.GetSubStatusHistoryShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubStatusHistory',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/subStatusHistory',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubStatusHistoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_sub_status_history(
        self,
        project: str,
        instance: str,
        request: main_models.GetSubStatusHistoryRequest,
    ) -> main_models.GetSubStatusHistoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_sub_status_history_with_options(project, instance, request, headers, runtime)

    async def get_sub_status_history_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetSubStatusHistoryRequest,
    ) -> main_models.GetSubStatusHistoryResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_sub_status_history_with_options_async(project, instance, request, headers, runtime)

    def get_table_info_with_options(
        self,
        project_name: str,
        table_name: str,
        request: main_models.GetTableInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTableInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTableInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTableInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_table_info_with_options_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.GetTableInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTableInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTableInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTableInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_table_info(
        self,
        project_name: str,
        table_name: str,
        request: main_models.GetTableInfoRequest,
    ) -> main_models.GetTableInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_table_info_with_options(project_name, table_name, request, headers, runtime)

    async def get_table_info_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.GetTableInfoRequest,
    ) -> main_models.GetTableInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_table_info_with_options_async(project_name, table_name, request, headers, runtime)

    def get_task_type_with_options(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetTaskTypeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTaskTypeResponse:
        tmp_req.validate()
        request = main_models.GetTaskTypeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTaskType',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/taskType',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTaskTypeResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_task_type_with_options_async(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.GetTaskTypeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTaskTypeResponse:
        tmp_req.validate()
        request = main_models.GetTaskTypeShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTaskType',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/taskType',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTaskTypeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_task_type(
        self,
        project: str,
        instance: str,
        request: main_models.GetTaskTypeRequest,
    ) -> main_models.GetTaskTypeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_task_type_with_options(project, instance, request, headers, runtime)

    async def get_task_type_async(
        self,
        project: str,
        instance: str,
        request: main_models.GetTaskTypeRequest,
    ) -> main_models.GetTaskTypeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_task_type_with_options_async(project, instance, request, headers, runtime)

    def get_tenant_with_options(
        self,
        request: main_models.GetTenantRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenant',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_tenant_with_options_async(
        self,
        request: main_models.GetTenantRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenant',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_tenant(
        self,
        request: main_models.GetTenantRequest,
    ) -> main_models.GetTenantResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_tenant_with_options(request, headers, runtime)

    async def get_tenant_async(
        self,
        request: main_models.GetTenantRequest,
    ) -> main_models.GetTenantResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_tenant_with_options_async(request, headers, runtime)

    def get_tenant_role_policy_with_options(
        self,
        role_name: str,
        request: main_models.GetTenantRolePolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantRolePolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantRolePolicy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/{DaraURL.percent_encode(role_name)}/policy',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantRolePolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_tenant_role_policy_with_options_async(
        self,
        role_name: str,
        request: main_models.GetTenantRolePolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantRolePolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantRolePolicy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/{DaraURL.percent_encode(role_name)}/policy',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantRolePolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_tenant_role_policy(
        self,
        role_name: str,
        request: main_models.GetTenantRolePolicyRequest,
    ) -> main_models.GetTenantRolePolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_tenant_role_policy_with_options(role_name, request, headers, runtime)

    async def get_tenant_role_policy_async(
        self,
        role_name: str,
        request: main_models.GetTenantRolePolicyRequest,
    ) -> main_models.GetTenantRolePolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_tenant_role_policy_with_options_async(role_name, request, headers, runtime)

    def get_tenant_setting_with_options(
        self,
        request: main_models.GetTenantSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantSetting',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/settings',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantSettingResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_tenant_setting_with_options_async(
        self,
        request: main_models.GetTenantSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantSetting',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/settings',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantSettingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_tenant_setting(
        self,
        request: main_models.GetTenantSettingRequest,
    ) -> main_models.GetTenantSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_tenant_setting_with_options(request, headers, runtime)

    async def get_tenant_setting_async(
        self,
        request: main_models.GetTenantSettingRequest,
    ) -> main_models.GetTenantSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_tenant_setting_with_options_async(request, headers, runtime)

    def get_tenant_user_with_options(
        self,
        request: main_models.GetTenantUserRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account_id):
            query['accountId'] = request.account_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantUser',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/user',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_tenant_user_with_options_async(
        self,
        request: main_models.GetTenantUserRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTenantUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account_id):
            query['accountId'] = request.account_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTenantUser',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/user',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTenantUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_tenant_user(
        self,
        request: main_models.GetTenantUserRequest,
    ) -> main_models.GetTenantUserResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_tenant_user_with_options(request, headers, runtime)

    async def get_tenant_user_async(
        self,
        request: main_models.GetTenantUserRequest,
    ) -> main_models.GetTenantUserResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_tenant_user_with_options_async(request, headers, runtime)

    def get_trusted_projects_with_options(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTrustedProjectsResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetTrustedProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/trustedProjects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTrustedProjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_trusted_projects_with_options_async(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTrustedProjectsResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetTrustedProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/trustedProjects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTrustedProjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_trusted_projects(
        self,
        project_name: str,
    ) -> main_models.GetTrustedProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_trusted_projects_with_options(project_name, headers, runtime)

    async def get_trusted_projects_async(
        self,
        project_name: str,
    ) -> main_models.GetTrustedProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_trusted_projects_with_options_async(project_name, headers, runtime)

    def get_user_info_by_project_with_options(
        self,
        project_name: str,
        user_id: str,
        request: main_models.GetUserInfoByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUserInfoByProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUserInfoByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/usersInfo/{DaraURL.percent_encode(user_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserInfoByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_user_info_by_project_with_options_async(
        self,
        project_name: str,
        user_id: str,
        request: main_models.GetUserInfoByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUserInfoByProjectResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUserInfoByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/usersInfo/{DaraURL.percent_encode(user_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserInfoByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_user_info_by_project(
        self,
        project_name: str,
        user_id: str,
        request: main_models.GetUserInfoByProjectRequest,
    ) -> main_models.GetUserInfoByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_user_info_by_project_with_options(project_name, user_id, request, headers, runtime)

    async def get_user_info_by_project_async(
        self,
        project_name: str,
        user_id: str,
        request: main_models.GetUserInfoByProjectRequest,
    ) -> main_models.GetUserInfoByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_user_info_by_project_with_options_async(project_name, user_id, request, headers, runtime)

    def kill_jobs_with_options(
        self,
        request: main_models.KillJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.KillJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'KillJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/kill',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.KillJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def kill_jobs_with_options_async(
        self,
        request: main_models.KillJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.KillJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'KillJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/kill',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.KillJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def kill_jobs(
        self,
        request: main_models.KillJobsRequest,
    ) -> main_models.KillJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.kill_jobs_with_options(request, headers, runtime)

    async def kill_jobs_async(
        self,
        request: main_models.KillJobsRequest,
    ) -> main_models.KillJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.kill_jobs_with_options_async(request, headers, runtime)

    def list_all_tenant_roles_with_options(
        self,
        request: main_models.ListAllTenantRolesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAllTenantRolesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAllTenantRoles',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAllTenantRolesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_all_tenant_roles_with_options_async(
        self,
        request: main_models.ListAllTenantRolesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAllTenantRolesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAllTenantRoles',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAllTenantRolesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_all_tenant_roles(
        self,
        request: main_models.ListAllTenantRolesRequest,
    ) -> main_models.ListAllTenantRolesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_all_tenant_roles_with_options(request, headers, runtime)

    async def list_all_tenant_roles_async(
        self,
        request: main_models.ListAllTenantRolesRequest,
    ) -> main_models.ListAllTenantRolesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_all_tenant_roles_with_options_async(request, headers, runtime)

    def list_artifacts_with_options(
        self,
        request: main_models.ListArtifactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListArtifactsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archived):
            query['archived'] = request.archived
        if not DaraCore.is_null(request.conversation_id):
            query['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.managed_only):
            query['managedOnly'] = request.managed_only
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.report_path):
            query['reportPath'] = request.report_path
        if not DaraCore.is_null(request.search):
            query['search'] = request.search
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListArtifacts',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/artifacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListArtifactsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_artifacts_with_options_async(
        self,
        request: main_models.ListArtifactsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListArtifactsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archived):
            query['archived'] = request.archived
        if not DaraCore.is_null(request.conversation_id):
            query['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.managed_only):
            query['managedOnly'] = request.managed_only
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.report_path):
            query['reportPath'] = request.report_path
        if not DaraCore.is_null(request.search):
            query['search'] = request.search
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListArtifacts',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/artifacts',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListArtifactsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_artifacts(
        self,
        request: main_models.ListArtifactsRequest,
    ) -> main_models.ListArtifactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_artifacts_with_options(request, headers, runtime)

    async def list_artifacts_async(
        self,
        request: main_models.ListArtifactsRequest,
    ) -> main_models.ListArtifactsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_artifacts_with_options_async(request, headers, runtime)

    def list_auto_cluster_info_with_options(
        self,
        request: main_models.ListAutoClusterInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_cluster_info_with_options_async(
        self,
        request: main_models.ListAutoClusterInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_cluster_info(
        self,
        request: main_models.ListAutoClusterInfoRequest,
    ) -> main_models.ListAutoClusterInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_cluster_info_with_options(request, headers, runtime)

    async def list_auto_cluster_info_async(
        self,
        request: main_models.ListAutoClusterInfoRequest,
    ) -> main_models.ListAutoClusterInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_cluster_info_with_options_async(request, headers, runtime)

    def list_auto_cluster_info_by_project_with_options(
        self,
        project: str,
        request: main_models.ListAutoClusterInfoByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterInfoByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterInfoByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterInfoByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_cluster_info_by_project_with_options_async(
        self,
        project: str,
        request: main_models.ListAutoClusterInfoByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterInfoByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterInfoByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterInfoByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_cluster_info_by_project(
        self,
        project: str,
        request: main_models.ListAutoClusterInfoByProjectRequest,
    ) -> main_models.ListAutoClusterInfoByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_cluster_info_by_project_with_options(project, request, headers, runtime)

    async def list_auto_cluster_info_by_project_async(
        self,
        project: str,
        request: main_models.ListAutoClusterInfoByProjectRequest,
    ) -> main_models.ListAutoClusterInfoByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_cluster_info_by_project_with_options_async(project, request, headers, runtime)

    def list_auto_cluster_job_info_with_options(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/jobInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterJobInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_cluster_job_info_with_options_async(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.since_created):
            query['sinceCreated'] = request.since_created
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/jobInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterJobInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_cluster_job_info(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterJobInfoRequest,
    ) -> main_models.ListAutoClusterJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_cluster_job_info_with_options(project, table, request, headers, runtime)

    async def list_auto_cluster_job_info_async(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterJobInfoRequest,
    ) -> main_models.ListAutoClusterJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_cluster_job_info_with_options_async(project, table, request, headers, runtime)

    def list_auto_cluster_suggestion_with_options(
        self,
        request: main_models.ListAutoClusterSuggestionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterSuggestionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterSuggestion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/suggestion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterSuggestionResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_cluster_suggestion_with_options_async(
        self,
        request: main_models.ListAutoClusterSuggestionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterSuggestionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterSuggestion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/autoCluster/suggestion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterSuggestionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_cluster_suggestion(
        self,
        request: main_models.ListAutoClusterSuggestionRequest,
    ) -> main_models.ListAutoClusterSuggestionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_cluster_suggestion_with_options(request, headers, runtime)

    async def list_auto_cluster_suggestion_async(
        self,
        request: main_models.ListAutoClusterSuggestionRequest,
    ) -> main_models.ListAutoClusterSuggestionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_cluster_suggestion_with_options_async(request, headers, runtime)

    def list_auto_cluster_suggestion_by_project_with_options(
        self,
        project: str,
        request: main_models.ListAutoClusterSuggestionByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterSuggestionByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterSuggestionByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/suggestion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterSuggestionByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_cluster_suggestion_by_project_with_options_async(
        self,
        project: str,
        request: main_models.ListAutoClusterSuggestionByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterSuggestionByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.table):
            query['table'] = request.table
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterSuggestionByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/autoCluster/suggestion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterSuggestionByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_cluster_suggestion_by_project(
        self,
        project: str,
        request: main_models.ListAutoClusterSuggestionByProjectRequest,
    ) -> main_models.ListAutoClusterSuggestionByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_cluster_suggestion_by_project_with_options(project, request, headers, runtime)

    async def list_auto_cluster_suggestion_by_project_async(
        self,
        project: str,
        request: main_models.ListAutoClusterSuggestionByProjectRequest,
    ) -> main_models.ListAutoClusterSuggestionByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_cluster_suggestion_by_project_with_options_async(project, request, headers, runtime)

    def list_auto_cluster_suggestion_job_info_with_options(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterSuggestionJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterSuggestionJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterSuggestionJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/suggestion/jobInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterSuggestionJobInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_cluster_suggestion_job_info_with_options_async(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterSuggestionJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoClusterSuggestionJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoClusterSuggestionJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/autoCluster/suggestion/jobInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoClusterSuggestionJobInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_cluster_suggestion_job_info(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterSuggestionJobInfoRequest,
    ) -> main_models.ListAutoClusterSuggestionJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_cluster_suggestion_job_info_with_options(project, table, request, headers, runtime)

    async def list_auto_cluster_suggestion_job_info_async(
        self,
        project: str,
        table: str,
        request: main_models.ListAutoClusterSuggestionJobInfoRequest,
    ) -> main_models.ListAutoClusterSuggestionJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_cluster_suggestion_job_info_with_options_async(project, table, request, headers, runtime)

    def list_auto_mv_with_options(
        self,
        request: main_models.ListAutoMvRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoMvResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoMv',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoMvResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_mv_with_options_async(
        self,
        request: main_models.ListAutoMvRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoMvResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoMv',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoMvResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_mv(
        self,
        request: main_models.ListAutoMvRequest,
    ) -> main_models.ListAutoMvResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_mv_with_options(request, headers, runtime)

    async def list_auto_mv_async(
        self,
        request: main_models.ListAutoMvRequest,
    ) -> main_models.ListAutoMvResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_mv_with_options_async(request, headers, runtime)

    def list_auto_mv_by_project_with_options(
        self,
        project: str,
        request: main_models.ListAutoMvByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoMvByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoMvByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoMvByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_mv_by_project_with_options_async(
        self,
        project: str,
        request: main_models.ListAutoMvByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoMvByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoMvByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/info',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoMvByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_mv_by_project(
        self,
        project: str,
        request: main_models.ListAutoMvByProjectRequest,
    ) -> main_models.ListAutoMvByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_mv_by_project_with_options(project, request, headers, runtime)

    async def list_auto_mv_by_project_async(
        self,
        project: str,
        request: main_models.ListAutoMvByProjectRequest,
    ) -> main_models.ListAutoMvByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_mv_by_project_with_options_async(project, request, headers, runtime)

    def list_auto_mv_projects_with_options(
        self,
        request: main_models.ListAutoMvProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoMvProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoMvProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/properties',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoMvProjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_auto_mv_projects_with_options_async(
        self,
        request: main_models.ListAutoMvProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAutoMvProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAutoMvProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/autoMv/properties',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAutoMvProjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_auto_mv_projects(
        self,
        request: main_models.ListAutoMvProjectsRequest,
    ) -> main_models.ListAutoMvProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_auto_mv_projects_with_options(request, headers, runtime)

    async def list_auto_mv_projects_async(
        self,
        request: main_models.ListAutoMvProjectsRequest,
    ) -> main_models.ListAutoMvProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_auto_mv_projects_with_options_async(request, headers, runtime)

    def list_available_replication_regions_with_options(
        self,
        project_name: str,
        request: main_models.ListAvailableReplicationRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAvailableReplicationRegionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListAvailableReplicationRegions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/availableReplicationRegions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAvailableReplicationRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_available_replication_regions_with_options_async(
        self,
        project_name: str,
        request: main_models.ListAvailableReplicationRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListAvailableReplicationRegionsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListAvailableReplicationRegions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/availableReplicationRegions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAvailableReplicationRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_available_replication_regions(
        self,
        project_name: str,
        request: main_models.ListAvailableReplicationRegionsRequest,
    ) -> main_models.ListAvailableReplicationRegionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_available_replication_regions_with_options(project_name, request, headers, runtime)

    async def list_available_replication_regions_async(
        self,
        project_name: str,
        request: main_models.ListAvailableReplicationRegionsRequest,
    ) -> main_models.ListAvailableReplicationRegionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_available_replication_regions_with_options_async(project_name, request, headers, runtime)

    def list_compute_metrics_by_instance_with_options(
        self,
        request: main_models.ListComputeMetricsByInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListComputeMetricsByInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_owner):
            body['jobOwner'] = request.job_owner
        if not DaraCore.is_null(request.page_number):
            body['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.signature):
            body['signature'] = request.signature
        if not DaraCore.is_null(request.spec_codes):
            body['specCodes'] = request.spec_codes
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.types):
            body['types'] = request.types
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListComputeMetricsByInstance',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/listByInstance',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListComputeMetricsByInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_compute_metrics_by_instance_with_options_async(
        self,
        request: main_models.ListComputeMetricsByInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListComputeMetricsByInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_owner):
            body['jobOwner'] = request.job_owner
        if not DaraCore.is_null(request.page_number):
            body['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.signature):
            body['signature'] = request.signature
        if not DaraCore.is_null(request.spec_codes):
            body['specCodes'] = request.spec_codes
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.types):
            body['types'] = request.types
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListComputeMetricsByInstance',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/listByInstance',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListComputeMetricsByInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_compute_metrics_by_instance(
        self,
        request: main_models.ListComputeMetricsByInstanceRequest,
    ) -> main_models.ListComputeMetricsByInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_compute_metrics_by_instance_with_options(request, headers, runtime)

    async def list_compute_metrics_by_instance_async(
        self,
        request: main_models.ListComputeMetricsByInstanceRequest,
    ) -> main_models.ListComputeMetricsByInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_compute_metrics_by_instance_with_options_async(request, headers, runtime)

    def list_compute_metrics_by_signature_with_options(
        self,
        request: main_models.ListComputeMetricsBySignatureRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListComputeMetricsBySignatureResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_owner):
            body['jobOwner'] = request.job_owner
        if not DaraCore.is_null(request.page_number):
            body['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.signature):
            body['signature'] = request.signature
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.types):
            body['types'] = request.types
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListComputeMetricsBySignature',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/listBySignature',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListComputeMetricsBySignatureResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_compute_metrics_by_signature_with_options_async(
        self,
        request: main_models.ListComputeMetricsBySignatureRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListComputeMetricsBySignatureResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.job_owner):
            body['jobOwner'] = request.job_owner
        if not DaraCore.is_null(request.page_number):
            body['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.signature):
            body['signature'] = request.signature
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.types):
            body['types'] = request.types
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListComputeMetricsBySignature',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/listBySignature',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListComputeMetricsBySignatureResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_compute_metrics_by_signature(
        self,
        request: main_models.ListComputeMetricsBySignatureRequest,
    ) -> main_models.ListComputeMetricsBySignatureResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_compute_metrics_by_signature_with_options(request, headers, runtime)

    async def list_compute_metrics_by_signature_async(
        self,
        request: main_models.ListComputeMetricsBySignatureRequest,
    ) -> main_models.ListComputeMetricsBySignatureResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_compute_metrics_by_signature_with_options_async(request, headers, runtime)

    def list_compute_quota_plan_with_options(
        self,
        nickname: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListComputeQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_compute_quota_plan_with_options_async(
        self,
        nickname: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListComputeQuotaPlanResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListComputeQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_compute_quota_plan(
        self,
        nickname: str,
    ) -> main_models.ListComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_compute_quota_plan_with_options(nickname, headers, runtime)

    async def list_compute_quota_plan_async(
        self,
        nickname: str,
    ) -> main_models.ListComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_compute_quota_plan_with_options_async(nickname, headers, runtime)

    def list_conversations_with_options(
        self,
        request: main_models.ListConversationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListConversationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['agentType'] = request.agent_type
        if not DaraCore.is_null(request.conversation_id):
            query['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.keyword):
            query['keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListConversations',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/conversations',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListConversationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_conversations_with_options_async(
        self,
        request: main_models.ListConversationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListConversationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.agent_type):
            query['agentType'] = request.agent_type
        if not DaraCore.is_null(request.conversation_id):
            query['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.keyword):
            query['keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListConversations',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/conversations',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListConversationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_conversations(
        self,
        request: main_models.ListConversationsRequest,
    ) -> main_models.ListConversationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_conversations_with_options(request, headers, runtime)

    async def list_conversations_async(
        self,
        request: main_models.ListConversationsRequest,
    ) -> main_models.ListConversationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_conversations_with_options_async(request, headers, runtime)

    def list_cross_region_rep_tables_with_options(
        self,
        project_name: str,
        request: main_models.ListCrossRegionRepTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCrossRegionRepTablesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_region):
            query['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCrossRegionRepTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCrossRegionRepTablesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_cross_region_rep_tables_with_options_async(
        self,
        project_name: str,
        request: main_models.ListCrossRegionRepTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCrossRegionRepTablesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_region):
            query['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCrossRegionRepTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCrossRegionRepTablesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_cross_region_rep_tables(
        self,
        project_name: str,
        request: main_models.ListCrossRegionRepTablesRequest,
    ) -> main_models.ListCrossRegionRepTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_cross_region_rep_tables_with_options(project_name, request, headers, runtime)

    async def list_cross_region_rep_tables_async(
        self,
        project_name: str,
        request: main_models.ListCrossRegionRepTablesRequest,
    ) -> main_models.ListCrossRegionRepTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_cross_region_rep_tables_with_options_async(project_name, request, headers, runtime)

    def list_cross_region_replications_with_options(
        self,
        request: main_models.ListCrossRegionReplicationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCrossRegionReplicationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_region):
            query['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCrossRegionReplications',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCrossRegionReplicationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_cross_region_replications_with_options_async(
        self,
        request: main_models.ListCrossRegionReplicationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCrossRegionReplicationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backup_region):
            query['backupRegion'] = request.backup_region
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCrossRegionReplications',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCrossRegionReplicationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_cross_region_replications(
        self,
        request: main_models.ListCrossRegionReplicationsRequest,
    ) -> main_models.ListCrossRegionReplicationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_cross_region_replications_with_options(request, headers, runtime)

    async def list_cross_region_replications_async(
        self,
        request: main_models.ListCrossRegionReplicationsRequest,
    ) -> main_models.ListCrossRegionReplicationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_cross_region_replications_with_options_async(request, headers, runtime)

    def list_disaster_recoveries_with_options(
        self,
        request: main_models.ListDisasterRecoveriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveries',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_disaster_recoveries_with_options_async(
        self,
        request: main_models.ListDisasterRecoveriesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveries',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_disaster_recoveries(
        self,
        request: main_models.ListDisasterRecoveriesRequest,
    ) -> main_models.ListDisasterRecoveriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_disaster_recoveries_with_options(request, headers, runtime)

    async def list_disaster_recoveries_async(
        self,
        request: main_models.ListDisasterRecoveriesRequest,
    ) -> main_models.ListDisasterRecoveriesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_disaster_recoveries_with_options_async(request, headers, runtime)

    def list_disaster_recovery_az_with_options(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryAzRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveryAzResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveryAz',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}/az',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveryAzResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_disaster_recovery_az_with_options_async(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryAzRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveryAzResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveryAz',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}/az',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveryAzResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_disaster_recovery_az(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryAzRequest,
    ) -> main_models.ListDisasterRecoveryAzResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_disaster_recovery_az_with_options(project_name, request, headers, runtime)

    async def list_disaster_recovery_az_async(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryAzRequest,
    ) -> main_models.ListDisasterRecoveryAzResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_disaster_recovery_az_with_options_async(project_name, request, headers, runtime)

    def list_disaster_recovery_partitions_with_options(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListDisasterRecoveryPartitionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveryPartitionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition_name):
            query['partitionName'] = request.partition_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveryPartitions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}/partitions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveryPartitionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_disaster_recovery_partitions_with_options_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListDisasterRecoveryPartitionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveryPartitionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition_name):
            query['partitionName'] = request.partition_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveryPartitions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}/partitions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveryPartitionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_disaster_recovery_partitions(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListDisasterRecoveryPartitionsRequest,
    ) -> main_models.ListDisasterRecoveryPartitionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_disaster_recovery_partitions_with_options(project_name, table_name, request, headers, runtime)

    async def list_disaster_recovery_partitions_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListDisasterRecoveryPartitionsRequest,
    ) -> main_models.ListDisasterRecoveryPartitionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_disaster_recovery_partitions_with_options_async(project_name, table_name, request, headers, runtime)

    def list_disaster_recovery_tables_with_options(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveryTablesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveryTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveryTablesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_disaster_recovery_tables_with_options_async(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListDisasterRecoveryTablesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDisasterRecoveryTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveries/{DaraURL.percent_encode(project_name)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDisasterRecoveryTablesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_disaster_recovery_tables(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryTablesRequest,
    ) -> main_models.ListDisasterRecoveryTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_disaster_recovery_tables_with_options(project_name, request, headers, runtime)

    async def list_disaster_recovery_tables_async(
        self,
        project_name: str,
        request: main_models.ListDisasterRecoveryTablesRequest,
    ) -> main_models.ListDisasterRecoveryTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_disaster_recovery_tables_with_options_async(project_name, request, headers, runtime)

    def list_endpoint_by_region_with_options(
        self,
        request: main_models.ListEndpointByRegionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEndpointByRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEndpointByRegion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/endpoints',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEndpointByRegionResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_endpoint_by_region_with_options_async(
        self,
        request: main_models.ListEndpointByRegionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListEndpointByRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEndpointByRegion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/endpoints',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEndpointByRegionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_endpoint_by_region(
        self,
        request: main_models.ListEndpointByRegionRequest,
    ) -> main_models.ListEndpointByRegionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_endpoint_by_region_with_options(request, headers, runtime)

    async def list_endpoint_by_region_async(
        self,
        request: main_models.ListEndpointByRegionRequest,
    ) -> main_models.ListEndpointByRegionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_endpoint_by_region_with_options_async(request, headers, runtime)

    def list_functions_with_options(
        self,
        project_name: str,
        request: main_models.ListFunctionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListFunctionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFunctions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/functions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFunctionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_functions_with_options_async(
        self,
        project_name: str,
        request: main_models.ListFunctionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListFunctionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFunctions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/functions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFunctionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_functions(
        self,
        project_name: str,
        request: main_models.ListFunctionsRequest,
    ) -> main_models.ListFunctionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_functions_with_options(project_name, request, headers, runtime)

    async def list_functions_async(
        self,
        project_name: str,
        request: main_models.ListFunctionsRequest,
    ) -> main_models.ListFunctionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_functions_with_options_async(project_name, request, headers, runtime)

    def list_images_with_options(
        self,
        request: main_models.ListImagesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListImagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListImages',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_images_with_options_async(
        self,
        request: main_models.ListImagesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListImagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListImages',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListImagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_images(
        self,
        request: main_models.ListImagesRequest,
    ) -> main_models.ListImagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_images_with_options(request, headers, runtime)

    async def list_images_async(
        self,
        request: main_models.ListImagesRequest,
    ) -> main_models.ListImagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_images_with_options_async(request, headers, runtime)

    def list_instances_with_options(
        self,
        request: main_models.ListInstancesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.start_date):
            query['startDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListInstances',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/bills/instances',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_instances_with_options_async(
        self,
        request: main_models.ListInstancesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListInstancesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['endDate'] = request.end_date
        if not DaraCore.is_null(request.start_date):
            query['startDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListInstances',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/bills/instances',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInstancesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_instances(
        self,
        request: main_models.ListInstancesRequest,
    ) -> main_models.ListInstancesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_instances_with_options(request, headers, runtime)

    async def list_instances_async(
        self,
        request: main_models.ListInstancesRequest,
    ) -> main_models.ListInstancesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_instances_with_options_async(request, headers, runtime)

    def list_job_infos_with_options(
        self,
        request: main_models.ListJobInfosRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobInfosResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.ext_node_id_list):
            body['extNodeIdList'] = request.ext_node_id_list
        if not DaraCore.is_null(request.ext_node_name_list):
            body['extNodeNameList'] = request.ext_node_name_list
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.instance_id_list):
            body['instanceIdList'] = request.instance_id_list
        if not DaraCore.is_null(request.job_owner_list):
            body['jobOwnerList'] = request.job_owner_list
        if not DaraCore.is_null(request.priority_list):
            body['priorityList'] = request.priority_list
        if not DaraCore.is_null(request.project_list):
            body['projectList'] = request.project_list
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.scene_tag_list):
            body['sceneTagList'] = request.scene_tag_list
        if not DaraCore.is_null(request.signature_list):
            body['signatureList'] = request.signature_list
        if not DaraCore.is_null(request.sort_by_list):
            body['sortByList'] = request.sort_by_list
        if not DaraCore.is_null(request.sort_order_list):
            body['sortOrderList'] = request.sort_order_list
        if not DaraCore.is_null(request.status_list):
            body['statusList'] = request.status_list
        if not DaraCore.is_null(request.task_name_list):
            body['taskNameList'] = request.task_name_list
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        if not DaraCore.is_null(request.type_list):
            body['typeList'] = request.type_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListJobInfos',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobInfosResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_job_infos_with_options_async(
        self,
        request: main_models.ListJobInfosRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobInfosResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.ext_node_id_list):
            body['extNodeIdList'] = request.ext_node_id_list
        if not DaraCore.is_null(request.ext_node_name_list):
            body['extNodeNameList'] = request.ext_node_name_list
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.instance_id_list):
            body['instanceIdList'] = request.instance_id_list
        if not DaraCore.is_null(request.job_owner_list):
            body['jobOwnerList'] = request.job_owner_list
        if not DaraCore.is_null(request.priority_list):
            body['priorityList'] = request.priority_list
        if not DaraCore.is_null(request.project_list):
            body['projectList'] = request.project_list
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.scene_tag_list):
            body['sceneTagList'] = request.scene_tag_list
        if not DaraCore.is_null(request.signature_list):
            body['signatureList'] = request.signature_list
        if not DaraCore.is_null(request.sort_by_list):
            body['sortByList'] = request.sort_by_list
        if not DaraCore.is_null(request.sort_order_list):
            body['sortOrderList'] = request.sort_order_list
        if not DaraCore.is_null(request.status_list):
            body['statusList'] = request.status_list
        if not DaraCore.is_null(request.task_name_list):
            body['taskNameList'] = request.task_name_list
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        if not DaraCore.is_null(request.type_list):
            body['typeList'] = request.type_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListJobInfos',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobInfosResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_job_infos(
        self,
        request: main_models.ListJobInfosRequest,
    ) -> main_models.ListJobInfosResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_job_infos_with_options(request, headers, runtime)

    async def list_job_infos_async(
        self,
        request: main_models.ListJobInfosRequest,
    ) -> main_models.ListJobInfosResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_job_infos_with_options_async(request, headers, runtime)

    def list_job_metric_with_options(
        self,
        request: main_models.ListJobMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        body = {}
        if not DaraCore.is_null(request.group):
            body['group'] = request.group
        if not DaraCore.is_null(request.metric):
            body['metric'] = request.metric
        if not DaraCore.is_null(request.period):
            body['period'] = request.period
        if not DaraCore.is_null(request.project):
            body['project'] = request.project
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListJobMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/metric',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobMetricResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_job_metric_with_options_async(
        self,
        request: main_models.ListJobMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        body = {}
        if not DaraCore.is_null(request.group):
            body['group'] = request.group
        if not DaraCore.is_null(request.metric):
            body['metric'] = request.metric
        if not DaraCore.is_null(request.period):
            body['period'] = request.period
        if not DaraCore.is_null(request.project):
            body['project'] = request.project
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListJobMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/metric',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobMetricResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_job_metric(
        self,
        request: main_models.ListJobMetricRequest,
    ) -> main_models.ListJobMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_job_metric_with_options(request, headers, runtime)

    async def list_job_metric_async(
        self,
        request: main_models.ListJobMetricRequest,
    ) -> main_models.ListJobMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_job_metric_with_options_async(request, headers, runtime)

    def list_job_snapshot_infos_with_options(
        self,
        request: main_models.ListJobSnapshotInfosRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobSnapshotInfosResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.ext_node_id_list):
            body['extNodeIdList'] = request.ext_node_id_list
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.instance_id_list):
            body['instanceIdList'] = request.instance_id_list
        if not DaraCore.is_null(request.job_owner_list):
            body['jobOwnerList'] = request.job_owner_list
        if not DaraCore.is_null(request.priority_list):
            body['priorityList'] = request.priority_list
        if not DaraCore.is_null(request.project_list):
            body['projectList'] = request.project_list
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.signature_list):
            body['signatureList'] = request.signature_list
        if not DaraCore.is_null(request.sort_by_list):
            body['sortByList'] = request.sort_by_list
        if not DaraCore.is_null(request.sort_order_list):
            body['sortOrderList'] = request.sort_order_list
        if not DaraCore.is_null(request.status_list):
            body['statusList'] = request.status_list
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        if not DaraCore.is_null(request.type_list):
            body['typeList'] = request.type_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListJobSnapshotInfos',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/snapshot',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobSnapshotInfosResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_job_snapshot_infos_with_options_async(
        self,
        request: main_models.ListJobSnapshotInfosRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobSnapshotInfosResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        body = {}
        if not DaraCore.is_null(request.ext_node_id_list):
            body['extNodeIdList'] = request.ext_node_id_list
        if not DaraCore.is_null(request.from_):
            body['from'] = request.from_
        if not DaraCore.is_null(request.instance_id_list):
            body['instanceIdList'] = request.instance_id_list
        if not DaraCore.is_null(request.job_owner_list):
            body['jobOwnerList'] = request.job_owner_list
        if not DaraCore.is_null(request.priority_list):
            body['priorityList'] = request.priority_list
        if not DaraCore.is_null(request.project_list):
            body['projectList'] = request.project_list
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.signature_list):
            body['signatureList'] = request.signature_list
        if not DaraCore.is_null(request.sort_by_list):
            body['sortByList'] = request.sort_by_list
        if not DaraCore.is_null(request.sort_order_list):
            body['sortOrderList'] = request.sort_order_list
        if not DaraCore.is_null(request.status_list):
            body['statusList'] = request.status_list
        if not DaraCore.is_null(request.to):
            body['to'] = request.to
        if not DaraCore.is_null(request.type_list):
            body['typeList'] = request.type_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListJobSnapshotInfos',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/snapshot',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobSnapshotInfosResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_job_snapshot_infos(
        self,
        request: main_models.ListJobSnapshotInfosRequest,
    ) -> main_models.ListJobSnapshotInfosResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_job_snapshot_infos_with_options(request, headers, runtime)

    async def list_job_snapshot_infos_async(
        self,
        request: main_models.ListJobSnapshotInfosRequest,
    ) -> main_models.ListJobSnapshotInfosResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_job_snapshot_infos_with_options_async(request, headers, runtime)

    def list_livy_server_with_options(
        self,
        request: main_models.ListLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_type):
            query['imageType'] = request.image_type
        if not DaraCore.is_null(request.livy_config):
            query['livyConfig'] = request.livy_config
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.quota_nick_name):
            query['quotaNickName'] = request.quota_nick_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_livy_server_with_options_async(
        self,
        request: main_models.ListLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyServerResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.image_type):
            query['imageType'] = request.image_type
        if not DaraCore.is_null(request.livy_config):
            query['livyConfig'] = request.livy_config
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.quota_nick_name):
            query['quotaNickName'] = request.quota_nick_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_livy_server(
        self,
        request: main_models.ListLivyServerRequest,
    ) -> main_models.ListLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_livy_server_with_options(request, headers, runtime)

    async def list_livy_server_async(
        self,
        request: main_models.ListLivyServerRequest,
    ) -> main_models.ListLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_livy_server_with_options_async(request, headers, runtime)

    def list_materialized_view_job_info_with_options(
        self,
        project_name: str,
        name: str,
        request: main_models.ListMaterializedViewJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMaterializedViewJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMaterializedViewJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews/{DaraURL.percent_encode(name)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMaterializedViewJobInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_materialized_view_job_info_with_options_async(
        self,
        project_name: str,
        name: str,
        request: main_models.ListMaterializedViewJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMaterializedViewJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMaterializedViewJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews/{DaraURL.percent_encode(name)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMaterializedViewJobInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_materialized_view_job_info(
        self,
        project_name: str,
        name: str,
        request: main_models.ListMaterializedViewJobInfoRequest,
    ) -> main_models.ListMaterializedViewJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_materialized_view_job_info_with_options(project_name, name, request, headers, runtime)

    async def list_materialized_view_job_info_async(
        self,
        project_name: str,
        name: str,
        request: main_models.ListMaterializedViewJobInfoRequest,
    ) -> main_models.ListMaterializedViewJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_materialized_view_job_info_with_options_async(project_name, name, request, headers, runtime)

    def list_materialized_views_with_options(
        self,
        project_name: str,
        request: main_models.ListMaterializedViewsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMaterializedViewsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.id):
            query['id'] = request.id
        if not DaraCore.is_null(request.mv_filter):
            query['mvFilter'] = request.mv_filter
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.owner):
            query['owner'] = request.owner
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMaterializedViews',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMaterializedViewsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_materialized_views_with_options_async(
        self,
        project_name: str,
        request: main_models.ListMaterializedViewsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMaterializedViewsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.id):
            query['id'] = request.id
        if not DaraCore.is_null(request.mv_filter):
            query['mvFilter'] = request.mv_filter
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.owner):
            query['owner'] = request.owner
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMaterializedViews',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/materializedViews',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMaterializedViewsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_materialized_views(
        self,
        project_name: str,
        request: main_models.ListMaterializedViewsRequest,
    ) -> main_models.ListMaterializedViewsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_materialized_views_with_options(project_name, request, headers, runtime)

    async def list_materialized_views_async(
        self,
        project_name: str,
        request: main_models.ListMaterializedViewsRequest,
    ) -> main_models.ListMaterializedViewsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_materialized_views_with_options_async(project_name, request, headers, runtime)

    def list_mms_data_source_config_items_with_options(
        self,
        request: main_models.ListMmsDataSourceConfigItemsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsDataSourceConfigItemsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.source_type):
            query['sourceType'] = request.source_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsDataSourceConfigItems',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/configItems',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsDataSourceConfigItemsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_data_source_config_items_with_options_async(
        self,
        request: main_models.ListMmsDataSourceConfigItemsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsDataSourceConfigItemsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['lang'] = request.lang
        if not DaraCore.is_null(request.source_type):
            query['sourceType'] = request.source_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsDataSourceConfigItems',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/configItems',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsDataSourceConfigItemsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_data_source_config_items(
        self,
        request: main_models.ListMmsDataSourceConfigItemsRequest,
    ) -> main_models.ListMmsDataSourceConfigItemsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_data_source_config_items_with_options(request, headers, runtime)

    async def list_mms_data_source_config_items_async(
        self,
        request: main_models.ListMmsDataSourceConfigItemsRequest,
    ) -> main_models.ListMmsDataSourceConfigItemsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_data_source_config_items_with_options_async(request, headers, runtime)

    def list_mms_data_sources_with_options(
        self,
        request: main_models.ListMmsDataSourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsDataSourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsDataSources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsDataSourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_data_sources_with_options_async(
        self,
        request: main_models.ListMmsDataSourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsDataSourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsDataSources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsDataSourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_data_sources(
        self,
        request: main_models.ListMmsDataSourcesRequest,
    ) -> main_models.ListMmsDataSourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_data_sources_with_options(request, headers, runtime)

    async def list_mms_data_sources_async(
        self,
        request: main_models.ListMmsDataSourcesRequest,
    ) -> main_models.ListMmsDataSourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_data_sources_with_options_async(request, headers, runtime)

    def list_mms_dbs_with_options(
        self,
        source_id: str,
        tmp_req: main_models.ListMmsDbsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsDbsResponse:
        tmp_req.validate()
        request = main_models.ListMmsDbsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sorter):
            request.sorter_shrink = Utils.array_to_string_with_specified_style(tmp_req.sorter, 'sorter', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sorter_shrink):
            query['sorter'] = request.sorter_shrink
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsDbs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/dbs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsDbsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_dbs_with_options_async(
        self,
        source_id: str,
        tmp_req: main_models.ListMmsDbsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsDbsResponse:
        tmp_req.validate()
        request = main_models.ListMmsDbsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.sorter):
            request.sorter_shrink = Utils.array_to_string_with_specified_style(tmp_req.sorter, 'sorter', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sorter_shrink):
            query['sorter'] = request.sorter_shrink
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsDbs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/dbs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsDbsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_dbs(
        self,
        source_id: str,
        request: main_models.ListMmsDbsRequest,
    ) -> main_models.ListMmsDbsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_dbs_with_options(source_id, request, headers, runtime)

    async def list_mms_dbs_async(
        self,
        source_id: str,
        request: main_models.ListMmsDbsRequest,
    ) -> main_models.ListMmsDbsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_dbs_with_options_async(source_id, request, headers, runtime)

    def list_mms_jobs_with_options(
        self,
        source_id: str,
        request: main_models.ListMmsJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dst_db_name):
            query['dstDbName'] = request.dst_db_name
        if not DaraCore.is_null(request.dst_table_name):
            query['dstTableName'] = request.dst_table_name
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.src_db_name):
            query['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_table_name):
            query['srcTableName'] = request.src_table_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.stopped):
            query['stopped'] = request.stopped
        if not DaraCore.is_null(request.timer_id):
            query['timerId'] = request.timer_id
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_jobs_with_options_async(
        self,
        source_id: str,
        request: main_models.ListMmsJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dst_db_name):
            query['dstDbName'] = request.dst_db_name
        if not DaraCore.is_null(request.dst_table_name):
            query['dstTableName'] = request.dst_table_name
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.src_db_name):
            query['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_table_name):
            query['srcTableName'] = request.src_table_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.stopped):
            query['stopped'] = request.stopped
        if not DaraCore.is_null(request.timer_id):
            query['timerId'] = request.timer_id
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_jobs(
        self,
        source_id: str,
        request: main_models.ListMmsJobsRequest,
    ) -> main_models.ListMmsJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_jobs_with_options(source_id, request, headers, runtime)

    async def list_mms_jobs_async(
        self,
        source_id: str,
        request: main_models.ListMmsJobsRequest,
    ) -> main_models.ListMmsJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_jobs_with_options_async(source_id, request, headers, runtime)

    def list_mms_partitions_with_options(
        self,
        source_id: str,
        tmp_req: main_models.ListMmsPartitionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsPartitionsResponse:
        tmp_req.validate()
        request = main_models.ListMmsPartitionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.status):
            request.status_shrink = Utils.array_to_string_with_specified_style(tmp_req.status, 'status', 'json')
        query = {}
        if not DaraCore.is_null(request.db_id):
            query['dbId'] = request.db_id
        if not DaraCore.is_null(request.db_name):
            query['dbName'] = request.db_name
        if not DaraCore.is_null(request.last_ddl_time_end):
            query['lastDdlTimeEnd'] = request.last_ddl_time_end
        if not DaraCore.is_null(request.last_ddl_time_start):
            query['lastDdlTimeStart'] = request.last_ddl_time_start
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.status_shrink):
            query['status'] = request.status_shrink
        if not DaraCore.is_null(request.table_id):
            query['tableId'] = request.table_id
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        if not DaraCore.is_null(request.updated):
            query['updated'] = request.updated
        if not DaraCore.is_null(request.value):
            query['value'] = request.value
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsPartitions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/partitions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsPartitionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_partitions_with_options_async(
        self,
        source_id: str,
        tmp_req: main_models.ListMmsPartitionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsPartitionsResponse:
        tmp_req.validate()
        request = main_models.ListMmsPartitionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.status):
            request.status_shrink = Utils.array_to_string_with_specified_style(tmp_req.status, 'status', 'json')
        query = {}
        if not DaraCore.is_null(request.db_id):
            query['dbId'] = request.db_id
        if not DaraCore.is_null(request.db_name):
            query['dbName'] = request.db_name
        if not DaraCore.is_null(request.last_ddl_time_end):
            query['lastDdlTimeEnd'] = request.last_ddl_time_end
        if not DaraCore.is_null(request.last_ddl_time_start):
            query['lastDdlTimeStart'] = request.last_ddl_time_start
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.status_shrink):
            query['status'] = request.status_shrink
        if not DaraCore.is_null(request.table_id):
            query['tableId'] = request.table_id
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        if not DaraCore.is_null(request.updated):
            query['updated'] = request.updated
        if not DaraCore.is_null(request.value):
            query['value'] = request.value
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsPartitions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/partitions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsPartitionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_partitions(
        self,
        source_id: str,
        request: main_models.ListMmsPartitionsRequest,
    ) -> main_models.ListMmsPartitionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_partitions_with_options(source_id, request, headers, runtime)

    async def list_mms_partitions_async(
        self,
        source_id: str,
        request: main_models.ListMmsPartitionsRequest,
    ) -> main_models.ListMmsPartitionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_partitions_with_options_async(source_id, request, headers, runtime)

    def list_mms_tables_with_options(
        self,
        source_id: str,
        tmp_req: main_models.ListMmsTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTablesResponse:
        tmp_req.validate()
        request = main_models.ListMmsTablesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.status):
            request.status_shrink = Utils.array_to_string_with_specified_style(tmp_req.status, 'status', 'json')
        query = {}
        if not DaraCore.is_null(request.db_id):
            query['dbId'] = request.db_id
        if not DaraCore.is_null(request.db_name):
            query['dbName'] = request.db_name
        if not DaraCore.is_null(request.dst_name):
            query['dstName'] = request.dst_name
        if not DaraCore.is_null(request.dst_project_name):
            query['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.dst_schema_name):
            query['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.has_partitions):
            query['hasPartitions'] = request.has_partitions
        if not DaraCore.is_null(request.last_ddl_time_end):
            query['lastDdlTimeEnd'] = request.last_ddl_time_end
        if not DaraCore.is_null(request.last_ddl_time_start):
            query['lastDdlTimeStart'] = request.last_ddl_time_start
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.only_name):
            query['onlyName'] = request.only_name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.status_shrink):
            query['status'] = request.status_shrink
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTablesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_tables_with_options_async(
        self,
        source_id: str,
        tmp_req: main_models.ListMmsTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTablesResponse:
        tmp_req.validate()
        request = main_models.ListMmsTablesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.status):
            request.status_shrink = Utils.array_to_string_with_specified_style(tmp_req.status, 'status', 'json')
        query = {}
        if not DaraCore.is_null(request.db_id):
            query['dbId'] = request.db_id
        if not DaraCore.is_null(request.db_name):
            query['dbName'] = request.db_name
        if not DaraCore.is_null(request.dst_name):
            query['dstName'] = request.dst_name
        if not DaraCore.is_null(request.dst_project_name):
            query['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.dst_schema_name):
            query['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.has_partitions):
            query['hasPartitions'] = request.has_partitions
        if not DaraCore.is_null(request.last_ddl_time_end):
            query['lastDdlTimeEnd'] = request.last_ddl_time_end
        if not DaraCore.is_null(request.last_ddl_time_start):
            query['lastDdlTimeStart'] = request.last_ddl_time_start
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.only_name):
            query['onlyName'] = request.only_name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.status_shrink):
            query['status'] = request.status_shrink
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTablesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_tables(
        self,
        source_id: str,
        request: main_models.ListMmsTablesRequest,
    ) -> main_models.ListMmsTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_tables_with_options(source_id, request, headers, runtime)

    async def list_mms_tables_async(
        self,
        source_id: str,
        request: main_models.ListMmsTablesRequest,
    ) -> main_models.ListMmsTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_tables_with_options_async(source_id, request, headers, runtime)

    def list_mms_task_logs_with_options(
        self,
        source_id: str,
        task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTaskLogsResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTaskLogs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks/{DaraURL.percent_encode(task_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTaskLogsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_task_logs_with_options_async(
        self,
        source_id: str,
        task_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTaskLogsResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTaskLogs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks/{DaraURL.percent_encode(task_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTaskLogsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_task_logs(
        self,
        source_id: str,
        task_id: str,
    ) -> main_models.ListMmsTaskLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_task_logs_with_options(source_id, task_id, headers, runtime)

    async def list_mms_task_logs_async(
        self,
        source_id: str,
        task_id: str,
    ) -> main_models.ListMmsTaskLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_task_logs_with_options_async(source_id, task_id, headers, runtime)

    def list_mms_tasks_with_options(
        self,
        source_id: str,
        request: main_models.ListMmsTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dst_db_name):
            query['dstDbName'] = request.dst_db_name
        if not DaraCore.is_null(request.dst_table_name):
            query['dstTableName'] = request.dst_table_name
        if not DaraCore.is_null(request.job_id):
            query['jobId'] = request.job_id
        if not DaraCore.is_null(request.job_name):
            query['jobName'] = request.job_name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.src_db_name):
            query['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_table_name):
            query['srcTableName'] = request.src_table_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTasks',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_tasks_with_options_async(
        self,
        source_id: str,
        request: main_models.ListMmsTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dst_db_name):
            query['dstDbName'] = request.dst_db_name
        if not DaraCore.is_null(request.dst_table_name):
            query['dstTableName'] = request.dst_table_name
        if not DaraCore.is_null(request.job_id):
            query['jobId'] = request.job_id
        if not DaraCore.is_null(request.job_name):
            query['jobName'] = request.job_name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition):
            query['partition'] = request.partition
        if not DaraCore.is_null(request.src_db_name):
            query['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_table_name):
            query['srcTableName'] = request.src_table_name
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.sorter):
            query['sorter'] = request.sorter
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTasks',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_tasks(
        self,
        source_id: str,
        request: main_models.ListMmsTasksRequest,
    ) -> main_models.ListMmsTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_tasks_with_options(source_id, request, headers, runtime)

    async def list_mms_tasks_async(
        self,
        source_id: str,
        request: main_models.ListMmsTasksRequest,
    ) -> main_models.ListMmsTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_tasks_with_options_async(source_id, request, headers, runtime)

    def list_mms_timer_logs_with_options(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.ListMmsTimerLogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTimerLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTimerLogs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTimerLogsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_timer_logs_with_options_async(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.ListMmsTimerLogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTimerLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTimerLogs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTimerLogsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_timer_logs(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.ListMmsTimerLogsRequest,
    ) -> main_models.ListMmsTimerLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_timer_logs_with_options(source_id, timer_id, request, headers, runtime)

    async def list_mms_timer_logs_async(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.ListMmsTimerLogsRequest,
    ) -> main_models.ListMmsTimerLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_timer_logs_with_options_async(source_id, timer_id, request, headers, runtime)

    def list_mms_timers_with_options(
        self,
        source_id: str,
        request: main_models.ListMmsTimersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTimersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.src_db_name):
            query['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_table_name):
            query['srcTableName'] = request.src_table_name
        if not DaraCore.is_null(request.stopped):
            query['stopped'] = request.stopped
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTimers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTimersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mms_timers_with_options_async(
        self,
        source_id: str,
        request: main_models.ListMmsTimersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMmsTimersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.src_db_name):
            query['srcDbName'] = request.src_db_name
        if not DaraCore.is_null(request.src_table_name):
            query['srcTableName'] = request.src_table_name
        if not DaraCore.is_null(request.stopped):
            query['stopped'] = request.stopped
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMmsTimers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMmsTimersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mms_timers(
        self,
        source_id: str,
        request: main_models.ListMmsTimersRequest,
    ) -> main_models.ListMmsTimersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mms_timers_with_options(source_id, request, headers, runtime)

    async def list_mms_timers_async(
        self,
        source_id: str,
        request: main_models.ListMmsTimersRequest,
    ) -> main_models.ListMmsTimersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mms_timers_with_options_async(source_id, request, headers, runtime)

    def list_mv_recommendation_job_info_with_options(
        self,
        project_name: str,
        id: str,
        request: main_models.ListMvRecommendationJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMvRecommendationJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMvRecommendationJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/mvRecommendations/{DaraURL.percent_encode(id)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMvRecommendationJobInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mv_recommendation_job_info_with_options_async(
        self,
        project_name: str,
        id: str,
        request: main_models.ListMvRecommendationJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMvRecommendationJobInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMvRecommendationJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/mvRecommendations/{DaraURL.percent_encode(id)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMvRecommendationJobInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mv_recommendation_job_info(
        self,
        project_name: str,
        id: str,
        request: main_models.ListMvRecommendationJobInfoRequest,
    ) -> main_models.ListMvRecommendationJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mv_recommendation_job_info_with_options(project_name, id, request, headers, runtime)

    async def list_mv_recommendation_job_info_async(
        self,
        project_name: str,
        id: str,
        request: main_models.ListMvRecommendationJobInfoRequest,
    ) -> main_models.ListMvRecommendationJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mv_recommendation_job_info_with_options_async(project_name, id, request, headers, runtime)

    def list_mv_recommendations_with_options(
        self,
        request: main_models.ListMvRecommendationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMvRecommendationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMvRecommendations',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/mvRecommendations/projects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMvRecommendationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mv_recommendations_with_options_async(
        self,
        request: main_models.ListMvRecommendationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMvRecommendationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMvRecommendations',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/mvRecommendations/projects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMvRecommendationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mv_recommendations(
        self,
        request: main_models.ListMvRecommendationsRequest,
    ) -> main_models.ListMvRecommendationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mv_recommendations_with_options(request, headers, runtime)

    async def list_mv_recommendations_async(
        self,
        request: main_models.ListMvRecommendationsRequest,
    ) -> main_models.ListMvRecommendationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mv_recommendations_with_options_async(request, headers, runtime)

    def list_mv_recommendations_by_project_with_options(
        self,
        project_name: str,
        request: main_models.ListMvRecommendationsByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMvRecommendationsByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMvRecommendationsByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/mvRecommendations/projects/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMvRecommendationsByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_mv_recommendations_by_project_with_options_async(
        self,
        project_name: str,
        request: main_models.ListMvRecommendationsByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMvRecommendationsByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMvRecommendationsByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/mvRecommendations/projects/{DaraURL.percent_encode(project_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMvRecommendationsByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_mv_recommendations_by_project(
        self,
        project_name: str,
        request: main_models.ListMvRecommendationsByProjectRequest,
    ) -> main_models.ListMvRecommendationsByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_mv_recommendations_by_project_with_options(project_name, request, headers, runtime)

    async def list_mv_recommendations_by_project_async(
        self,
        project_name: str,
        request: main_models.ListMvRecommendationsByProjectRequest,
    ) -> main_models.ListMvRecommendationsByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_mv_recommendations_by_project_with_options_async(project_name, request, headers, runtime)

    def list_my_focus_resource_with_options(
        self,
        tmp_req: main_models.ListMyFocusResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMyFocusResourceResponse:
        tmp_req.validate()
        request = main_models.ListMyFocusResourceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.res_types):
            request.res_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.res_types, 'resTypes', 'json')
        query = {}
        if not DaraCore.is_null(request.res_types_shrink):
            query['resTypes'] = request.res_types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMyFocusResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/myFocusResource',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMyFocusResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_my_focus_resource_with_options_async(
        self,
        tmp_req: main_models.ListMyFocusResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMyFocusResourceResponse:
        tmp_req.validate()
        request = main_models.ListMyFocusResourceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.res_types):
            request.res_types_shrink = Utils.array_to_string_with_specified_style(tmp_req.res_types, 'resTypes', 'json')
        query = {}
        if not DaraCore.is_null(request.res_types_shrink):
            query['resTypes'] = request.res_types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMyFocusResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/myFocusResource',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMyFocusResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_my_focus_resource(
        self,
        request: main_models.ListMyFocusResourceRequest,
    ) -> main_models.ListMyFocusResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_my_focus_resource_with_options(request, headers, runtime)

    async def list_my_focus_resource_async(
        self,
        request: main_models.ListMyFocusResourceRequest,
    ) -> main_models.ListMyFocusResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_my_focus_resource_with_options_async(request, headers, runtime)

    def list_network_links_with_options(
        self,
        request: main_models.ListNetworkLinksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListNetworkLinksResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListNetworkLinks',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNetworkLinksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_network_links_with_options_async(
        self,
        request: main_models.ListNetworkLinksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListNetworkLinksResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListNetworkLinks',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNetworkLinksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_network_links(
        self,
        request: main_models.ListNetworkLinksRequest,
    ) -> main_models.ListNetworkLinksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_network_links_with_options(request, headers, runtime)

    async def list_network_links_async(
        self,
        request: main_models.ListNetworkLinksRequest,
    ) -> main_models.ListNetworkLinksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_network_links_with_options_async(request, headers, runtime)

    def list_outbound_internet_address_with_options(
        self,
        project_name: str,
        request: main_models.ListOutboundInternetAddressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOutboundInternetAddressResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListOutboundInternetAddress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/outboundInternetAddress',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOutboundInternetAddressResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_outbound_internet_address_with_options_async(
        self,
        project_name: str,
        request: main_models.ListOutboundInternetAddressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListOutboundInternetAddressResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListOutboundInternetAddress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/outboundInternetAddress',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOutboundInternetAddressResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_outbound_internet_address(
        self,
        project_name: str,
        request: main_models.ListOutboundInternetAddressRequest,
    ) -> main_models.ListOutboundInternetAddressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_outbound_internet_address_with_options(project_name, request, headers, runtime)

    async def list_outbound_internet_address_async(
        self,
        project_name: str,
        request: main_models.ListOutboundInternetAddressRequest,
    ) -> main_models.ListOutboundInternetAddressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_outbound_internet_address_with_options_async(project_name, request, headers, runtime)

    def list_packages_with_options(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPackagesResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListPackages',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPackagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_packages_with_options_async(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPackagesResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListPackages',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPackagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_packages(
        self,
        project_name: str,
    ) -> main_models.ListPackagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_packages_with_options(project_name, headers, runtime)

    async def list_packages_async(
        self,
        project_name: str,
    ) -> main_models.ListPackagesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_packages_with_options_async(project_name, headers, runtime)

    def list_periodic_task_jobs_with_options(
        self,
        project: str,
        name: str,
        request: main_models.ListPeriodicTaskJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPeriodicTaskJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPeriodicTaskJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/periodicTasks/{DaraURL.percent_encode(name)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPeriodicTaskJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_periodic_task_jobs_with_options_async(
        self,
        project: str,
        name: str,
        request: main_models.ListPeriodicTaskJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPeriodicTaskJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPeriodicTaskJobs',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/periodicTasks/{DaraURL.percent_encode(name)}/jobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPeriodicTaskJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_periodic_task_jobs(
        self,
        project: str,
        name: str,
        request: main_models.ListPeriodicTaskJobsRequest,
    ) -> main_models.ListPeriodicTaskJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_periodic_task_jobs_with_options(project, name, request, headers, runtime)

    async def list_periodic_task_jobs_async(
        self,
        project: str,
        name: str,
        request: main_models.ListPeriodicTaskJobsRequest,
    ) -> main_models.ListPeriodicTaskJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_periodic_task_jobs_with_options_async(project, name, request, headers, runtime)

    def list_periodic_tasks_with_options(
        self,
        project: str,
        request: main_models.ListPeriodicTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPeriodicTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.task_name_prefix):
            query['taskNamePrefix'] = request.task_name_prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPeriodicTasks',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/periodicTasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPeriodicTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_periodic_tasks_with_options_async(
        self,
        project: str,
        request: main_models.ListPeriodicTasksRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListPeriodicTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.task_name_prefix):
            query['taskNamePrefix'] = request.task_name_prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListPeriodicTasks',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project)}/periodicTasks',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListPeriodicTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_periodic_tasks(
        self,
        project: str,
        request: main_models.ListPeriodicTasksRequest,
    ) -> main_models.ListPeriodicTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_periodic_tasks_with_options(project, request, headers, runtime)

    async def list_periodic_tasks_async(
        self,
        project: str,
        request: main_models.ListPeriodicTasksRequest,
    ) -> main_models.ListPeriodicTasksResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_periodic_tasks_with_options_async(project, request, headers, runtime)

    def list_project_dr_progress_with_options(
        self,
        request: main_models.ListProjectDrProgressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectDrProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjectDrProgress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveriesProgress',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectDrProgressResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_project_dr_progress_with_options_async(
        self,
        request: main_models.ListProjectDrProgressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectDrProgressResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjectDrProgress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/disasterRecoveriesProgress',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectDrProgressResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_project_dr_progress(
        self,
        request: main_models.ListProjectDrProgressRequest,
    ) -> main_models.ListProjectDrProgressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_project_dr_progress_with_options(request, headers, runtime)

    async def list_project_dr_progress_async(
        self,
        request: main_models.ListProjectDrProgressRequest,
    ) -> main_models.ListProjectDrProgressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_project_dr_progress_with_options_async(request, headers, runtime)

    def list_project_mv_recommendations_with_options(
        self,
        project_name: str,
        request: main_models.ListProjectMvRecommendationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectMvRecommendationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjectMvRecommendations',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/mvRecommendations',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectMvRecommendationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_project_mv_recommendations_with_options_async(
        self,
        project_name: str,
        request: main_models.ListProjectMvRecommendationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectMvRecommendationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.order):
            query['order'] = request.order
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.sort_field):
            query['sortField'] = request.sort_field
        if not DaraCore.is_null(request.table_name):
            query['tableName'] = request.table_name
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjectMvRecommendations',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project_name)}/mvRecommendations',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectMvRecommendationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_project_mv_recommendations(
        self,
        project_name: str,
        request: main_models.ListProjectMvRecommendationsRequest,
    ) -> main_models.ListProjectMvRecommendationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_project_mv_recommendations_with_options(project_name, request, headers, runtime)

    async def list_project_mv_recommendations_async(
        self,
        project_name: str,
        request: main_models.ListProjectMvRecommendationsRequest,
    ) -> main_models.ListProjectMvRecommendationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_project_mv_recommendations_with_options_async(project_name, request, headers, runtime)

    def list_project_users_with_options(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectUsersResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListProjectUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_project_users_with_options_async(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectUsersResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListProjectUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_project_users(
        self,
        project_name: str,
    ) -> main_models.ListProjectUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_project_users_with_options(project_name, headers, runtime)

    async def list_project_users_async(
        self,
        project_name: str,
    ) -> main_models.ListProjectUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_project_users_with_options_async(project_name, headers, runtime)

    def list_projects_with_options(
        self,
        request: main_models.ListProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.list_system_catalog):
            query['listSystemCatalog'] = request.list_system_catalog
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.quota_name):
            query['quotaName'] = request.quota_name
        if not DaraCore.is_null(request.quota_nick_name):
            query['quotaNickName'] = request.quota_nick_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sale_tags):
            query['saleTags'] = request.sale_tags
        if not DaraCore.is_null(request.sort_by):
            query['sortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['sortOrder'] = request.sort_order
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_projects_with_options_async(
        self,
        request: main_models.ListProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.list_system_catalog):
            query['listSystemCatalog'] = request.list_system_catalog
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.quota_name):
            query['quotaName'] = request.quota_name
        if not DaraCore.is_null(request.quota_nick_name):
            query['quotaNickName'] = request.quota_nick_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sale_tags):
            query['saleTags'] = request.sale_tags
        if not DaraCore.is_null(request.sort_by):
            query['sortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['sortOrder'] = request.sort_order
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_projects(
        self,
        request: main_models.ListProjectsRequest,
    ) -> main_models.ListProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_projects_with_options(request, headers, runtime)

    async def list_projects_async(
        self,
        request: main_models.ListProjectsRequest,
    ) -> main_models.ListProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_projects_with_options_async(request, headers, runtime)

    def list_quota_routing_rules_with_options(
        self,
        request: main_models.ListQuotaRoutingRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotaRoutingRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuotaRoutingRules',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotaRoutingRulesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_quota_routing_rules_with_options_async(
        self,
        request: main_models.ListQuotaRoutingRulesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotaRoutingRulesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuotaRoutingRules',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotaRoutingRulesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_quota_routing_rules(
        self,
        request: main_models.ListQuotaRoutingRulesRequest,
    ) -> main_models.ListQuotaRoutingRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_quota_routing_rules_with_options(request, headers, runtime)

    async def list_quota_routing_rules_async(
        self,
        request: main_models.ListQuotaRoutingRulesRequest,
    ) -> main_models.ListQuotaRoutingRulesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_quota_routing_rules_with_options_async(request, headers, runtime)

    def list_quotas_with_options(
        self,
        request: main_models.ListQuotasRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_type):
            query['billingType'] = request.billing_type
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.product_id):
            query['productId'] = request.product_id
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sale_tags):
            query['saleTags'] = request.sale_tags
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuotas',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotasResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_quotas_with_options_async(
        self,
        request: main_models.ListQuotasRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_type):
            query['billingType'] = request.billing_type
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.product_id):
            query['productId'] = request.product_id
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.sale_tags):
            query['saleTags'] = request.sale_tags
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuotas',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_quotas(
        self,
        request: main_models.ListQuotasRequest,
    ) -> main_models.ListQuotasResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_quotas_with_options(request, headers, runtime)

    async def list_quotas_async(
        self,
        request: main_models.ListQuotasRequest,
    ) -> main_models.ListQuotasResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_quotas_with_options_async(request, headers, runtime)

    def list_quotas_plans_with_options(
        self,
        nickname: str,
        request: main_models.ListQuotasPlansRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotasPlansResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuotasPlans',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotasPlansResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_quotas_plans_with_options_async(
        self,
        nickname: str,
        request: main_models.ListQuotasPlansRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotasPlansResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuotasPlans',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotasPlansResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_quotas_plans(
        self,
        nickname: str,
        request: main_models.ListQuotasPlansRequest,
    ) -> main_models.ListQuotasPlansResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_quotas_plans_with_options(nickname, request, headers, runtime)

    async def list_quotas_plans_async(
        self,
        nickname: str,
        request: main_models.ListQuotasPlansRequest,
    ) -> main_models.ListQuotasPlansResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_quotas_plans_with_options_async(nickname, request, headers, runtime)

    def list_resource_package_with_options(
        self,
        request: main_models.ListResourcePackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListResourcePackageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListResourcePackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resourcePackages/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListResourcePackageResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_resource_package_with_options_async(
        self,
        request: main_models.ListResourcePackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListResourcePackageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListResourcePackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/resourcePackages/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListResourcePackageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_resource_package(
        self,
        request: main_models.ListResourcePackageRequest,
    ) -> main_models.ListResourcePackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_resource_package_with_options(request, headers, runtime)

    async def list_resource_package_async(
        self,
        request: main_models.ListResourcePackageRequest,
    ) -> main_models.ListResourcePackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_resource_package_with_options_async(request, headers, runtime)

    def list_resources_with_options(
        self,
        project_name: str,
        request: main_models.ListResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/resources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_resources_with_options_async(
        self,
        project_name: str,
        request: main_models.ListResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/resources',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_resources(
        self,
        project_name: str,
        request: main_models.ListResourcesRequest,
    ) -> main_models.ListResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_resources_with_options(project_name, request, headers, runtime)

    async def list_resources_async(
        self,
        project_name: str,
        request: main_models.ListResourcesRequest,
    ) -> main_models.ListResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_resources_with_options_async(project_name, request, headers, runtime)

    def list_roles_with_options(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRolesResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListRoles',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRolesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_roles_with_options_async(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRolesResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListRoles',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRolesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_roles(
        self,
        project_name: str,
    ) -> main_models.ListRolesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_roles_with_options(project_name, headers, runtime)

    async def list_roles_async(
        self,
        project_name: str,
    ) -> main_models.ListRolesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_roles_with_options_async(project_name, headers, runtime)

    def list_schemas_with_options(
        self,
        project_name: str,
        request: main_models.ListSchemasRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSchemasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSchemas',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/schemas',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSchemasResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_schemas_with_options_async(
        self,
        project_name: str,
        request: main_models.ListSchemasRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSchemasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSchemas',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/schemas',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSchemasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_schemas(
        self,
        project_name: str,
        request: main_models.ListSchemasRequest,
    ) -> main_models.ListSchemasResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_schemas_with_options(project_name, request, headers, runtime)

    async def list_schemas_async(
        self,
        project_name: str,
        request: main_models.ListSchemasRequest,
    ) -> main_models.ListSchemasResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_schemas_with_options_async(project_name, request, headers, runtime)

    def list_similar_job_infos_with_options(
        self,
        request: main_models.ListSimilarJobInfosRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSimilarJobInfosResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.id):
            query['id'] = request.id
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSimilarJobInfos',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/similarJobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSimilarJobInfosResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_similar_job_infos_with_options_async(
        self,
        request: main_models.ListSimilarJobInfosRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSimilarJobInfosResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.from_):
            query['from'] = request.from_
        if not DaraCore.is_null(request.id):
            query['id'] = request.id
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.to):
            query['to'] = request.to
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSimilarJobInfos',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobs/similarJobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSimilarJobInfosResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_similar_job_infos(
        self,
        request: main_models.ListSimilarJobInfosRequest,
    ) -> main_models.ListSimilarJobInfosResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_similar_job_infos_with_options(request, headers, runtime)

    async def list_similar_job_infos_async(
        self,
        request: main_models.ListSimilarJobInfosRequest,
    ) -> main_models.ListSimilarJobInfosResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_similar_job_infos_with_options_async(request, headers, runtime)

    def list_storage_partitions_info_with_options(
        self,
        project: str,
        table: str,
        tmp_req: main_models.ListStoragePartitionsInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListStoragePartitionsInfoResponse:
        tmp_req.validate()
        request = main_models.ListStoragePartitionsInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.types):
            request.types_shrink = Utils.array_to_string_with_specified_style(tmp_req.types, 'types', 'simple')
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition_prefix):
            query['partitionPrefix'] = request.partition_prefix
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.types_shrink):
            query['types'] = request.types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListStoragePartitionsInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/partitionsInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListStoragePartitionsInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_storage_partitions_info_with_options_async(
        self,
        project: str,
        table: str,
        tmp_req: main_models.ListStoragePartitionsInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListStoragePartitionsInfoResponse:
        tmp_req.validate()
        request = main_models.ListStoragePartitionsInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.types):
            request.types_shrink = Utils.array_to_string_with_specified_style(tmp_req.types, 'types', 'simple')
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.partition_prefix):
            query['partitionPrefix'] = request.partition_prefix
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.types_shrink):
            query['types'] = request.types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListStoragePartitionsInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/projects/{DaraURL.percent_encode(project)}/tables/{DaraURL.percent_encode(table)}/partitionsInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListStoragePartitionsInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_storage_partitions_info(
        self,
        project: str,
        table: str,
        request: main_models.ListStoragePartitionsInfoRequest,
    ) -> main_models.ListStoragePartitionsInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_storage_partitions_info_with_options(project, table, request, headers, runtime)

    async def list_storage_partitions_info_async(
        self,
        project: str,
        table: str,
        request: main_models.ListStoragePartitionsInfoRequest,
    ) -> main_models.ListStoragePartitionsInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_storage_partitions_info_with_options_async(project, table, request, headers, runtime)

    def list_storage_projects_info_with_options(
        self,
        request: main_models.ListStorageProjectsInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListStorageProjectsInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_prefix):
            query['projectPrefix'] = request.project_prefix
        if not DaraCore.is_null(request.recent_days):
            query['recentDays'] = request.recent_days
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListStorageProjectsInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/projectsInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListStorageProjectsInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_storage_projects_info_with_options_async(
        self,
        request: main_models.ListStorageProjectsInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListStorageProjectsInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_prefix):
            query['projectPrefix'] = request.project_prefix
        if not DaraCore.is_null(request.recent_days):
            query['recentDays'] = request.recent_days
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListStorageProjectsInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/projectsInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListStorageProjectsInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_storage_projects_info(
        self,
        request: main_models.ListStorageProjectsInfoRequest,
    ) -> main_models.ListStorageProjectsInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_storage_projects_info_with_options(request, headers, runtime)

    async def list_storage_projects_info_async(
        self,
        request: main_models.ListStorageProjectsInfoRequest,
    ) -> main_models.ListStorageProjectsInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_storage_projects_info_with_options_async(request, headers, runtime)

    def list_storage_tables_info_with_options(
        self,
        project: str,
        tmp_req: main_models.ListStorageTablesInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListStorageTablesInfoResponse:
        tmp_req.validate()
        request = main_models.ListStorageTablesInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.types):
            request.types_shrink = Utils.array_to_string_with_specified_style(tmp_req.types, 'types', 'simple')
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.recent_days):
            query['recentDays'] = request.recent_days
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.table_prefix):
            query['tablePrefix'] = request.table_prefix
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.types_shrink):
            query['types'] = request.types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListStorageTablesInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/projects/{DaraURL.percent_encode(project)}/tablesInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListStorageTablesInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_storage_tables_info_with_options_async(
        self,
        project: str,
        tmp_req: main_models.ListStorageTablesInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListStorageTablesInfoResponse:
        tmp_req.validate()
        request = main_models.ListStorageTablesInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.types):
            request.types_shrink = Utils.array_to_string_with_specified_style(tmp_req.types, 'types', 'simple')
        query = {}
        if not DaraCore.is_null(request.asc_order):
            query['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.date):
            query['date'] = request.date
        if not DaraCore.is_null(request.order_column):
            query['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.recent_days):
            query['recentDays'] = request.recent_days
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.schema):
            query['schema'] = request.schema
        if not DaraCore.is_null(request.table_prefix):
            query['tablePrefix'] = request.table_prefix
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.types_shrink):
            query['types'] = request.types_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListStorageTablesInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/storage/projects/{DaraURL.percent_encode(project)}/tablesInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListStorageTablesInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_storage_tables_info(
        self,
        project: str,
        request: main_models.ListStorageTablesInfoRequest,
    ) -> main_models.ListStorageTablesInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_storage_tables_info_with_options(project, request, headers, runtime)

    async def list_storage_tables_info_async(
        self,
        project: str,
        request: main_models.ListStorageTablesInfoRequest,
    ) -> main_models.ListStorageTablesInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_storage_tables_info_with_options_async(project, request, headers, runtime)

    def list_table_partitions_with_options(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListTablePartitionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTablePartitionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.partition_spec):
            query['partitionSpec'] = request.partition_spec
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTablePartitions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}/partitions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTablePartitionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_table_partitions_with_options_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListTablePartitionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTablePartitionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.partition_spec):
            query['partitionSpec'] = request.partition_spec
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTablePartitions',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}/partitions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTablePartitionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_table_partitions(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListTablePartitionsRequest,
    ) -> main_models.ListTablePartitionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_table_partitions_with_options(project_name, table_name, request, headers, runtime)

    async def list_table_partitions_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.ListTablePartitionsRequest,
    ) -> main_models.ListTablePartitionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_table_partitions_with_options_async(project_name, table_name, request, headers, runtime)

    def list_tables_with_options(
        self,
        project_name: str,
        request: main_models.ListTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTablesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTablesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tables_with_options_async(
        self,
        project_name: str,
        request: main_models.ListTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTablesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTablesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tables(
        self,
        project_name: str,
        request: main_models.ListTablesRequest,
    ) -> main_models.ListTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_tables_with_options(project_name, request, headers, runtime)

    async def list_tables_async(
        self,
        project_name: str,
        request: main_models.ListTablesRequest,
    ) -> main_models.ListTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_tables_with_options_async(project_name, request, headers, runtime)

    def list_tag_resources_with_options(
        self,
        tmp_req: main_models.ListTagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        tmp_req.validate()
        request = main_models.ListTagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'ResourceId', 'simple')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'Tag', 'json')
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['ResourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['Tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tag_resources_with_options_async(
        self,
        tmp_req: main_models.ListTagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        tmp_req.validate()
        request = main_models.ListTagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'ResourceId', 'simple')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'Tag', 'json')
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['ResourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['Tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tag_resources(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_tag_resources_with_options(request, headers, runtime)

    async def list_tag_resources_async(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_tag_resources_with_options_async(request, headers, runtime)

    def list_tenant_object_bindings_by_async_with_options(
        self,
        request: main_models.ListTenantObjectBindingsByAsyncRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTenantObjectBindingsByAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key):
            query['key'] = request.key
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTenantObjectBindingsByAsync',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/objectBindingsByAsync',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTenantObjectBindingsByAsyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tenant_object_bindings_by_async_with_options_async(
        self,
        request: main_models.ListTenantObjectBindingsByAsyncRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTenantObjectBindingsByAsyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.key):
            query['key'] = request.key
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTenantObjectBindingsByAsync',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/objectBindingsByAsync',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTenantObjectBindingsByAsyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tenant_object_bindings_by_async(
        self,
        request: main_models.ListTenantObjectBindingsByAsyncRequest,
    ) -> main_models.ListTenantObjectBindingsByAsyncResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_tenant_object_bindings_by_async_with_options(request, headers, runtime)

    async def list_tenant_object_bindings_by_async_async(
        self,
        request: main_models.ListTenantObjectBindingsByAsyncRequest,
    ) -> main_models.ListTenantObjectBindingsByAsyncResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_tenant_object_bindings_by_async_with_options_async(request, headers, runtime)

    def list_tenant_users_with_options(
        self,
        request: main_models.ListTenantUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTenantUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTenantUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTenantUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tenant_users_with_options_async(
        self,
        request: main_models.ListTenantUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTenantUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTenantUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTenantUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tenant_users(
        self,
        request: main_models.ListTenantUsersRequest,
    ) -> main_models.ListTenantUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_tenant_users_with_options(request, headers, runtime)

    async def list_tenant_users_async(
        self,
        request: main_models.ListTenantUsersRequest,
    ) -> main_models.ListTenantUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_tenant_users_with_options_async(request, headers, runtime)

    def list_top_job_info_with_options(
        self,
        metric: str,
        tmp_req: main_models.ListTopJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTopJobInfoResponse:
        tmp_req.validate()
        request = main_models.ListTopJobInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.project_list):
            request.project_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.project_list, 'projectList', 'simple')
        if not DaraCore.is_null(tmp_req.quota_nickname_list):
            request.quota_nickname_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.quota_nickname_list, 'quotaNicknameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.job_info_type):
            query['jobInfoType'] = request.job_info_type
        if not DaraCore.is_null(request.project_list_shrink):
            query['projectList'] = request.project_list_shrink
        if not DaraCore.is_null(request.quota_nickname_list_shrink):
            query['quotaNicknameList'] = request.quota_nickname_list_shrink
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.top_n):
            query['topN'] = request.top_n
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTopJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/job/{DaraURL.percent_encode(metric)}/topN',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTopJobInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_top_job_info_with_options_async(
        self,
        metric: str,
        tmp_req: main_models.ListTopJobInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTopJobInfoResponse:
        tmp_req.validate()
        request = main_models.ListTopJobInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.project_list):
            request.project_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.project_list, 'projectList', 'simple')
        if not DaraCore.is_null(tmp_req.quota_nickname_list):
            request.quota_nickname_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.quota_nickname_list, 'quotaNicknameList', 'simple')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.job_info_type):
            query['jobInfoType'] = request.job_info_type
        if not DaraCore.is_null(request.project_list_shrink):
            query['projectList'] = request.project_list_shrink
        if not DaraCore.is_null(request.quota_nickname_list_shrink):
            query['quotaNicknameList'] = request.quota_nickname_list_shrink
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        if not DaraCore.is_null(request.top_n):
            query['topN'] = request.top_n
        if not DaraCore.is_null(request.type):
            query['type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTopJobInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/analysis/job/{DaraURL.percent_encode(metric)}/topN',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTopJobInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_top_job_info(
        self,
        metric: str,
        request: main_models.ListTopJobInfoRequest,
    ) -> main_models.ListTopJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_top_job_info_with_options(metric, request, headers, runtime)

    async def list_top_job_info_async(
        self,
        metric: str,
        request: main_models.ListTopJobInfoRequest,
    ) -> main_models.ListTopJobInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_top_job_info_with_options_async(metric, request, headers, runtime)

    def list_user_resource_with_options(
        self,
        request: main_models.ListUserResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUserResourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_method):
            query['billingMethod'] = request.billing_method
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUserResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/userResources/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUserResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_user_resource_with_options_async(
        self,
        request: main_models.ListUserResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUserResourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.billing_method):
            query['billingMethod'] = request.billing_method
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUserResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/userResources/',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUserResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_user_resource(
        self,
        request: main_models.ListUserResourceRequest,
    ) -> main_models.ListUserResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_user_resource_with_options(request, headers, runtime)

    async def list_user_resource_async(
        self,
        request: main_models.ListUserResourceRequest,
    ) -> main_models.ListUserResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_user_resource_with_options_async(request, headers, runtime)

    def list_users_with_options(
        self,
        request: main_models.ListUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_users_with_options_async(
        self,
        request: main_models.ListUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_users(
        self,
        request: main_models.ListUsersRequest,
    ) -> main_models.ListUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_users_with_options(request, headers, runtime)

    async def list_users_async(
        self,
        request: main_models.ListUsersRequest,
    ) -> main_models.ListUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_users_with_options_async(request, headers, runtime)

    def list_users_by_role_with_options(
        self,
        project_name: str,
        role_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUsersByRoleResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListUsersByRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUsersByRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_users_by_role_with_options_async(
        self,
        project_name: str,
        role_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUsersByRoleResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListUsersByRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/users',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUsersByRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_users_by_role(
        self,
        project_name: str,
        role_name: str,
    ) -> main_models.ListUsersByRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_users_by_role_with_options(project_name, role_name, headers, runtime)

    async def list_users_by_role_async(
        self,
        project_name: str,
        role_name: str,
    ) -> main_models.ListUsersByRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_users_by_role_with_options_async(project_name, role_name, headers, runtime)

    def list_users_info_by_project_with_options(
        self,
        project_name: str,
        request: main_models.ListUsersInfoByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUsersInfoByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUsersInfoByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/usersInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUsersInfoByProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_users_info_by_project_with_options_async(
        self,
        project_name: str,
        request: main_models.ListUsersInfoByProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListUsersInfoByProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListUsersInfoByProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/usersInfo',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListUsersInfoByProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_users_info_by_project(
        self,
        project_name: str,
        request: main_models.ListUsersInfoByProjectRequest,
    ) -> main_models.ListUsersInfoByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_users_info_by_project_with_options(project_name, request, headers, runtime)

    async def list_users_info_by_project_async(
        self,
        project_name: str,
        request: main_models.ListUsersInfoByProjectRequest,
    ) -> main_models.ListUsersInfoByProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_users_info_by_project_with_options_async(project_name, request, headers, runtime)

    def list_vsw_zones_by_region_with_options(
        self,
        request: main_models.ListVswZonesByRegionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListVswZonesByRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVswZonesByRegion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/listVswZonesByRegion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVswZonesByRegionResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_vsw_zones_by_region_with_options_async(
        self,
        request: main_models.ListVswZonesByRegionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListVswZonesByRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVswZonesByRegion',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/listVswZonesByRegion',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVswZonesByRegionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_vsw_zones_by_region(
        self,
        request: main_models.ListVswZonesByRegionRequest,
    ) -> main_models.ListVswZonesByRegionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_vsw_zones_by_region_with_options(request, headers, runtime)

    async def list_vsw_zones_by_region_async(
        self,
        request: main_models.ListVswZonesByRegionRequest,
    ) -> main_models.ListVswZonesByRegionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_vsw_zones_by_region_with_options_async(request, headers, runtime)

    def livy_proxy_with_options(
        self,
        livy_server_name: str,
        request: main_models.LivyProxyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.LivyProxyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.body):
            body['body'] = request.body
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.uri):
            body['uri'] = request.uri
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LivyProxy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}/livy-proxy',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LivyProxyResponse(),
            self.call_api(params, req, runtime)
        )

    async def livy_proxy_with_options_async(
        self,
        livy_server_name: str,
        request: main_models.LivyProxyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.LivyProxyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.body):
            body['body'] = request.body
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.uri):
            body['uri'] = request.uri
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LivyProxy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}/livy-proxy',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LivyProxyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def livy_proxy(
        self,
        livy_server_name: str,
        request: main_models.LivyProxyRequest,
    ) -> main_models.LivyProxyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.livy_proxy_with_options(livy_server_name, request, headers, runtime)

    async def livy_proxy_async(
        self,
        livy_server_name: str,
        request: main_models.LivyProxyRequest,
    ) -> main_models.LivyProxyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.livy_proxy_with_options_async(livy_server_name, request, headers, runtime)

    def message_info_with_options(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.MessageInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.MessageInfoResponse:
        tmp_req.validate()
        request = main_models.MessageInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MessageInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/message',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MessageInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def message_info_with_options_async(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.MessageInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.MessageInfoResponse:
        tmp_req.validate()
        request = main_models.MessageInfoShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MessageInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/message',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MessageInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def message_info(
        self,
        project: str,
        instance: str,
        request: main_models.MessageInfoRequest,
    ) -> main_models.MessageInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.message_info_with_options(project, instance, request, headers, runtime)

    async def message_info_async(
        self,
        project: str,
        instance: str,
        request: main_models.MessageInfoRequest,
    ) -> main_models.MessageInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.message_info_with_options_async(project, instance, request, headers, runtime)

    def operate_odps_catalog_with_options(
        self,
        request: main_models.OperateOdpsCatalogRequest,
        headers: main_models.OperateOdpsCatalogHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.OperateOdpsCatalogResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.body):
            body['body'] = request.body
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.path_name):
            body['pathName'] = request.path_name
        if not DaraCore.is_null(request.search_params):
            body['searchParams'] = request.search_params
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.ak_proven):
            real_headers['AkProven'] = str(headers.ak_proven)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OperateOdpsCatalog',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/odpsCatalogs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OperateOdpsCatalogResponse(),
            self.call_api(params, req, runtime)
        )

    async def operate_odps_catalog_with_options_async(
        self,
        request: main_models.OperateOdpsCatalogRequest,
        headers: main_models.OperateOdpsCatalogHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.OperateOdpsCatalogResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.body):
            body['body'] = request.body
        if not DaraCore.is_null(request.headers):
            body['headers'] = request.headers
        if not DaraCore.is_null(request.method):
            body['method'] = request.method
        if not DaraCore.is_null(request.path_name):
            body['pathName'] = request.path_name
        if not DaraCore.is_null(request.search_params):
            body['searchParams'] = request.search_params
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.ak_proven):
            real_headers['AkProven'] = str(headers.ak_proven)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OperateOdpsCatalog',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/odpsCatalogs',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OperateOdpsCatalogResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def operate_odps_catalog(
        self,
        request: main_models.OperateOdpsCatalogRequest,
    ) -> main_models.OperateOdpsCatalogResponse:
        runtime = RuntimeOptions()
        headers = main_models.OperateOdpsCatalogHeaders()
        return self.operate_odps_catalog_with_options(request, headers, runtime)

    async def operate_odps_catalog_async(
        self,
        request: main_models.OperateOdpsCatalogRequest,
    ) -> main_models.OperateOdpsCatalogResponse:
        runtime = RuntimeOptions()
        headers = main_models.OperateOdpsCatalogHeaders()
        return await self.operate_odps_catalog_with_options_async(request, headers, runtime)

    def page_query_project_user_info_with_options(
        self,
        project_name: str,
        request: main_models.PageQueryProjectUserInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PageQueryProjectUserInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.user_id):
            query['userId'] = request.user_id
        if not DaraCore.is_null(request.user_name):
            query['userName'] = request.user_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PageQueryProjectUserInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/userInfo/pageQuery',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PageQueryProjectUserInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def page_query_project_user_info_with_options_async(
        self,
        project_name: str,
        request: main_models.PageQueryProjectUserInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PageQueryProjectUserInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.user_id):
            query['userId'] = request.user_id
        if not DaraCore.is_null(request.user_name):
            query['userName'] = request.user_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PageQueryProjectUserInfo',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/userInfo/pageQuery',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PageQueryProjectUserInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def page_query_project_user_info(
        self,
        project_name: str,
        request: main_models.PageQueryProjectUserInfoRequest,
    ) -> main_models.PageQueryProjectUserInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.page_query_project_user_info_with_options(project_name, request, headers, runtime)

    async def page_query_project_user_info_async(
        self,
        project_name: str,
        request: main_models.PageQueryProjectUserInfoRequest,
    ) -> main_models.PageQueryProjectUserInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.page_query_project_user_info_with_options_async(project_name, request, headers, runtime)

    def preview_table_with_options(
        self,
        project_name: str,
        table_name: str,
        request: main_models.PreviewTableRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewTableResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PreviewTable',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}/rows',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewTableResponse(),
            self.call_api(params, req, runtime)
        )

    async def preview_table_with_options_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.PreviewTableRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PreviewTableResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_item):
            query['maxItem'] = request.max_item
        if not DaraCore.is_null(request.schema_name):
            query['schemaName'] = request.schema_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PreviewTable',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/{DaraURL.percent_encode(table_name)}/rows',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PreviewTableResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def preview_table(
        self,
        project_name: str,
        table_name: str,
        request: main_models.PreviewTableRequest,
    ) -> main_models.PreviewTableResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.preview_table_with_options(project_name, table_name, request, headers, runtime)

    async def preview_table_async(
        self,
        project_name: str,
        table_name: str,
        request: main_models.PreviewTableRequest,
    ) -> main_models.PreviewTableResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.preview_table_with_options_async(project_name, table_name, request, headers, runtime)

    def query_data_analysis_graph_with_options(
        self,
        request: main_models.QueryDataAnalysisGraphRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryDataAnalysisGraphResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.datasource_id):
            body['datasourceId'] = request.datasource_id
        if not DaraCore.is_null(request.datasource_name):
            body['datasourceName'] = request.datasource_name
        if not DaraCore.is_null(request.datasource_type):
            body['datasourceType'] = request.datasource_type
        if not DaraCore.is_null(request.direction):
            body['direction'] = request.direction
        if not DaraCore.is_null(request.domain):
            body['domain'] = request.domain
        if not DaraCore.is_null(request.domain_roots_only):
            body['domainRootsOnly'] = request.domain_roots_only
        if not DaraCore.is_null(request.hops):
            body['hops'] = request.hops
        if not DaraCore.is_null(request.key):
            body['key'] = request.key
        if not DaraCore.is_null(request.label):
            body['label'] = request.label
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.match_mode):
            body['matchMode'] = request.match_mode
        if not DaraCore.is_null(request.max_edges):
            body['maxEdges'] = request.max_edges
        if not DaraCore.is_null(request.max_nodes):
            body['maxNodes'] = request.max_nodes
        if not DaraCore.is_null(request.max_task_roots):
            body['maxTaskRoots'] = request.max_task_roots
        if not DaraCore.is_null(request.operation):
            body['operation'] = request.operation
        if not DaraCore.is_null(request.page):
            body['page'] = request.page
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.relation_type):
            body['relationType'] = request.relation_type
        if not DaraCore.is_null(request.scope):
            body['scope'] = request.scope
        if not DaraCore.is_null(request.size):
            body['size'] = request.size
        if not DaraCore.is_null(request.skeleton):
            body['skeleton'] = request.skeleton
        if not DaraCore.is_null(request.source_key):
            body['sourceKey'] = request.source_key
        if not DaraCore.is_null(request.target_key):
            body['targetKey'] = request.target_key
        if not DaraCore.is_null(request.task_roots):
            body['taskRoots'] = request.task_roots
        if not DaraCore.is_null(request.usage_filter):
            body['usageFilter'] = request.usage_filter
        if not DaraCore.is_null(request.view):
            body['view'] = request.view
        if not DaraCore.is_null(request.zone):
            body['zone'] = request.zone
        if not DaraCore.is_null(request.zone_mode):
            body['zoneMode'] = request.zone_mode
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryDataAnalysisGraph',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/data-graphs/global-graph',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDataAnalysisGraphResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_data_analysis_graph_with_options_async(
        self,
        request: main_models.QueryDataAnalysisGraphRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryDataAnalysisGraphResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.datasource_id):
            body['datasourceId'] = request.datasource_id
        if not DaraCore.is_null(request.datasource_name):
            body['datasourceName'] = request.datasource_name
        if not DaraCore.is_null(request.datasource_type):
            body['datasourceType'] = request.datasource_type
        if not DaraCore.is_null(request.direction):
            body['direction'] = request.direction
        if not DaraCore.is_null(request.domain):
            body['domain'] = request.domain
        if not DaraCore.is_null(request.domain_roots_only):
            body['domainRootsOnly'] = request.domain_roots_only
        if not DaraCore.is_null(request.hops):
            body['hops'] = request.hops
        if not DaraCore.is_null(request.key):
            body['key'] = request.key
        if not DaraCore.is_null(request.label):
            body['label'] = request.label
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.match_mode):
            body['matchMode'] = request.match_mode
        if not DaraCore.is_null(request.max_edges):
            body['maxEdges'] = request.max_edges
        if not DaraCore.is_null(request.max_nodes):
            body['maxNodes'] = request.max_nodes
        if not DaraCore.is_null(request.max_task_roots):
            body['maxTaskRoots'] = request.max_task_roots
        if not DaraCore.is_null(request.operation):
            body['operation'] = request.operation
        if not DaraCore.is_null(request.page):
            body['page'] = request.page
        if not DaraCore.is_null(request.query):
            body['query'] = request.query
        if not DaraCore.is_null(request.relation_type):
            body['relationType'] = request.relation_type
        if not DaraCore.is_null(request.scope):
            body['scope'] = request.scope
        if not DaraCore.is_null(request.size):
            body['size'] = request.size
        if not DaraCore.is_null(request.skeleton):
            body['skeleton'] = request.skeleton
        if not DaraCore.is_null(request.source_key):
            body['sourceKey'] = request.source_key
        if not DaraCore.is_null(request.target_key):
            body['targetKey'] = request.target_key
        if not DaraCore.is_null(request.task_roots):
            body['taskRoots'] = request.task_roots
        if not DaraCore.is_null(request.usage_filter):
            body['usageFilter'] = request.usage_filter
        if not DaraCore.is_null(request.view):
            body['view'] = request.view
        if not DaraCore.is_null(request.zone):
            body['zone'] = request.zone
        if not DaraCore.is_null(request.zone_mode):
            body['zoneMode'] = request.zone_mode
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryDataAnalysisGraph',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/data-graphs/global-graph',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDataAnalysisGraphResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_data_analysis_graph(
        self,
        request: main_models.QueryDataAnalysisGraphRequest,
    ) -> main_models.QueryDataAnalysisGraphResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_data_analysis_graph_with_options(request, headers, runtime)

    async def query_data_analysis_graph_async(
        self,
        request: main_models.QueryDataAnalysisGraphRequest,
    ) -> main_models.QueryDataAnalysisGraphResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_data_analysis_graph_with_options_async(request, headers, runtime)

    def query_parent_tunnel_metric_with_options(
        self,
        metric: str,
        request: main_models.QueryParentTunnelMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryParentTunnelMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.strategy):
            query['strategy'] = request.strategy
        body = {}
        if not DaraCore.is_null(request.group_list):
            body['groupList'] = request.group_list
        if not DaraCore.is_null(request.interval):
            body['interval'] = request.interval
        if not DaraCore.is_null(request.parent_quota_nickname):
            body['parentQuotaNickname'] = request.parent_quota_nickname
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryParentTunnelMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/tunnel/{DaraURL.percent_encode(metric)}/forParent',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryParentTunnelMetricResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_parent_tunnel_metric_with_options_async(
        self,
        metric: str,
        request: main_models.QueryParentTunnelMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryParentTunnelMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.strategy):
            query['strategy'] = request.strategy
        body = {}
        if not DaraCore.is_null(request.group_list):
            body['groupList'] = request.group_list
        if not DaraCore.is_null(request.interval):
            body['interval'] = request.interval
        if not DaraCore.is_null(request.parent_quota_nickname):
            body['parentQuotaNickname'] = request.parent_quota_nickname
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryParentTunnelMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/tunnel/{DaraURL.percent_encode(metric)}/forParent',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryParentTunnelMetricResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_parent_tunnel_metric(
        self,
        metric: str,
        request: main_models.QueryParentTunnelMetricRequest,
    ) -> main_models.QueryParentTunnelMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_parent_tunnel_metric_with_options(metric, request, headers, runtime)

    async def query_parent_tunnel_metric_async(
        self,
        metric: str,
        request: main_models.QueryParentTunnelMetricRequest,
    ) -> main_models.QueryParentTunnelMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_parent_tunnel_metric_with_options_async(metric, request, headers, runtime)

    def query_quota_with_options(
        self,
        nickname: str,
        request: main_models.QueryQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ak_proven):
            query['AkProven'] = request.ak_proven
        if not DaraCore.is_null(request.mock):
            query['mock'] = request.mock
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/query',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_quota_with_options_async(
        self,
        nickname: str,
        request: main_models.QueryQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ak_proven):
            query['AkProven'] = request.ak_proven
        if not DaraCore.is_null(request.mock):
            query['mock'] = request.mock
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/query',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_quota(
        self,
        nickname: str,
        request: main_models.QueryQuotaRequest,
    ) -> main_models.QueryQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_quota_with_options(nickname, request, headers, runtime)

    async def query_quota_async(
        self,
        nickname: str,
        request: main_models.QueryQuotaRequest,
    ) -> main_models.QueryQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_quota_with_options_async(nickname, request, headers, runtime)

    def query_quota_metric_with_options(
        self,
        metric: str,
        request: main_models.QueryQuotaMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryQuotaMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.strategy):
            query['strategy'] = request.strategy
        body = {}
        if not DaraCore.is_null(request.interval):
            body['interval'] = request.interval
        if not DaraCore.is_null(request.nickname):
            body['nickname'] = request.nickname
        if not DaraCore.is_null(request.sub_metric):
            body['subMetric'] = request.sub_metric
        if not DaraCore.is_null(request.sub_quota_nickname):
            body['subQuotaNickname'] = request.sub_quota_nickname
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryQuotaMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/quota/{DaraURL.percent_encode(metric)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryQuotaMetricResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_quota_metric_with_options_async(
        self,
        metric: str,
        request: main_models.QueryQuotaMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryQuotaMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.strategy):
            query['strategy'] = request.strategy
        body = {}
        if not DaraCore.is_null(request.interval):
            body['interval'] = request.interval
        if not DaraCore.is_null(request.nickname):
            body['nickname'] = request.nickname
        if not DaraCore.is_null(request.sub_metric):
            body['subMetric'] = request.sub_metric
        if not DaraCore.is_null(request.sub_quota_nickname):
            body['subQuotaNickname'] = request.sub_quota_nickname
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryQuotaMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/quota/{DaraURL.percent_encode(metric)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryQuotaMetricResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_quota_metric(
        self,
        metric: str,
        request: main_models.QueryQuotaMetricRequest,
    ) -> main_models.QueryQuotaMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_quota_metric_with_options(metric, request, headers, runtime)

    async def query_quota_metric_async(
        self,
        metric: str,
        request: main_models.QueryQuotaMetricRequest,
    ) -> main_models.QueryQuotaMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_quota_metric_with_options_async(metric, request, headers, runtime)

    def query_storage_metric_with_options(
        self,
        metric: str,
        request: main_models.QueryStorageMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryStorageMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        body = {}
        if not DaraCore.is_null(request.project_list):
            body['projectList'] = request.project_list
        if not DaraCore.is_null(request.type_list):
            body['typeList'] = request.type_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryStorageMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/storage/{DaraURL.percent_encode(metric)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryStorageMetricResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_storage_metric_with_options_async(
        self,
        metric: str,
        request: main_models.QueryStorageMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryStorageMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        body = {}
        if not DaraCore.is_null(request.project_list):
            body['projectList'] = request.project_list
        if not DaraCore.is_null(request.type_list):
            body['typeList'] = request.type_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryStorageMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/storage/{DaraURL.percent_encode(metric)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryStorageMetricResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_storage_metric(
        self,
        metric: str,
        request: main_models.QueryStorageMetricRequest,
    ) -> main_models.QueryStorageMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_storage_metric_with_options(metric, request, headers, runtime)

    async def query_storage_metric_async(
        self,
        metric: str,
        request: main_models.QueryStorageMetricRequest,
    ) -> main_models.QueryStorageMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_storage_metric_with_options_async(metric, request, headers, runtime)

    def query_tunnel_metric_with_options(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryTunnelMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.strategy):
            query['strategy'] = request.strategy
        body = {}
        if not DaraCore.is_null(request.code_list):
            body['codeList'] = request.code_list
        if not DaraCore.is_null(request.group_list):
            body['groupList'] = request.group_list
        if not DaraCore.is_null(request.operation_list):
            body['operationList'] = request.operation_list
        if not DaraCore.is_null(request.project):
            body['project'] = request.project
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.table_list):
            body['tableList'] = request.table_list
        if not DaraCore.is_null(request.top_n):
            body['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryTunnelMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/tunnel/{DaraURL.percent_encode(metric)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryTunnelMetricResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_tunnel_metric_with_options_async(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryTunnelMetricResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.strategy):
            query['strategy'] = request.strategy
        body = {}
        if not DaraCore.is_null(request.code_list):
            body['codeList'] = request.code_list
        if not DaraCore.is_null(request.group_list):
            body['groupList'] = request.group_list
        if not DaraCore.is_null(request.operation_list):
            body['operationList'] = request.operation_list
        if not DaraCore.is_null(request.project):
            body['project'] = request.project
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.table_list):
            body['tableList'] = request.table_list
        if not DaraCore.is_null(request.top_n):
            body['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryTunnelMetric',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/tunnel/{DaraURL.percent_encode(metric)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryTunnelMetricResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_tunnel_metric(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricRequest,
    ) -> main_models.QueryTunnelMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_tunnel_metric_with_options(metric, request, headers, runtime)

    async def query_tunnel_metric_async(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricRequest,
    ) -> main_models.QueryTunnelMetricResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_tunnel_metric_with_options_async(metric, request, headers, runtime)

    def query_tunnel_metric_detail_with_options(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricDetailRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryTunnelMetricDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        body = {}
        if not DaraCore.is_null(request.asc_order):
            body['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.code_list):
            body['codeList'] = request.code_list
        if not DaraCore.is_null(request.group_list):
            body['groupList'] = request.group_list
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.operation_list):
            body['operationList'] = request.operation_list
        if not DaraCore.is_null(request.order_column):
            body['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.project):
            body['project'] = request.project
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.table_list):
            body['tableList'] = request.table_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryTunnelMetricDetail',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/tunnel/{DaraURL.percent_encode(metric)}/detail',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryTunnelMetricDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_tunnel_metric_detail_with_options_async(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricDetailRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryTunnelMetricDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        body = {}
        if not DaraCore.is_null(request.asc_order):
            body['ascOrder'] = request.asc_order
        if not DaraCore.is_null(request.code_list):
            body['codeList'] = request.code_list
        if not DaraCore.is_null(request.group_list):
            body['groupList'] = request.group_list
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.operation_list):
            body['operationList'] = request.operation_list
        if not DaraCore.is_null(request.order_column):
            body['orderColumn'] = request.order_column
        if not DaraCore.is_null(request.project):
            body['project'] = request.project
        if not DaraCore.is_null(request.quota_nickname):
            body['quotaNickname'] = request.quota_nickname
        if not DaraCore.is_null(request.table_list):
            body['tableList'] = request.table_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'QueryTunnelMetricDetail',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/observations/tunnel/{DaraURL.percent_encode(metric)}/detail',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryTunnelMetricDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_tunnel_metric_detail(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricDetailRequest,
    ) -> main_models.QueryTunnelMetricDetailResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_tunnel_metric_detail_with_options(metric, request, headers, runtime)

    async def query_tunnel_metric_detail_async(
        self,
        metric: str,
        request: main_models.QueryTunnelMetricDetailRequest,
    ) -> main_models.QueryTunnelMetricDetailResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_tunnel_metric_detail_with_options_async(metric, request, headers, runtime)

    def refresh_sub_users_with_options(
        self,
        request: main_models.RefreshSubUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RefreshSubUsersResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RefreshSubUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/user/refreshSubUsers',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RefreshSubUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def refresh_sub_users_with_options_async(
        self,
        request: main_models.RefreshSubUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RefreshSubUsersResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RefreshSubUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/user/refreshSubUsers',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RefreshSubUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def refresh_sub_users(
        self,
        request: main_models.RefreshSubUsersRequest,
    ) -> main_models.RefreshSubUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.refresh_sub_users_with_options(request, headers, runtime)

    async def refresh_sub_users_async(
        self,
        request: main_models.RefreshSubUsersRequest,
    ) -> main_models.RefreshSubUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.refresh_sub_users_with_options_async(request, headers, runtime)

    def remove_image_with_options(
        self,
        name: str,
        request: main_models.RemoveImageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveImageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RemoveImage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveImageResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_image_with_options_async(
        self,
        name: str,
        request: main_models.RemoveImageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveImageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RemoveImage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/images/{DaraURL.percent_encode(name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveImageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_image(
        self,
        name: str,
        request: main_models.RemoveImageRequest,
    ) -> main_models.RemoveImageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_image_with_options(name, request, headers, runtime)

    async def remove_image_async(
        self,
        name: str,
        request: main_models.RemoveImageRequest,
    ) -> main_models.RemoveImageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_image_with_options_async(name, request, headers, runtime)

    def remove_my_focus_resource_with_options(
        self,
        request: main_models.RemoveMyFocusResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveMyFocusResourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.res_name):
            query['resName'] = request.res_name
        if not DaraCore.is_null(request.res_type):
            query['resType'] = request.res_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveMyFocusResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/myFocusResource',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveMyFocusResourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_my_focus_resource_with_options_async(
        self,
        request: main_models.RemoveMyFocusResourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveMyFocusResourceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.res_name):
            query['resName'] = request.res_name
        if not DaraCore.is_null(request.res_type):
            query['resType'] = request.res_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveMyFocusResource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/myFocusResource',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveMyFocusResourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_my_focus_resource(
        self,
        request: main_models.RemoveMyFocusResourceRequest,
    ) -> main_models.RemoveMyFocusResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_my_focus_resource_with_options(request, headers, runtime)

    async def remove_my_focus_resource_async(
        self,
        request: main_models.RemoveMyFocusResourceRequest,
    ) -> main_models.RemoveMyFocusResourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_my_focus_resource_with_options_async(request, headers, runtime)

    def remove_network_link_with_options(
        self,
        network_link_name: str,
        request: main_models.RemoveNetworkLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveNetworkLinkResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RemoveNetworkLink',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks/{DaraURL.percent_encode(network_link_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveNetworkLinkResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_network_link_with_options_async(
        self,
        network_link_name: str,
        request: main_models.RemoveNetworkLinkRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveNetworkLinkResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RemoveNetworkLink',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/networklinks/{DaraURL.percent_encode(network_link_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveNetworkLinkResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_network_link(
        self,
        network_link_name: str,
        request: main_models.RemoveNetworkLinkRequest,
    ) -> main_models.RemoveNetworkLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_network_link_with_options(network_link_name, request, headers, runtime)

    async def remove_network_link_async(
        self,
        network_link_name: str,
        request: main_models.RemoveNetworkLinkRequest,
    ) -> main_models.RemoveNetworkLinkResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_network_link_with_options_async(network_link_name, request, headers, runtime)

    def remove_quota_routing_rule_with_options(
        self,
        rule_name: str,
        request: main_models.RemoveQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules/{DaraURL.percent_encode(rule_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveQuotaRoutingRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_quota_routing_rule_with_options_async(
        self,
        rule_name: str,
        request: main_models.RemoveQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules/{DaraURL.percent_encode(rule_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveQuotaRoutingRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_quota_routing_rule(
        self,
        rule_name: str,
        request: main_models.RemoveQuotaRoutingRuleRequest,
    ) -> main_models.RemoveQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_quota_routing_rule_with_options(rule_name, request, headers, runtime)

    async def remove_quota_routing_rule_async(
        self,
        rule_name: str,
        request: main_models.RemoveQuotaRoutingRuleRequest,
    ) -> main_models.RemoveQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_quota_routing_rule_with_options_async(rule_name, request, headers, runtime)

    def remove_tenant_role_with_options(
        self,
        role_name: str,
        request: main_models.RemoveTenantRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveTenantRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveTenantRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/{DaraURL.percent_encode(role_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveTenantRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_tenant_role_with_options_async(
        self,
        role_name: str,
        request: main_models.RemoveTenantRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveTenantRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveTenantRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/{DaraURL.percent_encode(role_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveTenantRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_tenant_role(
        self,
        role_name: str,
        request: main_models.RemoveTenantRoleRequest,
    ) -> main_models.RemoveTenantRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_tenant_role_with_options(role_name, request, headers, runtime)

    async def remove_tenant_role_async(
        self,
        role_name: str,
        request: main_models.RemoveTenantRoleRequest,
    ) -> main_models.RemoveTenantRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_tenant_role_with_options_async(role_name, request, headers, runtime)

    def remove_tenant_users_with_options(
        self,
        request: main_models.RemoveTenantUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveTenantUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'RemoveTenantUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/users',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveTenantUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_tenant_users_with_options_async(
        self,
        request: main_models.RemoveTenantUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveTenantUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'RemoveTenantUsers',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/users',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveTenantUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_tenant_users(
        self,
        request: main_models.RemoveTenantUsersRequest,
    ) -> main_models.RemoveTenantUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_tenant_users_with_options(request, headers, runtime)

    async def remove_tenant_users_async(
        self,
        request: main_models.RemoveTenantUsersRequest,
    ) -> main_models.RemoveTenantUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_tenant_users_with_options_async(request, headers, runtime)

    def respond_agent_action_with_options(
        self,
        request: main_models.RespondAgentActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RespondAgentActionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action_id):
            body['actionId'] = request.action_id
        if not DaraCore.is_null(request.action_kind):
            body['actionKind'] = request.action_kind
        if not DaraCore.is_null(request.agent_type):
            body['agentType'] = request.agent_type
        if not DaraCore.is_null(request.conversation_id):
            body['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.decision):
            body['decision'] = request.decision
        if not DaraCore.is_null(request.free_text):
            body['freeText'] = request.free_text
        if not DaraCore.is_null(request.option_ids):
            body['optionIds'] = request.option_ids
        if not DaraCore.is_null(request.response_text):
            body['responseText'] = request.response_text
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RespondAgentAction',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/respond',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RespondAgentActionResponse(),
            self.call_api(params, req, runtime)
        )

    async def respond_agent_action_with_options_async(
        self,
        request: main_models.RespondAgentActionRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RespondAgentActionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action_id):
            body['actionId'] = request.action_id
        if not DaraCore.is_null(request.action_kind):
            body['actionKind'] = request.action_kind
        if not DaraCore.is_null(request.agent_type):
            body['agentType'] = request.agent_type
        if not DaraCore.is_null(request.conversation_id):
            body['conversationId'] = request.conversation_id
        if not DaraCore.is_null(request.decision):
            body['decision'] = request.decision
        if not DaraCore.is_null(request.free_text):
            body['freeText'] = request.free_text
        if not DaraCore.is_null(request.option_ids):
            body['optionIds'] = request.option_ids
        if not DaraCore.is_null(request.response_text):
            body['responseText'] = request.response_text
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RespondAgentAction',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/ai/chat/respond',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RespondAgentActionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def respond_agent_action(
        self,
        request: main_models.RespondAgentActionRequest,
    ) -> main_models.RespondAgentActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.respond_agent_action_with_options(request, headers, runtime)

    async def respond_agent_action_async(
        self,
        request: main_models.RespondAgentActionRequest,
    ) -> main_models.RespondAgentActionResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.respond_agent_action_with_options_async(request, headers, runtime)

    def retry_mms_job_with_options(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RetryMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RetryMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}/retry',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryMmsJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def retry_mms_job_with_options_async(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RetryMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RetryMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}/retry',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryMmsJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def retry_mms_job(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.RetryMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.retry_mms_job_with_options(source_id, job_id, headers, runtime)

    async def retry_mms_job_async(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.RetryMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.retry_mms_job_with_options_async(source_id, job_id, headers, runtime)

    def retry_mms_task_with_options(
        self,
        source_id: str,
        task_id: str,
        request: main_models.RetryMmsTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RetryMmsTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RetryMmsTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks/{DaraURL.percent_encode(task_id)}/retry',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryMmsTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def retry_mms_task_with_options_async(
        self,
        source_id: str,
        task_id: str,
        request: main_models.RetryMmsTaskRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RetryMmsTaskResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'RetryMmsTask',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tasks/{DaraURL.percent_encode(task_id)}/retry',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RetryMmsTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def retry_mms_task(
        self,
        source_id: str,
        task_id: str,
        request: main_models.RetryMmsTaskRequest,
    ) -> main_models.RetryMmsTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.retry_mms_task_with_options(source_id, task_id, request, headers, runtime)

    async def retry_mms_task_async(
        self,
        source_id: str,
        task_id: str,
        request: main_models.RetryMmsTaskRequest,
    ) -> main_models.RetryMmsTaskResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.retry_mms_task_with_options_async(source_id, task_id, request, headers, runtime)

    def save_logview_with_options(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.SaveLogviewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SaveLogviewResponse:
        tmp_req.validate()
        request = main_models.SaveLogviewShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SaveLogview',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/save',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SaveLogviewResponse(),
            self.call_api(params, req, runtime)
        )

    async def save_logview_with_options_async(
        self,
        project: str,
        instance: str,
        tmp_req: main_models.SaveLogviewRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SaveLogviewResponse:
        tmp_req.validate()
        request = main_models.SaveLogviewShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.extend_params):
            request.extend_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.extend_params, 'extendParams', 'json')
        if not DaraCore.is_null(tmp_req.subkeys):
            request.subkeys_shrink = Utils.array_to_string_with_specified_style(tmp_req.subkeys, 'subkeys', 'json')
        query = {}
        if not DaraCore.is_null(request.access_id):
            query['accessId'] = request.access_id
        if not DaraCore.is_null(request.access_key):
            query['accessKey'] = request.access_key
        if not DaraCore.is_null(request.auth_type):
            query['authType'] = request.auth_type
        if not DaraCore.is_null(request.extend_params_shrink):
            query['extendParams'] = request.extend_params_shrink
        if not DaraCore.is_null(request.h):
            query['h'] = request.h
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.subkeys_shrink):
            query['subkeys'] = request.subkeys_shrink
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        if not DaraCore.is_null(request.yun_kp):
            query['yunKp'] = request.yun_kp
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SaveLogview',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/inner/logview/project/{DaraURL.percent_encode(project)}/instance/{DaraURL.percent_encode(instance)}/save',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SaveLogviewResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def save_logview(
        self,
        project: str,
        instance: str,
        request: main_models.SaveLogviewRequest,
    ) -> main_models.SaveLogviewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.save_logview_with_options(project, instance, request, headers, runtime)

    async def save_logview_async(
        self,
        project: str,
        instance: str,
        request: main_models.SaveLogviewRequest,
    ) -> main_models.SaveLogviewResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.save_logview_with_options_async(project, instance, request, headers, runtime)

    def set_table_storage_tier_with_options(
        self,
        project_name: str,
        request: main_models.SetTableStorageTierRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SetTableStorageTierResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.to_array(request.body)
        )
        params = open_api_util_models.Params(
            action = 'SetTableStorageTier',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/storageTier',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetTableStorageTierResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_table_storage_tier_with_options_async(
        self,
        project_name: str,
        request: main_models.SetTableStorageTierRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SetTableStorageTierResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.to_array(request.body)
        )
        params = open_api_util_models.Params(
            action = 'SetTableStorageTier',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/tables/storageTier',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetTableStorageTierResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_table_storage_tier(
        self,
        project_name: str,
        request: main_models.SetTableStorageTierRequest,
    ) -> main_models.SetTableStorageTierResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.set_table_storage_tier_with_options(project_name, request, headers, runtime)

    async def set_table_storage_tier_async(
        self,
        project_name: str,
        request: main_models.SetTableStorageTierRequest,
    ) -> main_models.SetTableStorageTierResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.set_table_storage_tier_with_options_async(project_name, request, headers, runtime)

    def start_mms_job_with_options(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StartMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartMmsJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_mms_job_with_options_async(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StartMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartMmsJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_mms_job(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.StartMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_mms_job_with_options(source_id, job_id, headers, runtime)

    async def start_mms_job_async(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.StartMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_mms_job_with_options_async(source_id, job_id, headers, runtime)

    def stop_mms_job_with_options(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StopMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopMmsJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_mms_job_with_options_async(
        self,
        source_id: str,
        job_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopMmsJobResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StopMmsJob',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/jobs/{DaraURL.percent_encode(job_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopMmsJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_mms_job(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.StopMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.stop_mms_job_with_options(source_id, job_id, headers, runtime)

    async def stop_mms_job_async(
        self,
        source_id: str,
        job_id: str,
    ) -> main_models.StopMmsJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.stop_mms_job_with_options_async(source_id, job_id, headers, runtime)

    def sum_bills_with_options(
        self,
        request: main_models.SumBillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumBillsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        if not DaraCore.is_null(request.top_n):
            body['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumBills',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/bills/sum',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumBillsResponse(),
            self.call_api(params, req, runtime)
        )

    async def sum_bills_with_options_async(
        self,
        request: main_models.SumBillsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumBillsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        if not DaraCore.is_null(request.top_n):
            body['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumBills',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/bills/sum',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumBillsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sum_bills(
        self,
        request: main_models.SumBillsRequest,
    ) -> main_models.SumBillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.sum_bills_with_options(request, headers, runtime)

    async def sum_bills_async(
        self,
        request: main_models.SumBillsRequest,
    ) -> main_models.SumBillsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.sum_bills_with_options_async(request, headers, runtime)

    def sum_bills_by_date_with_options(
        self,
        request: main_models.SumBillsByDateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumBillsByDateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        if not DaraCore.is_null(request.top_n):
            body['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumBillsByDate',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/bills/sumByDate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumBillsByDateResponse(),
            self.call_api(params, req, runtime)
        )

    async def sum_bills_by_date_with_options_async(
        self,
        request: main_models.SumBillsByDateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumBillsByDateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        if not DaraCore.is_null(request.top_n):
            body['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumBillsByDate',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/bills/sumByDate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumBillsByDateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sum_bills_by_date(
        self,
        request: main_models.SumBillsByDateRequest,
    ) -> main_models.SumBillsByDateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.sum_bills_by_date_with_options(request, headers, runtime)

    async def sum_bills_by_date_async(
        self,
        request: main_models.SumBillsByDateRequest,
    ) -> main_models.SumBillsByDateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.sum_bills_by_date_with_options_async(request, headers, runtime)

    def sum_compute_metrics_by_record_with_options(
        self,
        request: main_models.SumComputeMetricsByRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumComputeMetricsByRecordResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumComputeMetricsByRecord',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/sumByRecord',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumComputeMetricsByRecordResponse(),
            self.call_api(params, req, runtime)
        )

    async def sum_compute_metrics_by_record_with_options_async(
        self,
        request: main_models.SumComputeMetricsByRecordRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumComputeMetricsByRecordResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumComputeMetricsByRecord',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/sumByRecord',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumComputeMetricsByRecordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sum_compute_metrics_by_record(
        self,
        request: main_models.SumComputeMetricsByRecordRequest,
    ) -> main_models.SumComputeMetricsByRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.sum_compute_metrics_by_record_with_options(request, headers, runtime)

    async def sum_compute_metrics_by_record_async(
        self,
        request: main_models.SumComputeMetricsByRecordRequest,
    ) -> main_models.SumComputeMetricsByRecordResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.sum_compute_metrics_by_record_with_options_async(request, headers, runtime)

    def sum_compute_metrics_by_usage_with_options(
        self,
        request: main_models.SumComputeMetricsByUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumComputeMetricsByUsageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.usage_type):
            body['usageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumComputeMetricsByUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/sumByUsage',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumComputeMetricsByUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def sum_compute_metrics_by_usage_with_options_async(
        self,
        request: main_models.SumComputeMetricsByUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumComputeMetricsByUsageResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.usage_type):
            body['usageType'] = request.usage_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumComputeMetricsByUsage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/computeMetrics/sumByUsage',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumComputeMetricsByUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sum_compute_metrics_by_usage(
        self,
        request: main_models.SumComputeMetricsByUsageRequest,
    ) -> main_models.SumComputeMetricsByUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.sum_compute_metrics_by_usage_with_options(request, headers, runtime)

    async def sum_compute_metrics_by_usage_async(
        self,
        request: main_models.SumComputeMetricsByUsageRequest,
    ) -> main_models.SumComputeMetricsByUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.sum_compute_metrics_by_usage_with_options_async(request, headers, runtime)

    def sum_daily_bills_by_item_with_options(
        self,
        request: main_models.SumDailyBillsByItemRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumDailyBillsByItemResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        if not DaraCore.is_null(request.types):
            body['types'] = request.types
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumDailyBillsByItem',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/dailyBills/sumByItem',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumDailyBillsByItemResponse(),
            self.call_api(params, req, runtime)
        )

    async def sum_daily_bills_by_item_with_options_async(
        self,
        request: main_models.SumDailyBillsByItemRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumDailyBillsByItemResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.page_number):
            body['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['pageSize'] = request.page_size
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        if not DaraCore.is_null(request.types):
            body['types'] = request.types
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumDailyBillsByItem',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/dailyBills/sumByItem',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumDailyBillsByItemResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sum_daily_bills_by_item(
        self,
        request: main_models.SumDailyBillsByItemRequest,
    ) -> main_models.SumDailyBillsByItemResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.sum_daily_bills_by_item_with_options(request, headers, runtime)

    async def sum_daily_bills_by_item_async(
        self,
        request: main_models.SumDailyBillsByItemRequest,
    ) -> main_models.SumDailyBillsByItemResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.sum_daily_bills_by_item_with_options_async(request, headers, runtime)

    def sum_storage_metrics_by_date_with_options(
        self,
        request: main_models.SumStorageMetricsByDateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumStorageMetricsByDateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumStorageMetricsByDate',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/storageMetrics/sumByDate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumStorageMetricsByDateResponse(),
            self.call_api(params, req, runtime)
        )

    async def sum_storage_metrics_by_date_with_options_async(
        self,
        request: main_models.SumStorageMetricsByDateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumStorageMetricsByDateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumStorageMetricsByDate',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/storageMetrics/sumByDate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumStorageMetricsByDateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sum_storage_metrics_by_date(
        self,
        request: main_models.SumStorageMetricsByDateRequest,
    ) -> main_models.SumStorageMetricsByDateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.sum_storage_metrics_by_date_with_options(request, headers, runtime)

    async def sum_storage_metrics_by_date_async(
        self,
        request: main_models.SumStorageMetricsByDateRequest,
    ) -> main_models.SumStorageMetricsByDateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.sum_storage_metrics_by_date_with_options_async(request, headers, runtime)

    def sum_storage_metrics_by_type_with_options(
        self,
        request: main_models.SumStorageMetricsByTypeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumStorageMetricsByTypeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumStorageMetricsByType',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/storageMetrics/sumByType',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumStorageMetricsByTypeResponse(),
            self.call_api(params, req, runtime)
        )

    async def sum_storage_metrics_by_type_with_options_async(
        self,
        request: main_models.SumStorageMetricsByTypeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SumStorageMetricsByTypeResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.end_date):
            body['endDate'] = request.end_date
        if not DaraCore.is_null(request.project_names):
            body['projectNames'] = request.project_names
        if not DaraCore.is_null(request.start_date):
            body['startDate'] = request.start_date
        if not DaraCore.is_null(request.stats_type):
            body['statsType'] = request.stats_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SumStorageMetricsByType',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/storageMetrics/sumByType',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SumStorageMetricsByTypeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sum_storage_metrics_by_type(
        self,
        request: main_models.SumStorageMetricsByTypeRequest,
    ) -> main_models.SumStorageMetricsByTypeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.sum_storage_metrics_by_type_with_options(request, headers, runtime)

    async def sum_storage_metrics_by_type_async(
        self,
        request: main_models.SumStorageMetricsByTypeRequest,
    ) -> main_models.SumStorageMetricsByTypeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.sum_storage_metrics_by_type_with_options_async(request, headers, runtime)

    def switch_cross_region_replication_with_options(
        self,
        project_name: str,
        request: main_models.SwitchCrossRegionReplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SwitchCrossRegionReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SwitchCrossRegionReplication',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/switch',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SwitchCrossRegionReplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def switch_cross_region_replication_with_options_async(
        self,
        project_name: str,
        request: main_models.SwitchCrossRegionReplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SwitchCrossRegionReplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SwitchCrossRegionReplication',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/crossRegionReplications/{DaraURL.percent_encode(project_name)}/switch',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SwitchCrossRegionReplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def switch_cross_region_replication(
        self,
        project_name: str,
        request: main_models.SwitchCrossRegionReplicationRequest,
    ) -> main_models.SwitchCrossRegionReplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.switch_cross_region_replication_with_options(project_name, request, headers, runtime)

    async def switch_cross_region_replication_async(
        self,
        project_name: str,
        request: main_models.SwitchCrossRegionReplicationRequest,
    ) -> main_models.SwitchCrossRegionReplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.switch_cross_region_replication_with_options_async(project_name, request, headers, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def tag_resources_with_options_async(
        self,
        request: main_models.TagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region_id):
            body['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def tag_resources(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.tag_resources_with_options(request, headers, runtime)

    async def tag_resources_async(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.tag_resources_with_options_async(request, headers, runtime)

    def trigger_mms_timer_with_options(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.TriggerMmsTimerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TriggerMmsTimerResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'TriggerMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}/trigger',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerMmsTimerResponse(),
            self.call_api(params, req, runtime)
        )

    async def trigger_mms_timer_with_options_async(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.TriggerMmsTimerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TriggerMmsTimerResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'TriggerMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}/trigger',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerMmsTimerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def trigger_mms_timer(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.TriggerMmsTimerRequest,
    ) -> main_models.TriggerMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.trigger_mms_timer_with_options(source_id, timer_id, request, headers, runtime)

    async def trigger_mms_timer_async(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.TriggerMmsTimerRequest,
    ) -> main_models.TriggerMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.trigger_mms_timer_with_options_async(source_id, timer_id, request, headers, runtime)

    def trigger_sqljob_diagnosis_with_options(
        self,
        request: main_models.TriggerSQLJobDiagnosisRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TriggerSQLJobDiagnosisResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TriggerSQLJobDiagnosis',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobinsight/sql',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerSQLJobDiagnosisResponse(),
            self.call_api(params, req, runtime)
        )

    async def trigger_sqljob_diagnosis_with_options_async(
        self,
        request: main_models.TriggerSQLJobDiagnosisRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TriggerSQLJobDiagnosisResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.project_name):
            query['projectName'] = request.project_name
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TriggerSQLJobDiagnosis',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/jobinsight/sql',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerSQLJobDiagnosisResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def trigger_sqljob_diagnosis(
        self,
        request: main_models.TriggerSQLJobDiagnosisRequest,
    ) -> main_models.TriggerSQLJobDiagnosisResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.trigger_sqljob_diagnosis_with_options(request, headers, runtime)

    async def trigger_sqljob_diagnosis_async(
        self,
        request: main_models.TriggerSQLJobDiagnosisRequest,
    ) -> main_models.TriggerSQLJobDiagnosisResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.trigger_sqljob_diagnosis_with_options_async(request, headers, runtime)

    def untag_resources_with_options(
        self,
        tmp_req: main_models.UntagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        tmp_req.validate()
        request = main_models.UntagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'ResourceId', 'simple')
        if not DaraCore.is_null(tmp_req.tag_key):
            request.tag_key_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_key, 'TagKey', 'simple')
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['ResourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key_shrink):
            query['TagKey'] = request.tag_key_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def untag_resources_with_options_async(
        self,
        tmp_req: main_models.UntagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        tmp_req.validate()
        request = main_models.UntagResourcesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_id):
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'ResourceId', 'simple')
        if not DaraCore.is_null(tmp_req.tag_key):
            request.tag_key_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_key, 'TagKey', 'simple')
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['ResourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key_shrink):
            query['TagKey'] = request.tag_key_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/tags',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def untag_resources(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.untag_resources_with_options(request, headers, runtime)

    async def untag_resources_async(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.untag_resources_with_options_async(request, headers, runtime)

    def update_auto_mv_project_with_options(
        self,
        project: str,
        request: main_models.UpdateAutoMvProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAutoMvProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.storage_size):
            query['storageSize'] = request.storage_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAutoMvProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/properties',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAutoMvProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_auto_mv_project_with_options_async(
        self,
        project: str,
        request: main_models.UpdateAutoMvProjectRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAutoMvProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.enable):
            query['enable'] = request.enable
        if not DaraCore.is_null(request.storage_size):
            query['storageSize'] = request.storage_size
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAutoMvProject',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v2/projects/{DaraURL.percent_encode(project)}/autoMv/properties',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAutoMvProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_auto_mv_project(
        self,
        project: str,
        request: main_models.UpdateAutoMvProjectRequest,
    ) -> main_models.UpdateAutoMvProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_auto_mv_project_with_options(project, request, headers, runtime)

    async def update_auto_mv_project_async(
        self,
        project: str,
        request: main_models.UpdateAutoMvProjectRequest,
    ) -> main_models.UpdateAutoMvProjectResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_auto_mv_project_with_options_async(project, request, headers, runtime)

    def update_compute_pay_as_you_go_quota_with_options(
        self,
        nickname: str,
        request: main_models.UpdateComputePayAsYouGoQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputePayAsYouGoQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.enable_priority):
            body['enablePriority'] = request.enable_priority
        if not DaraCore.is_null(request.force_reserved_min):
            body['forceReservedMin'] = request.force_reserved_min
        if not DaraCore.is_null(request.nickname):
            body['nickname'] = request.nickname
        if not DaraCore.is_null(request.scheduler_type):
            body['schedulerType'] = request.scheduler_type
        if not DaraCore.is_null(request.single_job_culimit):
            body['singleJobCULimit'] = request.single_job_culimit
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputePayAsYouGoQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/PayAsYouGo/{DaraURL.percent_encode(nickname)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputePayAsYouGoQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_compute_pay_as_you_go_quota_with_options_async(
        self,
        nickname: str,
        request: main_models.UpdateComputePayAsYouGoQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputePayAsYouGoQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.enable_priority):
            body['enablePriority'] = request.enable_priority
        if not DaraCore.is_null(request.force_reserved_min):
            body['forceReservedMin'] = request.force_reserved_min
        if not DaraCore.is_null(request.nickname):
            body['nickname'] = request.nickname
        if not DaraCore.is_null(request.scheduler_type):
            body['schedulerType'] = request.scheduler_type
        if not DaraCore.is_null(request.single_job_culimit):
            body['singleJobCULimit'] = request.single_job_culimit
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputePayAsYouGoQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/PayAsYouGo/{DaraURL.percent_encode(nickname)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputePayAsYouGoQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_compute_pay_as_you_go_quota(
        self,
        nickname: str,
        request: main_models.UpdateComputePayAsYouGoQuotaRequest,
    ) -> main_models.UpdateComputePayAsYouGoQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_compute_pay_as_you_go_quota_with_options(nickname, request, headers, runtime)

    async def update_compute_pay_as_you_go_quota_async(
        self,
        nickname: str,
        request: main_models.UpdateComputePayAsYouGoQuotaRequest,
    ) -> main_models.UpdateComputePayAsYouGoQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_compute_pay_as_you_go_quota_with_options_async(nickname, request, headers, runtime)

    def update_compute_quota_plan_with_options(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputeQuotaPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputeQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_compute_quota_plan_with_options_async(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputeQuotaPlanResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputeQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaPlan',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputeQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_compute_quota_plan(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaPlanRequest,
    ) -> main_models.UpdateComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_compute_quota_plan_with_options(nickname, request, headers, runtime)

    async def update_compute_quota_plan_async(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaPlanRequest,
    ) -> main_models.UpdateComputeQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_compute_quota_plan_with_options_async(nickname, request, headers, runtime)

    def update_compute_quota_schedule_with_options(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputeQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schedule_timezone):
            query['scheduleTimezone'] = request.schedule_timezone
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.to_array(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputeQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaSchedule',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputeQuotaScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_compute_quota_schedule_with_options_async(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputeQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.schedule_timezone):
            query['scheduleTimezone'] = request.schedule_timezone
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.to_array(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputeQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeQuotaSchedule',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputeQuotaScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_compute_quota_schedule(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaScheduleRequest,
    ) -> main_models.UpdateComputeQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_compute_quota_schedule_with_options(nickname, request, headers, runtime)

    async def update_compute_quota_schedule_async(
        self,
        nickname: str,
        request: main_models.UpdateComputeQuotaScheduleRequest,
    ) -> main_models.UpdateComputeQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_compute_quota_schedule_with_options_async(nickname, request, headers, runtime)

    def update_compute_sub_quota_with_options(
        self,
        nickname: str,
        request: main_models.UpdateComputeSubQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputeSubQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.sub_quota_info_list):
            body['subQuotaInfoList'] = request.sub_quota_info_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputeSubQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeSubQuota',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputeSubQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_compute_sub_quota_with_options_async(
        self,
        nickname: str,
        request: main_models.UpdateComputeSubQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateComputeSubQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.sub_quota_info_list):
            body['subQuotaInfoList'] = request.sub_quota_info_list
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateComputeSubQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/computeSubQuota',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateComputeSubQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_compute_sub_quota(
        self,
        nickname: str,
        request: main_models.UpdateComputeSubQuotaRequest,
    ) -> main_models.UpdateComputeSubQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_compute_sub_quota_with_options(nickname, request, headers, runtime)

    async def update_compute_sub_quota_async(
        self,
        nickname: str,
        request: main_models.UpdateComputeSubQuotaRequest,
    ) -> main_models.UpdateComputeSubQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_compute_sub_quota_with_options_async(nickname, request, headers, runtime)

    def update_livy_server_with_options(
        self,
        livy_server_name: str,
        request: main_models.UpdateLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateLivyServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.err_msg):
            body['errMsg'] = request.err_msg
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateLivyServerResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_livy_server_with_options_async(
        self,
        livy_server_name: str,
        request: main_models.UpdateLivyServerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateLivyServerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.err_msg):
            body['errMsg'] = request.err_msg
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateLivyServer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/livyserver/{DaraURL.percent_encode(livy_server_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateLivyServerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_livy_server(
        self,
        livy_server_name: str,
        request: main_models.UpdateLivyServerRequest,
    ) -> main_models.UpdateLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_livy_server_with_options(livy_server_name, request, headers, runtime)

    async def update_livy_server_async(
        self,
        livy_server_name: str,
        request: main_models.UpdateLivyServerRequest,
    ) -> main_models.UpdateLivyServerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_livy_server_with_options_async(livy_server_name, request, headers, runtime)

    def update_mms_data_source_with_options(
        self,
        source_id: str,
        request: main_models.UpdateMmsDataSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsDataSourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.test):
            body['test'] = request.test
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsDataSourceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_mms_data_source_with_options_async(
        self,
        source_id: str,
        request: main_models.UpdateMmsDataSourceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsDataSourceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.action):
            body['action'] = request.action
        if not DaraCore.is_null(request.config):
            body['config'] = request.config
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.test):
            body['test'] = request.test
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsDataSource',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsDataSourceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_mms_data_source(
        self,
        source_id: str,
        request: main_models.UpdateMmsDataSourceRequest,
    ) -> main_models.UpdateMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_mms_data_source_with_options(source_id, request, headers, runtime)

    async def update_mms_data_source_async(
        self,
        source_id: str,
        request: main_models.UpdateMmsDataSourceRequest,
    ) -> main_models.UpdateMmsDataSourceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_mms_data_source_with_options_async(source_id, request, headers, runtime)

    def update_mms_db_with_options(
        self,
        source_id: str,
        db_id: str,
        request: main_models.UpdateMmsDbRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsDbResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dst_name):
            body['dstName'] = request.dst_name
        if not DaraCore.is_null(request.dst_project_name):
            body['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsDb',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/dbs/{DaraURL.percent_encode(db_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsDbResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_mms_db_with_options_async(
        self,
        source_id: str,
        db_id: str,
        request: main_models.UpdateMmsDbRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsDbResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dst_name):
            body['dstName'] = request.dst_name
        if not DaraCore.is_null(request.dst_project_name):
            body['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsDb',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/dbs/{DaraURL.percent_encode(db_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsDbResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_mms_db(
        self,
        source_id: str,
        db_id: str,
        request: main_models.UpdateMmsDbRequest,
    ) -> main_models.UpdateMmsDbResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_mms_db_with_options(source_id, db_id, request, headers, runtime)

    async def update_mms_db_async(
        self,
        source_id: str,
        db_id: str,
        request: main_models.UpdateMmsDbRequest,
    ) -> main_models.UpdateMmsDbResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_mms_db_with_options_async(source_id, db_id, request, headers, runtime)

    def update_mms_table_with_options(
        self,
        source_id: str,
        table_id: str,
        request: main_models.UpdateMmsTableRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsTableResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dst_name):
            body['dstName'] = request.dst_name
        if not DaraCore.is_null(request.dst_project_name):
            body['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.dst_schema_name):
            body['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsTable',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables/{DaraURL.percent_encode(table_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsTableResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_mms_table_with_options_async(
        self,
        source_id: str,
        table_id: str,
        request: main_models.UpdateMmsTableRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsTableResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dst_name):
            body['dstName'] = request.dst_name
        if not DaraCore.is_null(request.dst_project_name):
            body['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.dst_schema_name):
            body['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsTable',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables/{DaraURL.percent_encode(table_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsTableResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_mms_table(
        self,
        source_id: str,
        table_id: str,
        request: main_models.UpdateMmsTableRequest,
    ) -> main_models.UpdateMmsTableResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_mms_table_with_options(source_id, table_id, request, headers, runtime)

    async def update_mms_table_async(
        self,
        source_id: str,
        table_id: str,
        request: main_models.UpdateMmsTableRequest,
    ) -> main_models.UpdateMmsTableResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_mms_table_with_options_async(source_id, table_id, request, headers, runtime)

    def update_mms_tables_with_options(
        self,
        source_id: str,
        request: main_models.UpdateMmsTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsTablesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_name):
            body['dbName'] = request.db_name
        if not DaraCore.is_null(request.dst_project_name):
            body['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.dst_schema_name):
            body['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.table_names):
            body['tableNames'] = request.table_names
        if not DaraCore.is_null(request.tables):
            body['tables'] = request.tables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsTablesResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_mms_tables_with_options_async(
        self,
        source_id: str,
        request: main_models.UpdateMmsTablesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsTablesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.db_name):
            body['dbName'] = request.db_name
        if not DaraCore.is_null(request.dst_project_name):
            body['dstProjectName'] = request.dst_project_name
        if not DaraCore.is_null(request.dst_schema_name):
            body['dstSchemaName'] = request.dst_schema_name
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        if not DaraCore.is_null(request.table_names):
            body['tableNames'] = request.table_names
        if not DaraCore.is_null(request.tables):
            body['tables'] = request.tables
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsTables',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/tables',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsTablesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_mms_tables(
        self,
        source_id: str,
        request: main_models.UpdateMmsTablesRequest,
    ) -> main_models.UpdateMmsTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_mms_tables_with_options(source_id, request, headers, runtime)

    async def update_mms_tables_async(
        self,
        source_id: str,
        request: main_models.UpdateMmsTablesRequest,
    ) -> main_models.UpdateMmsTablesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_mms_tables_with_options_async(source_id, request, headers, runtime)

    def update_mms_timer_with_options(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.UpdateMmsTimerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsTimerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.schedule_type):
            body['scheduleType'] = request.schedule_type
        if not DaraCore.is_null(request.stopped):
            body['stopped'] = request.stopped
        if not DaraCore.is_null(request.table_black_list):
            body['tableBlackList'] = request.table_black_list
        if not DaraCore.is_null(request.table_white_list):
            body['tableWhiteList'] = request.table_white_list
        if not DaraCore.is_null(request.value):
            body['value'] = request.value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsTimerResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_mms_timer_with_options_async(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.UpdateMmsTimerRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMmsTimerResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.schedule_type):
            body['scheduleType'] = request.schedule_type
        if not DaraCore.is_null(request.stopped):
            body['stopped'] = request.stopped
        if not DaraCore.is_null(request.table_black_list):
            body['tableBlackList'] = request.table_black_list
        if not DaraCore.is_null(request.table_white_list):
            body['tableWhiteList'] = request.table_white_list
        if not DaraCore.is_null(request.value):
            body['value'] = request.value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMmsTimer',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/mms/datasources/{DaraURL.percent_encode(source_id)}/timers/{DaraURL.percent_encode(timer_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMmsTimerResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_mms_timer(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.UpdateMmsTimerRequest,
    ) -> main_models.UpdateMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_mms_timer_with_options(source_id, timer_id, request, headers, runtime)

    async def update_mms_timer_async(
        self,
        source_id: str,
        timer_id: str,
        request: main_models.UpdateMmsTimerRequest,
    ) -> main_models.UpdateMmsTimerResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_mms_timer_with_options_async(source_id, timer_id, request, headers, runtime)

    def update_outbound_internet_address_with_options(
        self,
        project_name: str,
        request: main_models.UpdateOutboundInternetAddressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOutboundInternetAddressResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateOutboundInternetAddress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/outboundInternetAddress',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOutboundInternetAddressResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_outbound_internet_address_with_options_async(
        self,
        project_name: str,
        request: main_models.UpdateOutboundInternetAddressRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateOutboundInternetAddressResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateOutboundInternetAddress',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/outboundInternetAddress',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateOutboundInternetAddressResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_outbound_internet_address(
        self,
        project_name: str,
        request: main_models.UpdateOutboundInternetAddressRequest,
    ) -> main_models.UpdateOutboundInternetAddressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_outbound_internet_address_with_options(project_name, request, headers, runtime)

    async def update_outbound_internet_address_async(
        self,
        project_name: str,
        request: main_models.UpdateOutboundInternetAddressRequest,
    ) -> main_models.UpdateOutboundInternetAddressResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_outbound_internet_address_with_options_async(project_name, request, headers, runtime)

    def update_package_with_options(
        self,
        project_name: str,
        package_name: str,
        request: main_models.UpdatePackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePackageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdatePackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages/{DaraURL.percent_encode(package_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePackageResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_package_with_options_async(
        self,
        project_name: str,
        package_name: str,
        request: main_models.UpdatePackageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdatePackageResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdatePackage',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/packages/{DaraURL.percent_encode(package_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdatePackageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_package(
        self,
        project_name: str,
        package_name: str,
        request: main_models.UpdatePackageRequest,
    ) -> main_models.UpdatePackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_package_with_options(project_name, package_name, request, headers, runtime)

    async def update_package_async(
        self,
        project_name: str,
        package_name: str,
        request: main_models.UpdatePackageRequest,
    ) -> main_models.UpdatePackageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_package_with_options_async(project_name, package_name, request, headers, runtime)

    def update_project_basic_meta_with_options(
        self,
        project_name: str,
        request: main_models.UpdateProjectBasicMetaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectBasicMetaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.comment):
            body['comment'] = request.comment
        if not DaraCore.is_null(request.properties):
            body['properties'] = request.properties
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectBasicMeta',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/meta',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectBasicMetaResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_basic_meta_with_options_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectBasicMetaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectBasicMetaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.comment):
            body['comment'] = request.comment
        if not DaraCore.is_null(request.properties):
            body['properties'] = request.properties
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectBasicMeta',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/meta',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectBasicMetaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project_basic_meta(
        self,
        project_name: str,
        request: main_models.UpdateProjectBasicMetaRequest,
    ) -> main_models.UpdateProjectBasicMetaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_project_basic_meta_with_options(project_name, request, headers, runtime)

    async def update_project_basic_meta_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectBasicMetaRequest,
    ) -> main_models.UpdateProjectBasicMetaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_project_basic_meta_with_options_async(project_name, request, headers, runtime)

    def update_project_default_quota_with_options(
        self,
        project_name: str,
        request: main_models.UpdateProjectDefaultQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectDefaultQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectDefaultQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/quota',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectDefaultQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_default_quota_with_options_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectDefaultQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectDefaultQuotaResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.quota):
            body['quota'] = request.quota
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectDefaultQuota',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/quota',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectDefaultQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project_default_quota(
        self,
        project_name: str,
        request: main_models.UpdateProjectDefaultQuotaRequest,
    ) -> main_models.UpdateProjectDefaultQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_project_default_quota_with_options(project_name, request, headers, runtime)

    async def update_project_default_quota_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectDefaultQuotaRequest,
    ) -> main_models.UpdateProjectDefaultQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_project_default_quota_with_options_async(project_name, request, headers, runtime)

    def update_project_ip_white_list_with_options(
        self,
        project_name: str,
        request: main_models.UpdateProjectIpWhiteListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectIpWhiteListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectIpWhiteList',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/ipWhiteList',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectIpWhiteListResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_ip_white_list_with_options_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectIpWhiteListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectIpWhiteListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectIpWhiteList',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/ipWhiteList',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectIpWhiteListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project_ip_white_list(
        self,
        project_name: str,
        request: main_models.UpdateProjectIpWhiteListRequest,
    ) -> main_models.UpdateProjectIpWhiteListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_project_ip_white_list_with_options(project_name, request, headers, runtime)

    async def update_project_ip_white_list_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectIpWhiteListRequest,
    ) -> main_models.UpdateProjectIpWhiteListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_project_ip_white_list_with_options_async(project_name, request, headers, runtime)

    def update_project_model_tier_with_options(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectModelTierResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectModelTier',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/modelTier',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectModelTierResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_model_tier_with_options_async(
        self,
        project_name: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectModelTierResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectModelTier',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/modelTier',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectModelTierResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project_model_tier(
        self,
        project_name: str,
    ) -> main_models.UpdateProjectModelTierResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_project_model_tier_with_options(project_name, headers, runtime)

    async def update_project_model_tier_async(
        self,
        project_name: str,
    ) -> main_models.UpdateProjectModelTierResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_project_model_tier_with_options_async(project_name, headers, runtime)

    def update_project_security_with_options(
        self,
        project_name: str,
        request: main_models.UpdateProjectSecurityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectSecurityResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectSecurity',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/security',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectSecurityResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_security_with_options_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectSecurityRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectSecurityResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectSecurity',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/security',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectSecurityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project_security(
        self,
        project_name: str,
        request: main_models.UpdateProjectSecurityRequest,
    ) -> main_models.UpdateProjectSecurityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_project_security_with_options(project_name, request, headers, runtime)

    async def update_project_security_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectSecurityRequest,
    ) -> main_models.UpdateProjectSecurityResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_project_security_with_options_async(project_name, request, headers, runtime)

    def update_project_status_with_options(
        self,
        project_name: str,
        request: main_models.UpdateProjectStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectStatusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectStatus',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/status',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_status_with_options_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectStatusRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectStatusResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.status):
            body['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectStatus',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/status',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project_status(
        self,
        project_name: str,
        request: main_models.UpdateProjectStatusRequest,
    ) -> main_models.UpdateProjectStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_project_status_with_options(project_name, request, headers, runtime)

    async def update_project_status_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectStatusRequest,
    ) -> main_models.UpdateProjectStatusResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_project_status_with_options_async(project_name, request, headers, runtime)

    def update_project_trusted_projects_with_options(
        self,
        project_name: str,
        request: main_models.UpdateProjectTrustedProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectTrustedProjectsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectTrustedProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/trustedProjects',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectTrustedProjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_trusted_projects_with_options_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectTrustedProjectsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectTrustedProjectsResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateProjectTrustedProjects',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/trustedProjects',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectTrustedProjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project_trusted_projects(
        self,
        project_name: str,
        request: main_models.UpdateProjectTrustedProjectsRequest,
    ) -> main_models.UpdateProjectTrustedProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_project_trusted_projects_with_options(project_name, request, headers, runtime)

    async def update_project_trusted_projects_async(
        self,
        project_name: str,
        request: main_models.UpdateProjectTrustedProjectsRequest,
    ) -> main_models.UpdateProjectTrustedProjectsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_project_trusted_projects_with_options_async(project_name, request, headers, runtime)

    def update_quota_plan_with_options(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.UpdateQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans/{DaraURL.percent_encode(plan_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaPlanResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_quota_plan_with_options_async(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.UpdateQuotaPlanRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaPlanResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuotaPlan',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/plans/{DaraURL.percent_encode(plan_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaPlanResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_quota_plan(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.UpdateQuotaPlanRequest,
    ) -> main_models.UpdateQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_quota_plan_with_options(nickname, plan_name, request, headers, runtime)

    async def update_quota_plan_async(
        self,
        nickname: str,
        plan_name: str,
        request: main_models.UpdateQuotaPlanRequest,
    ) -> main_models.UpdateQuotaPlanResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_quota_plan_with_options_async(nickname, plan_name, request, headers, runtime)

    def update_quota_routing_rule_with_options(
        self,
        rule_name: str,
        request: main_models.UpdateQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules/{DaraURL.percent_encode(rule_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaRoutingRuleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_quota_routing_rule_with_options_async(
        self,
        rule_name: str,
        request: main_models.UpdateQuotaRoutingRuleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaRoutingRuleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.path_type):
            query['pathType'] = request.path_type
        if not DaraCore.is_null(request.quota_path):
            query['quotaPath'] = request.quota_path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuotaRoutingRule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotaRoutingRules/{DaraURL.percent_encode(rule_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaRoutingRuleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_quota_routing_rule(
        self,
        rule_name: str,
        request: main_models.UpdateQuotaRoutingRuleRequest,
    ) -> main_models.UpdateQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_quota_routing_rule_with_options(rule_name, request, headers, runtime)

    async def update_quota_routing_rule_async(
        self,
        rule_name: str,
        request: main_models.UpdateQuotaRoutingRuleRequest,
    ) -> main_models.UpdateQuotaRoutingRuleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_quota_routing_rule_with_options_async(rule_name, request, headers, runtime)

    def update_quota_schedule_with_options(
        self,
        nickname: str,
        request: main_models.UpdateQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/schedule',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_quota_schedule_with_options_async(
        self,
        nickname: str,
        request: main_models.UpdateQuotaScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaScheduleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuotaSchedule',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/quotas/{DaraURL.percent_encode(nickname)}/schedule',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_quota_schedule(
        self,
        nickname: str,
        request: main_models.UpdateQuotaScheduleRequest,
    ) -> main_models.UpdateQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_quota_schedule_with_options(nickname, request, headers, runtime)

    async def update_quota_schedule_async(
        self,
        nickname: str,
        request: main_models.UpdateQuotaScheduleRequest,
    ) -> main_models.UpdateQuotaScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_quota_schedule_with_options_async(nickname, request, headers, runtime)

    def update_tenant_role_policy_with_options(
        self,
        role_name: str,
        request: main_models.UpdateTenantRolePolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantRolePolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantRolePolicy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/{DaraURL.percent_encode(role_name)}/policy',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantRolePolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_tenant_role_policy_with_options_async(
        self,
        role_name: str,
        request: main_models.UpdateTenantRolePolicyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantRolePolicyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantRolePolicy',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/roles/{DaraURL.percent_encode(role_name)}/policy',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantRolePolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_tenant_role_policy(
        self,
        role_name: str,
        request: main_models.UpdateTenantRolePolicyRequest,
    ) -> main_models.UpdateTenantRolePolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_tenant_role_policy_with_options(role_name, request, headers, runtime)

    async def update_tenant_role_policy_async(
        self,
        role_name: str,
        request: main_models.UpdateTenantRolePolicyRequest,
    ) -> main_models.UpdateTenantRolePolicyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_tenant_role_policy_with_options_async(role_name, request, headers, runtime)

    def update_tenant_roles_to_user_with_options(
        self,
        request: main_models.UpdateTenantRolesToUserRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantRolesToUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantRolesToUser',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/user/roles',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantRolesToUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_tenant_roles_to_user_with_options_async(
        self,
        request: main_models.UpdateTenantRolesToUserRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantRolesToUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = request.body
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantRolesToUser',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/user/roles',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantRolesToUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_tenant_roles_to_user(
        self,
        request: main_models.UpdateTenantRolesToUserRequest,
    ) -> main_models.UpdateTenantRolesToUserResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_tenant_roles_to_user_with_options(request, headers, runtime)

    async def update_tenant_roles_to_user_async(
        self,
        request: main_models.UpdateTenantRolesToUserRequest,
    ) -> main_models.UpdateTenantRolesToUserResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_tenant_roles_to_user_with_options_async(request, headers, runtime)

    def update_tenant_setting_with_options(
        self,
        key: str,
        request: main_models.UpdateTenantSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.is_open):
            query['isOpen'] = request.is_open
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantSetting',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/settings/{DaraURL.percent_encode(key)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantSettingResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_tenant_setting_with_options_async(
        self,
        key: str,
        request: main_models.UpdateTenantSettingRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantSettingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.is_open):
            query['isOpen'] = request.is_open
        if not DaraCore.is_null(request.region):
            query['region'] = request.region
        if not DaraCore.is_null(request.tenant_id):
            query['tenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantSetting',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/settings/{DaraURL.percent_encode(key)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantSettingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_tenant_setting(
        self,
        key: str,
        request: main_models.UpdateTenantSettingRequest,
    ) -> main_models.UpdateTenantSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_tenant_setting_with_options(key, request, headers, runtime)

    async def update_tenant_setting_async(
        self,
        key: str,
        request: main_models.UpdateTenantSettingRequest,
    ) -> main_models.UpdateTenantSettingResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_tenant_setting_with_options_async(key, request, headers, runtime)

    def update_tenant_user_roles_with_options(
        self,
        request: main_models.UpdateTenantUserRolesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantUserRolesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.account_id):
            body['accountId'] = request.account_id
        if not DaraCore.is_null(request.grant):
            body['grant'] = request.grant
        if not DaraCore.is_null(request.revoke):
            body['revoke'] = request.revoke
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantUserRoles',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/user/roles/new',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantUserRolesResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_tenant_user_roles_with_options_async(
        self,
        request: main_models.UpdateTenantUserRolesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTenantUserRolesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.account_id):
            body['accountId'] = request.account_id
        if not DaraCore.is_null(request.grant):
            body['grant'] = request.grant
        if not DaraCore.is_null(request.revoke):
            body['revoke'] = request.revoke
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTenantUserRoles',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tenants/user/roles/new',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTenantUserRolesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_tenant_user_roles(
        self,
        request: main_models.UpdateTenantUserRolesRequest,
    ) -> main_models.UpdateTenantUserRolesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_tenant_user_roles_with_options(request, headers, runtime)

    async def update_tenant_user_roles_async(
        self,
        request: main_models.UpdateTenantUserRolesRequest,
    ) -> main_models.UpdateTenantUserRolesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_tenant_user_roles_with_options_async(request, headers, runtime)

    def update_users_to_role_with_options(
        self,
        project_name: str,
        role_name: str,
        request: main_models.UpdateUsersToRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateUsersToRoleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.add):
            body['add'] = request.add
        if not DaraCore.is_null(request.remove):
            body['remove'] = request.remove
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateUsersToRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/users',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateUsersToRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_users_to_role_with_options_async(
        self,
        project_name: str,
        role_name: str,
        request: main_models.UpdateUsersToRoleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateUsersToRoleResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.add):
            body['add'] = request.add
        if not DaraCore.is_null(request.remove):
            body['remove'] = request.remove
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateUsersToRole',
            version = '2022-01-04',
            protocol = 'HTTPS',
            pathname = f'/api/v1/projects/{DaraURL.percent_encode(project_name)}/roles/{DaraURL.percent_encode(role_name)}/users',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateUsersToRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_users_to_role(
        self,
        project_name: str,
        role_name: str,
        request: main_models.UpdateUsersToRoleRequest,
    ) -> main_models.UpdateUsersToRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_users_to_role_with_options(project_name, role_name, request, headers, runtime)

    async def update_users_to_role_async(
        self,
        project_name: str,
        role_name: str,
        request: main_models.UpdateUsersToRoleRequest,
    ) -> main_models.UpdateUsersToRoleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_users_to_role_with_options_async(project_name, role_name, request, headers, runtime)
