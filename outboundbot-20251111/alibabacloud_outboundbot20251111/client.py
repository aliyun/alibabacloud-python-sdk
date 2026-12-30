# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import builtins as _builtins
import importlib as _importlib
import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_outboundbot20251111 import models as main_models
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.runtime import RuntimeOptions

def _get_product_version(package_name):
  try:
    return _importlib.import_module('importlib.metadata').version(package_name) or 'u'
  except ImportError:
    try:
      return _importlib.import_module('pkg_resources').get_distribution(package_name).version or 'u'
    except Exception:
      pass
  except Exception:
    pass
  try:
    return _importlib.import_module(__package__).__version__ or 'u'
  except Exception:
    return 'u'

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        _endpoint_source = _builtins.getattr(self, '_endpoint', None)
        self._product_id = 'OutboundBot'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('outboundbot', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)
        if _builtins.getattr(self, '_attribute_map', None) is not None:
            if self._attribute_map.key is None:
                self._attribute_map.key = {}
            self._attribute_map.key['productVersion'] = _get_product_version("alibabacloud_outboundbot20251111")
            if not _builtins.getattr(self, '_endpoint', None):
                self._attribute_map.key['endpointSource'] = 'u'
            elif _builtins.getattr(self, '_endpoint', None) != _endpoint_source:
                self._attribute_map.key['endpointSource'] = 'l'
            else:
                self._attribute_map.key['endpointSource'] = 'p'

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

    def abort_campaign_with_options(
        self,
        request: main_models.AbortCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AbortCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AbortCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AbortCampaignResponse(),
            self.call_api(params, req, runtime)
        )

    async def abort_campaign_with_options_async(
        self,
        request: main_models.AbortCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AbortCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AbortCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AbortCampaignResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def abort_campaign(
        self,
        request: main_models.AbortCampaignRequest,
    ) -> main_models.AbortCampaignResponse:
        runtime = RuntimeOptions()
        return self.abort_campaign_with_options(request, runtime)

    async def abort_campaign_async(
        self,
        request: main_models.AbortCampaignRequest,
    ) -> main_models.AbortCampaignResponse:
        runtime = RuntimeOptions()
        return await self.abort_campaign_with_options_async(request, runtime)

    def abort_cases_with_options(
        self,
        tmp_req: main_models.AbortCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AbortCasesResponse:
        tmp_req.validate()
        request = main_models.AbortCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.phone_numbers):
            request.phone_numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.phone_numbers, 'PhoneNumbers', 'json')
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.phone_numbers_shrink):
            query['PhoneNumbers'] = request.phone_numbers_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AbortCases',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AbortCasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def abort_cases_with_options_async(
        self,
        tmp_req: main_models.AbortCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AbortCasesResponse:
        tmp_req.validate()
        request = main_models.AbortCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.phone_numbers):
            request.phone_numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.phone_numbers, 'PhoneNumbers', 'json')
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.phone_numbers_shrink):
            query['PhoneNumbers'] = request.phone_numbers_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AbortCases',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AbortCasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def abort_cases(
        self,
        request: main_models.AbortCasesRequest,
    ) -> main_models.AbortCasesResponse:
        runtime = RuntimeOptions()
        return self.abort_cases_with_options(request, runtime)

    async def abort_cases_async(
        self,
        request: main_models.AbortCasesRequest,
    ) -> main_models.AbortCasesResponse:
        runtime = RuntimeOptions()
        return await self.abort_cases_with_options_async(request, runtime)

    def append_cases_with_options(
        self,
        tmp_req: main_models.AppendCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AppendCasesResponse:
        tmp_req.validate()
        request = main_models.AppendCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.cases):
            request.cases_shrink = Utils.array_to_string_with_specified_style(tmp_req.cases, 'Cases', 'json')
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        body = {}
        if not DaraCore.is_null(request.cases_shrink):
            body['Cases'] = request.cases_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AppendCases',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AppendCasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def append_cases_with_options_async(
        self,
        tmp_req: main_models.AppendCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AppendCasesResponse:
        tmp_req.validate()
        request = main_models.AppendCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.cases):
            request.cases_shrink = Utils.array_to_string_with_specified_style(tmp_req.cases, 'Cases', 'json')
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        body = {}
        if not DaraCore.is_null(request.cases_shrink):
            body['Cases'] = request.cases_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AppendCases',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AppendCasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def append_cases(
        self,
        request: main_models.AppendCasesRequest,
    ) -> main_models.AppendCasesResponse:
        runtime = RuntimeOptions()
        return self.append_cases_with_options(request, runtime)

    async def append_cases_async(
        self,
        request: main_models.AppendCasesRequest,
    ) -> main_models.AppendCasesResponse:
        runtime = RuntimeOptions()
        return await self.append_cases_with_options_async(request, runtime)

    def begin_session_with_sse(
        self,
        request: main_models.BeginSessionRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.BeginSessionResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginSession',
            version = '2025-11-11',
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
                    main_models.BeginSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def begin_session_with_sse_async(
        self,
        request: main_models.BeginSessionRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.BeginSessionResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginSession',
            version = '2025-11-11',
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
                    main_models.BeginSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def begin_session_with_options(
        self,
        request: main_models.BeginSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BeginSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BeginSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def begin_session_with_options_async(
        self,
        request: main_models.BeginSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BeginSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BeginSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def begin_session(
        self,
        request: main_models.BeginSessionRequest,
    ) -> main_models.BeginSessionResponse:
        runtime = RuntimeOptions()
        return self.begin_session_with_options(request, runtime)

    async def begin_session_async(
        self,
        request: main_models.BeginSessionRequest,
    ) -> main_models.BeginSessionResponse:
        runtime = RuntimeOptions()
        return await self.begin_session_with_options_async(request, runtime)

    def begin_trial_session_with_sse(
        self,
        request: main_models.BeginTrialSessionRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.BeginTrialSessionResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginTrialSession',
            version = '2025-11-11',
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
                    main_models.BeginTrialSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def begin_trial_session_with_sse_async(
        self,
        request: main_models.BeginTrialSessionRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.BeginTrialSessionResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginTrialSession',
            version = '2025-11-11',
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
                    main_models.BeginTrialSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def begin_trial_session_with_options(
        self,
        request: main_models.BeginTrialSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BeginTrialSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginTrialSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BeginTrialSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def begin_trial_session_with_options_async(
        self,
        request: main_models.BeginTrialSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BeginTrialSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.vendor_params):
            query['VendorParams'] = request.vendor_params
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BeginTrialSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BeginTrialSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def begin_trial_session(
        self,
        request: main_models.BeginTrialSessionRequest,
    ) -> main_models.BeginTrialSessionResponse:
        runtime = RuntimeOptions()
        return self.begin_trial_session_with_options(request, runtime)

    async def begin_trial_session_async(
        self,
        request: main_models.BeginTrialSessionRequest,
    ) -> main_models.BeginTrialSessionResponse:
        runtime = RuntimeOptions()
        return await self.begin_trial_session_with_options_async(request, runtime)

    def bridge_trial_web_call_with_options(
        self,
        request: main_models.BridgeTrialWebCallRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BridgeTrialWebCallResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.callee):
            query['Callee'] = request.callee
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.sample_rate):
            query['SampleRate'] = request.sample_rate
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.timeout_seconds):
            query['TimeoutSeconds'] = request.timeout_seconds
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BridgeTrialWebCall',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BridgeTrialWebCallResponse(),
            self.call_api(params, req, runtime)
        )

    async def bridge_trial_web_call_with_options_async(
        self,
        request: main_models.BridgeTrialWebCallRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BridgeTrialWebCallResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.callee):
            query['Callee'] = request.callee
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.sample_rate):
            query['SampleRate'] = request.sample_rate
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.timeout_seconds):
            query['TimeoutSeconds'] = request.timeout_seconds
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BridgeTrialWebCall',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BridgeTrialWebCallResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def bridge_trial_web_call(
        self,
        request: main_models.BridgeTrialWebCallRequest,
    ) -> main_models.BridgeTrialWebCallResponse:
        runtime = RuntimeOptions()
        return self.bridge_trial_web_call_with_options(request, runtime)

    async def bridge_trial_web_call_async(
        self,
        request: main_models.BridgeTrialWebCallRequest,
    ) -> main_models.BridgeTrialWebCallResponse:
        runtime = RuntimeOptions()
        return await self.bridge_trial_web_call_with_options_async(request, runtime)

    def bridge_web_call_with_options(
        self,
        request: main_models.BridgeWebCallRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BridgeWebCallResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.sample_rate):
            query['SampleRate'] = request.sample_rate
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.timeout_seconds):
            query['TimeoutSeconds'] = request.timeout_seconds
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BridgeWebCall',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BridgeWebCallResponse(),
            self.call_api(params, req, runtime)
        )

    async def bridge_web_call_with_options_async(
        self,
        request: main_models.BridgeWebCallRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BridgeWebCallResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.sample_rate):
            query['SampleRate'] = request.sample_rate
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.timeout_seconds):
            query['TimeoutSeconds'] = request.timeout_seconds
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BridgeWebCall',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BridgeWebCallResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def bridge_web_call(
        self,
        request: main_models.BridgeWebCallRequest,
    ) -> main_models.BridgeWebCallResponse:
        runtime = RuntimeOptions()
        return self.bridge_web_call_with_options(request, runtime)

    async def bridge_web_call_async(
        self,
        request: main_models.BridgeWebCallRequest,
    ) -> main_models.BridgeWebCallResponse:
        runtime = RuntimeOptions()
        return await self.bridge_web_call_with_options_async(request, runtime)

    def create_campaign_with_options(
        self,
        tmp_req: main_models.CreateCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCampaignResponse:
        tmp_req.validate()
        request = main_models.CreateCampaignShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.cases):
            request.cases_shrink = Utils.array_to_string_with_specified_style(tmp_req.cases, 'Cases', 'json')
        if not DaraCore.is_null(tmp_req.numbers):
            request.numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.numbers, 'Numbers', 'json')
        query = {}
        if not DaraCore.is_null(request.attempt_order):
            query['AttemptOrder'] = request.attempt_order
        if not DaraCore.is_null(request.callable_time):
            query['CallableTime'] = request.callable_time
        if not DaraCore.is_null(request.case_file_key):
            query['CaseFileKey'] = request.case_file_key
        if not DaraCore.is_null(request.dialing_timeout_seconds):
            query['DialingTimeoutSeconds'] = request.dialing_timeout_seconds
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.fixed_quota):
            query['FixedQuota'] = request.fixed_quota
        if not DaraCore.is_null(request.flash_sms_parameters):
            query['FlashSmsParameters'] = request.flash_sms_parameters
        if not DaraCore.is_null(request.holiday_restricted):
            query['HolidayRestricted'] = request.holiday_restricted
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.max_attempt_count):
            query['MaxAttemptCount'] = request.max_attempt_count
        if not DaraCore.is_null(request.min_attempt_interval):
            query['MinAttemptInterval'] = request.min_attempt_interval
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.numbers_shrink):
            query['Numbers'] = request.numbers_shrink
        if not DaraCore.is_null(request.redial_restrictions):
            query['RedialRestrictions'] = request.redial_restrictions
        if not DaraCore.is_null(request.run_until_end_time):
            query['RunUntilEndTime'] = request.run_until_end_time
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.weight):
            query['Weight'] = request.weight
        body = {}
        if not DaraCore.is_null(request.cases_shrink):
            body['Cases'] = request.cases_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCampaignResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_campaign_with_options_async(
        self,
        tmp_req: main_models.CreateCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCampaignResponse:
        tmp_req.validate()
        request = main_models.CreateCampaignShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.cases):
            request.cases_shrink = Utils.array_to_string_with_specified_style(tmp_req.cases, 'Cases', 'json')
        if not DaraCore.is_null(tmp_req.numbers):
            request.numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.numbers, 'Numbers', 'json')
        query = {}
        if not DaraCore.is_null(request.attempt_order):
            query['AttemptOrder'] = request.attempt_order
        if not DaraCore.is_null(request.callable_time):
            query['CallableTime'] = request.callable_time
        if not DaraCore.is_null(request.case_file_key):
            query['CaseFileKey'] = request.case_file_key
        if not DaraCore.is_null(request.dialing_timeout_seconds):
            query['DialingTimeoutSeconds'] = request.dialing_timeout_seconds
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.fixed_quota):
            query['FixedQuota'] = request.fixed_quota
        if not DaraCore.is_null(request.flash_sms_parameters):
            query['FlashSmsParameters'] = request.flash_sms_parameters
        if not DaraCore.is_null(request.holiday_restricted):
            query['HolidayRestricted'] = request.holiday_restricted
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.max_attempt_count):
            query['MaxAttemptCount'] = request.max_attempt_count
        if not DaraCore.is_null(request.min_attempt_interval):
            query['MinAttemptInterval'] = request.min_attempt_interval
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.numbers_shrink):
            query['Numbers'] = request.numbers_shrink
        if not DaraCore.is_null(request.redial_restrictions):
            query['RedialRestrictions'] = request.redial_restrictions
        if not DaraCore.is_null(request.run_until_end_time):
            query['RunUntilEndTime'] = request.run_until_end_time
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.weight):
            query['Weight'] = request.weight
        body = {}
        if not DaraCore.is_null(request.cases_shrink):
            body['Cases'] = request.cases_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCampaignResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_campaign(
        self,
        request: main_models.CreateCampaignRequest,
    ) -> main_models.CreateCampaignResponse:
        runtime = RuntimeOptions()
        return self.create_campaign_with_options(request, runtime)

    async def create_campaign_async(
        self,
        request: main_models.CreateCampaignRequest,
    ) -> main_models.CreateCampaignResponse:
        runtime = RuntimeOptions()
        return await self.create_campaign_with_options_async(request, runtime)

    def create_clone_voice_with_options(
        self,
        request: main_models.CreateCloneVoiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCloneVoiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.file_key):
            body['FileKey'] = request.file_key
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            body['Model'] = request.model
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCloneVoice',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCloneVoiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_clone_voice_with_options_async(
        self,
        request: main_models.CreateCloneVoiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateCloneVoiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.file_key):
            body['FileKey'] = request.file_key
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.model):
            body['Model'] = request.model
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCloneVoice',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCloneVoiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_clone_voice(
        self,
        request: main_models.CreateCloneVoiceRequest,
    ) -> main_models.CreateCloneVoiceResponse:
        runtime = RuntimeOptions()
        return self.create_clone_voice_with_options(request, runtime)

    async def create_clone_voice_async(
        self,
        request: main_models.CreateCloneVoiceRequest,
    ) -> main_models.CreateCloneVoiceResponse:
        runtime = RuntimeOptions()
        return await self.create_clone_voice_with_options_async(request, runtime)

    def create_flash_sms_access_profile_with_options(
        self,
        tmp_req: main_models.CreateFlashSmsAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateFlashSmsAccessProfileResponse:
        tmp_req.validate()
        request = main_models.CreateFlashSmsAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.access_profile):
            request.access_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.access_profile, 'AccessProfile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_shrink):
            body['AccessProfile'] = request.access_profile_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.provider_id):
            body['ProviderId'] = request.provider_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateFlashSmsAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateFlashSmsAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_flash_sms_access_profile_with_options_async(
        self,
        tmp_req: main_models.CreateFlashSmsAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateFlashSmsAccessProfileResponse:
        tmp_req.validate()
        request = main_models.CreateFlashSmsAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.access_profile):
            request.access_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.access_profile, 'AccessProfile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_shrink):
            body['AccessProfile'] = request.access_profile_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.provider_id):
            body['ProviderId'] = request.provider_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateFlashSmsAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateFlashSmsAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_flash_sms_access_profile(
        self,
        request: main_models.CreateFlashSmsAccessProfileRequest,
    ) -> main_models.CreateFlashSmsAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.create_flash_sms_access_profile_with_options(request, runtime)

    async def create_flash_sms_access_profile_async(
        self,
        request: main_models.CreateFlashSmsAccessProfileRequest,
    ) -> main_models.CreateFlashSmsAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.create_flash_sms_access_profile_with_options_async(request, runtime)

    def create_instance_with_options(
        self,
        request: main_models.CreateInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.concurrency):
            body['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.service_mode):
            body['ServiceMode'] = request.service_mode
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_instance_with_options_async(
        self,
        request: main_models.CreateInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.concurrency):
            body['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.service_mode):
            body['ServiceMode'] = request.service_mode
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_instance(
        self,
        request: main_models.CreateInstanceRequest,
    ) -> main_models.CreateInstanceResponse:
        runtime = RuntimeOptions()
        return self.create_instance_with_options(request, runtime)

    async def create_instance_async(
        self,
        request: main_models.CreateInstanceRequest,
    ) -> main_models.CreateInstanceResponse:
        runtime = RuntimeOptions()
        return await self.create_instance_with_options_async(request, runtime)

    def create_llm_access_profile_with_options(
        self,
        tmp_req: main_models.CreateLlmAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLlmAccessProfileResponse:
        tmp_req.validate()
        request = main_models.CreateLlmAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLlmAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLlmAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_llm_access_profile_with_options_async(
        self,
        tmp_req: main_models.CreateLlmAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateLlmAccessProfileResponse:
        tmp_req.validate()
        request = main_models.CreateLlmAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLlmAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLlmAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_llm_access_profile(
        self,
        request: main_models.CreateLlmAccessProfileRequest,
    ) -> main_models.CreateLlmAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.create_llm_access_profile_with_options(request, runtime)

    async def create_llm_access_profile_async(
        self,
        request: main_models.CreateLlmAccessProfileRequest,
    ) -> main_models.CreateLlmAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.create_llm_access_profile_with_options_async(request, runtime)

    def create_outbound_call_restriction_with_options(
        self,
        tmp_req: main_models.CreateOutboundCallRestrictionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateOutboundCallRestrictionResponse:
        tmp_req.validate()
        request = main_models.CreateOutboundCallRestrictionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.outbound_call_restriction):
            request.outbound_call_restriction_shrink = Utils.array_to_string_with_specified_style(tmp_req.outbound_call_restriction, 'OutboundCallRestriction', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.outbound_call_restriction_shrink):
            body['OutboundCallRestriction'] = request.outbound_call_restriction_shrink
        if not DaraCore.is_null(request.policy):
            body['Policy'] = request.policy
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOutboundCallRestriction',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOutboundCallRestrictionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_outbound_call_restriction_with_options_async(
        self,
        tmp_req: main_models.CreateOutboundCallRestrictionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateOutboundCallRestrictionResponse:
        tmp_req.validate()
        request = main_models.CreateOutboundCallRestrictionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.outbound_call_restriction):
            request.outbound_call_restriction_shrink = Utils.array_to_string_with_specified_style(tmp_req.outbound_call_restriction, 'OutboundCallRestriction', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.outbound_call_restriction_shrink):
            body['OutboundCallRestriction'] = request.outbound_call_restriction_shrink
        if not DaraCore.is_null(request.policy):
            body['Policy'] = request.policy
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateOutboundCallRestriction',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOutboundCallRestrictionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_outbound_call_restriction(
        self,
        request: main_models.CreateOutboundCallRestrictionRequest,
    ) -> main_models.CreateOutboundCallRestrictionResponse:
        runtime = RuntimeOptions()
        return self.create_outbound_call_restriction_with_options(request, runtime)

    async def create_outbound_call_restriction_async(
        self,
        request: main_models.CreateOutboundCallRestrictionRequest,
    ) -> main_models.CreateOutboundCallRestrictionResponse:
        runtime = RuntimeOptions()
        return await self.create_outbound_call_restriction_with_options_async(request, runtime)

    def create_script_with_options(
        self,
        request: main_models.CreateScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.nlu_engine):
            body['NluEngine'] = request.nlu_engine
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateScriptResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_script_with_options_async(
        self,
        request: main_models.CreateScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.nlu_engine):
            body['NluEngine'] = request.nlu_engine
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateScriptResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_script(
        self,
        request: main_models.CreateScriptRequest,
    ) -> main_models.CreateScriptResponse:
        runtime = RuntimeOptions()
        return self.create_script_with_options(request, runtime)

    async def create_script_async(
        self,
        request: main_models.CreateScriptRequest,
    ) -> main_models.CreateScriptResponse:
        runtime = RuntimeOptions()
        return await self.create_script_with_options_async(request, runtime)

    def create_script_version_with_options(
        self,
        tmp_req: main_models.CreateScriptVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateScriptVersionResponse:
        tmp_req.validate()
        request = main_models.CreateScriptVersionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.interaction_config):
            request.interaction_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.interaction_config, 'InteractionConfig', 'json')
        if not DaraCore.is_null(tmp_req.label_configs):
            request.label_configs_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_configs, 'LabelConfigs', 'json')
        if not DaraCore.is_null(tmp_req.script_profile):
            request.script_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.script_profile, 'ScriptProfile', 'json')
        if not DaraCore.is_null(tmp_req.synthesizer_config):
            request.synthesizer_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.synthesizer_config, 'SynthesizerConfig', 'json')
        if not DaraCore.is_null(tmp_req.transcriber_config):
            request.transcriber_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.transcriber_config, 'TranscriberConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.interaction_config_shrink):
            body['InteractionConfig'] = request.interaction_config_shrink
        if not DaraCore.is_null(request.label_configs_shrink):
            body['LabelConfigs'] = request.label_configs_shrink
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.script_profile_shrink):
            body['ScriptProfile'] = request.script_profile_shrink
        if not DaraCore.is_null(request.source_version_id):
            body['SourceVersionId'] = request.source_version_id
        if not DaraCore.is_null(request.synthesizer_config_shrink):
            body['SynthesizerConfig'] = request.synthesizer_config_shrink
        if not DaraCore.is_null(request.transcriber_config_shrink):
            body['TranscriberConfig'] = request.transcriber_config_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateScriptVersion',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateScriptVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_script_version_with_options_async(
        self,
        tmp_req: main_models.CreateScriptVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateScriptVersionResponse:
        tmp_req.validate()
        request = main_models.CreateScriptVersionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.interaction_config):
            request.interaction_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.interaction_config, 'InteractionConfig', 'json')
        if not DaraCore.is_null(tmp_req.label_configs):
            request.label_configs_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_configs, 'LabelConfigs', 'json')
        if not DaraCore.is_null(tmp_req.script_profile):
            request.script_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.script_profile, 'ScriptProfile', 'json')
        if not DaraCore.is_null(tmp_req.synthesizer_config):
            request.synthesizer_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.synthesizer_config, 'SynthesizerConfig', 'json')
        if not DaraCore.is_null(tmp_req.transcriber_config):
            request.transcriber_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.transcriber_config, 'TranscriberConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.interaction_config_shrink):
            body['InteractionConfig'] = request.interaction_config_shrink
        if not DaraCore.is_null(request.label_configs_shrink):
            body['LabelConfigs'] = request.label_configs_shrink
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.script_profile_shrink):
            body['ScriptProfile'] = request.script_profile_shrink
        if not DaraCore.is_null(request.source_version_id):
            body['SourceVersionId'] = request.source_version_id
        if not DaraCore.is_null(request.synthesizer_config_shrink):
            body['SynthesizerConfig'] = request.synthesizer_config_shrink
        if not DaraCore.is_null(request.transcriber_config_shrink):
            body['TranscriberConfig'] = request.transcriber_config_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateScriptVersion',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateScriptVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_script_version(
        self,
        request: main_models.CreateScriptVersionRequest,
    ) -> main_models.CreateScriptVersionResponse:
        runtime = RuntimeOptions()
        return self.create_script_version_with_options(request, runtime)

    async def create_script_version_async(
        self,
        request: main_models.CreateScriptVersionRequest,
    ) -> main_models.CreateScriptVersionResponse:
        runtime = RuntimeOptions()
        return await self.create_script_version_with_options_async(request, runtime)

    def create_voice_access_profile_with_options(
        self,
        tmp_req: main_models.CreateVoiceAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateVoiceAccessProfileResponse:
        tmp_req.validate()
        request = main_models.CreateVoiceAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.nls_engine):
            body['NlsEngine'] = request.nls_engine
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateVoiceAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVoiceAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_voice_access_profile_with_options_async(
        self,
        tmp_req: main_models.CreateVoiceAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateVoiceAccessProfileResponse:
        tmp_req.validate()
        request = main_models.CreateVoiceAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.nls_engine):
            body['NlsEngine'] = request.nls_engine
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateVoiceAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVoiceAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_voice_access_profile(
        self,
        request: main_models.CreateVoiceAccessProfileRequest,
    ) -> main_models.CreateVoiceAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.create_voice_access_profile_with_options(request, runtime)

    async def create_voice_access_profile_async(
        self,
        request: main_models.CreateVoiceAccessProfileRequest,
    ) -> main_models.CreateVoiceAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.create_voice_access_profile_with_options_async(request, runtime)

    def delete_clone_voice_with_options(
        self,
        request: main_models.DeleteCloneVoiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCloneVoiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.clone_voice_id):
            body['CloneVoiceId'] = request.clone_voice_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCloneVoice',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCloneVoiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_clone_voice_with_options_async(
        self,
        request: main_models.DeleteCloneVoiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCloneVoiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.clone_voice_id):
            body['CloneVoiceId'] = request.clone_voice_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCloneVoice',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCloneVoiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_clone_voice(
        self,
        request: main_models.DeleteCloneVoiceRequest,
    ) -> main_models.DeleteCloneVoiceResponse:
        runtime = RuntimeOptions()
        return self.delete_clone_voice_with_options(request, runtime)

    async def delete_clone_voice_async(
        self,
        request: main_models.DeleteCloneVoiceRequest,
    ) -> main_models.DeleteCloneVoiceResponse:
        runtime = RuntimeOptions()
        return await self.delete_clone_voice_with_options_async(request, runtime)

    def delete_corp_number_with_options(
        self,
        request: main_models.DeleteCorpNumberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCorpNumberResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.force):
            body['Force'] = request.force
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCorpNumber',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCorpNumberResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_corp_number_with_options_async(
        self,
        request: main_models.DeleteCorpNumberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCorpNumberResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.force):
            body['Force'] = request.force
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteCorpNumber',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCorpNumberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_corp_number(
        self,
        request: main_models.DeleteCorpNumberRequest,
    ) -> main_models.DeleteCorpNumberResponse:
        runtime = RuntimeOptions()
        return self.delete_corp_number_with_options(request, runtime)

    async def delete_corp_number_async(
        self,
        request: main_models.DeleteCorpNumberRequest,
    ) -> main_models.DeleteCorpNumberResponse:
        runtime = RuntimeOptions()
        return await self.delete_corp_number_with_options_async(request, runtime)

    def delete_flash_sms_access_profile_with_options(
        self,
        request: main_models.DeleteFlashSmsAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteFlashSmsAccessProfileResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteFlashSmsAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteFlashSmsAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_flash_sms_access_profile_with_options_async(
        self,
        request: main_models.DeleteFlashSmsAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteFlashSmsAccessProfileResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteFlashSmsAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteFlashSmsAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_flash_sms_access_profile(
        self,
        request: main_models.DeleteFlashSmsAccessProfileRequest,
    ) -> main_models.DeleteFlashSmsAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.delete_flash_sms_access_profile_with_options(request, runtime)

    async def delete_flash_sms_access_profile_async(
        self,
        request: main_models.DeleteFlashSmsAccessProfileRequest,
    ) -> main_models.DeleteFlashSmsAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.delete_flash_sms_access_profile_with_options_async(request, runtime)

    def delete_instance_with_options(
        self,
        request: main_models.DeleteInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_instance_with_options_async(
        self,
        request: main_models.DeleteInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_instance(
        self,
        request: main_models.DeleteInstanceRequest,
    ) -> main_models.DeleteInstanceResponse:
        runtime = RuntimeOptions()
        return self.delete_instance_with_options(request, runtime)

    async def delete_instance_async(
        self,
        request: main_models.DeleteInstanceRequest,
    ) -> main_models.DeleteInstanceResponse:
        runtime = RuntimeOptions()
        return await self.delete_instance_with_options_async(request, runtime)

    def delete_llm_access_profile_with_options(
        self,
        request: main_models.DeleteLlmAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLlmAccessProfileResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLlmAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLlmAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_llm_access_profile_with_options_async(
        self,
        request: main_models.DeleteLlmAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLlmAccessProfileResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLlmAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLlmAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_llm_access_profile(
        self,
        request: main_models.DeleteLlmAccessProfileRequest,
    ) -> main_models.DeleteLlmAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.delete_llm_access_profile_with_options(request, runtime)

    async def delete_llm_access_profile_async(
        self,
        request: main_models.DeleteLlmAccessProfileRequest,
    ) -> main_models.DeleteLlmAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.delete_llm_access_profile_with_options_async(request, runtime)

    def delete_numbers_with_options(
        self,
        tmp_req: main_models.DeleteNumbersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNumbersResponse:
        tmp_req.validate()
        request = main_models.DeleteNumbersShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.numbers):
            request.numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.numbers, 'Numbers', 'json')
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        body = {}
        if not DaraCore.is_null(request.numbers_shrink):
            body['Numbers'] = request.numbers_shrink
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNumbers',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNumbersResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_numbers_with_options_async(
        self,
        tmp_req: main_models.DeleteNumbersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteNumbersResponse:
        tmp_req.validate()
        request = main_models.DeleteNumbersShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.numbers):
            request.numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.numbers, 'Numbers', 'json')
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        body = {}
        if not DaraCore.is_null(request.numbers_shrink):
            body['Numbers'] = request.numbers_shrink
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteNumbers',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteNumbersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_numbers(
        self,
        request: main_models.DeleteNumbersRequest,
    ) -> main_models.DeleteNumbersResponse:
        runtime = RuntimeOptions()
        return self.delete_numbers_with_options(request, runtime)

    async def delete_numbers_async(
        self,
        request: main_models.DeleteNumbersRequest,
    ) -> main_models.DeleteNumbersResponse:
        runtime = RuntimeOptions()
        return await self.delete_numbers_with_options_async(request, runtime)

    def delete_outbound_call_restriction_with_options(
        self,
        tmp_req: main_models.DeleteOutboundCallRestrictionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOutboundCallRestrictionResponse:
        tmp_req.validate()
        request = main_models.DeleteOutboundCallRestrictionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.restriction_id_list):
            request.restriction_id_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.restriction_id_list, 'RestrictionIdList', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.restriction_id_list_shrink):
            body['RestrictionIdList'] = request.restriction_id_list_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOutboundCallRestriction',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOutboundCallRestrictionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_outbound_call_restriction_with_options_async(
        self,
        tmp_req: main_models.DeleteOutboundCallRestrictionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteOutboundCallRestrictionResponse:
        tmp_req.validate()
        request = main_models.DeleteOutboundCallRestrictionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.restriction_id_list):
            request.restriction_id_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.restriction_id_list, 'RestrictionIdList', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.restriction_id_list_shrink):
            body['RestrictionIdList'] = request.restriction_id_list_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteOutboundCallRestriction',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteOutboundCallRestrictionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_outbound_call_restriction(
        self,
        request: main_models.DeleteOutboundCallRestrictionRequest,
    ) -> main_models.DeleteOutboundCallRestrictionResponse:
        runtime = RuntimeOptions()
        return self.delete_outbound_call_restriction_with_options(request, runtime)

    async def delete_outbound_call_restriction_async(
        self,
        request: main_models.DeleteOutboundCallRestrictionRequest,
    ) -> main_models.DeleteOutboundCallRestrictionResponse:
        runtime = RuntimeOptions()
        return await self.delete_outbound_call_restriction_with_options_async(request, runtime)

    def delete_script_with_options(
        self,
        request: main_models.DeleteScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteScriptResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_script_with_options_async(
        self,
        request: main_models.DeleteScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteScriptResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_script(
        self,
        request: main_models.DeleteScriptRequest,
    ) -> main_models.DeleteScriptResponse:
        runtime = RuntimeOptions()
        return self.delete_script_with_options(request, runtime)

    async def delete_script_async(
        self,
        request: main_models.DeleteScriptRequest,
    ) -> main_models.DeleteScriptResponse:
        runtime = RuntimeOptions()
        return await self.delete_script_with_options_async(request, runtime)

    def delete_voice_access_profile_with_options(
        self,
        request: main_models.DeleteVoiceAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVoiceAccessProfileResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVoiceAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVoiceAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_voice_access_profile_with_options_async(
        self,
        request: main_models.DeleteVoiceAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVoiceAccessProfileResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVoiceAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVoiceAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_voice_access_profile(
        self,
        request: main_models.DeleteVoiceAccessProfileRequest,
    ) -> main_models.DeleteVoiceAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.delete_voice_access_profile_with_options(request, runtime)

    async def delete_voice_access_profile_async(
        self,
        request: main_models.DeleteVoiceAccessProfileRequest,
    ) -> main_models.DeleteVoiceAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.delete_voice_access_profile_with_options_async(request, runtime)

    def dialogue_with_sse(
        self,
        request: main_models.DialogueRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.DialogueResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Dialogue',
            version = '2025-11-11',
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
                    main_models.DialogueResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def dialogue_with_sse_async(
        self,
        request: main_models.DialogueRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.DialogueResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Dialogue',
            version = '2025-11-11',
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
                    main_models.DialogueResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def dialogue_with_options(
        self,
        request: main_models.DialogueRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DialogueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Dialogue',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DialogueResponse(),
            self.call_api(params, req, runtime)
        )

    async def dialogue_with_options_async(
        self,
        request: main_models.DialogueRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DialogueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'Dialogue',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DialogueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def dialogue(
        self,
        request: main_models.DialogueRequest,
    ) -> main_models.DialogueResponse:
        runtime = RuntimeOptions()
        return self.dialogue_with_options(request, runtime)

    async def dialogue_async(
        self,
        request: main_models.DialogueRequest,
    ) -> main_models.DialogueResponse:
        runtime = RuntimeOptions()
        return await self.dialogue_with_options_async(request, runtime)

    def disable_subscription_with_options(
        self,
        request: main_models.DisableSubscriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableSubscriptionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DisableSubscription',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_subscription_with_options_async(
        self,
        request: main_models.DisableSubscriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableSubscriptionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DisableSubscription',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_subscription(
        self,
        request: main_models.DisableSubscriptionRequest,
    ) -> main_models.DisableSubscriptionResponse:
        runtime = RuntimeOptions()
        return self.disable_subscription_with_options(request, runtime)

    async def disable_subscription_async(
        self,
        request: main_models.DisableSubscriptionRequest,
    ) -> main_models.DisableSubscriptionResponse:
        runtime = RuntimeOptions()
        return await self.disable_subscription_with_options_async(request, runtime)

    def end_session_with_options(
        self,
        request: main_models.EndSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EndSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EndSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EndSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def end_session_with_options_async(
        self,
        request: main_models.EndSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EndSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EndSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EndSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def end_session(
        self,
        request: main_models.EndSessionRequest,
    ) -> main_models.EndSessionResponse:
        runtime = RuntimeOptions()
        return self.end_session_with_options(request, runtime)

    async def end_session_async(
        self,
        request: main_models.EndSessionRequest,
    ) -> main_models.EndSessionResponse:
        runtime = RuntimeOptions()
        return await self.end_session_with_options_async(request, runtime)

    def end_trial_session_with_options(
        self,
        request: main_models.EndTrialSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EndTrialSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EndTrialSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EndTrialSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def end_trial_session_with_options_async(
        self,
        request: main_models.EndTrialSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EndTrialSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EndTrialSession',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EndTrialSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def end_trial_session(
        self,
        request: main_models.EndTrialSessionRequest,
    ) -> main_models.EndTrialSessionResponse:
        runtime = RuntimeOptions()
        return self.end_trial_session_with_options(request, runtime)

    async def end_trial_session_async(
        self,
        request: main_models.EndTrialSessionRequest,
    ) -> main_models.EndTrialSessionResponse:
        runtime = RuntimeOptions()
        return await self.end_trial_session_with_options_async(request, runtime)

    def get_call_detail_record_with_options(
        self,
        request: main_models.GetCallDetailRecordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCallDetailRecordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCallDetailRecord',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCallDetailRecordResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_call_detail_record_with_options_async(
        self,
        request: main_models.GetCallDetailRecordRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCallDetailRecordResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCallDetailRecord',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCallDetailRecordResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_call_detail_record(
        self,
        request: main_models.GetCallDetailRecordRequest,
    ) -> main_models.GetCallDetailRecordResponse:
        runtime = RuntimeOptions()
        return self.get_call_detail_record_with_options(request, runtime)

    async def get_call_detail_record_async(
        self,
        request: main_models.GetCallDetailRecordRequest,
    ) -> main_models.GetCallDetailRecordResponse:
        runtime = RuntimeOptions()
        return await self.get_call_detail_record_with_options_async(request, runtime)

    def get_campaign_with_options(
        self,
        request: main_models.GetCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCampaignResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_campaign_with_options_async(
        self,
        request: main_models.GetCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCampaignResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_campaign(
        self,
        request: main_models.GetCampaignRequest,
    ) -> main_models.GetCampaignResponse:
        runtime = RuntimeOptions()
        return self.get_campaign_with_options(request, runtime)

    async def get_campaign_async(
        self,
        request: main_models.GetCampaignRequest,
    ) -> main_models.GetCampaignResponse:
        runtime = RuntimeOptions()
        return await self.get_campaign_with_options_async(request, runtime)

    def get_case_detail_with_options(
        self,
        request: main_models.GetCaseDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCaseDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.case_id):
            query['CaseId'] = request.case_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCaseDetail',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCaseDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_case_detail_with_options_async(
        self,
        request: main_models.GetCaseDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCaseDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.case_id):
            query['CaseId'] = request.case_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCaseDetail',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCaseDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_case_detail(
        self,
        request: main_models.GetCaseDetailRequest,
    ) -> main_models.GetCaseDetailResponse:
        runtime = RuntimeOptions()
        return self.get_case_detail_with_options(request, runtime)

    async def get_case_detail_async(
        self,
        request: main_models.GetCaseDetailRequest,
    ) -> main_models.GetCaseDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_case_detail_with_options_async(request, runtime)

    def get_data_channel_credential_with_options(
        self,
        request: main_models.GetDataChannelCredentialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDataChannelCredentialResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDataChannelCredential',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDataChannelCredentialResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_data_channel_credential_with_options_async(
        self,
        request: main_models.GetDataChannelCredentialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDataChannelCredentialResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDataChannelCredential',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDataChannelCredentialResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_data_channel_credential(
        self,
        request: main_models.GetDataChannelCredentialRequest,
    ) -> main_models.GetDataChannelCredentialResponse:
        runtime = RuntimeOptions()
        return self.get_data_channel_credential_with_options(request, runtime)

    async def get_data_channel_credential_async(
        self,
        request: main_models.GetDataChannelCredentialRequest,
    ) -> main_models.GetDataChannelCredentialResponse:
        runtime = RuntimeOptions()
        return await self.get_data_channel_credential_with_options_async(request, runtime)

    def get_instance_with_options(
        self,
        request: main_models.GetInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_instance_with_options_async(
        self,
        request: main_models.GetInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_instance(
        self,
        request: main_models.GetInstanceRequest,
    ) -> main_models.GetInstanceResponse:
        runtime = RuntimeOptions()
        return self.get_instance_with_options(request, runtime)

    async def get_instance_async(
        self,
        request: main_models.GetInstanceRequest,
    ) -> main_models.GetInstanceResponse:
        runtime = RuntimeOptions()
        return await self.get_instance_with_options_async(request, runtime)

    def get_recording_with_options(
        self,
        request: main_models.GetRecordingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRecordingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.session_id):
            body['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRecording',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRecordingResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_recording_with_options_async(
        self,
        request: main_models.GetRecordingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRecordingResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.session_id):
            body['SessionId'] = request.session_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetRecording',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRecordingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_recording(
        self,
        request: main_models.GetRecordingRequest,
    ) -> main_models.GetRecordingResponse:
        runtime = RuntimeOptions()
        return self.get_recording_with_options(request, runtime)

    async def get_recording_async(
        self,
        request: main_models.GetRecordingRequest,
    ) -> main_models.GetRecordingResponse:
        runtime = RuntimeOptions()
        return await self.get_recording_with_options_async(request, runtime)

    def get_script_profile_template_with_options(
        self,
        request: main_models.GetScriptProfileTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScriptProfileTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.template_id):
            body['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetScriptProfileTemplate',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScriptProfileTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_script_profile_template_with_options_async(
        self,
        request: main_models.GetScriptProfileTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScriptProfileTemplateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.template_id):
            body['TemplateId'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetScriptProfileTemplate',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScriptProfileTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_script_profile_template(
        self,
        request: main_models.GetScriptProfileTemplateRequest,
    ) -> main_models.GetScriptProfileTemplateResponse:
        runtime = RuntimeOptions()
        return self.get_script_profile_template_with_options(request, runtime)

    async def get_script_profile_template_async(
        self,
        request: main_models.GetScriptProfileTemplateRequest,
    ) -> main_models.GetScriptProfileTemplateResponse:
        runtime = RuntimeOptions()
        return await self.get_script_profile_template_with_options_async(request, runtime)

    def get_subscription_with_options(
        self,
        request: main_models.GetSubscriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSubscriptionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetSubscription',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_subscription_with_options_async(
        self,
        request: main_models.GetSubscriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSubscriptionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetSubscription',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_subscription(
        self,
        request: main_models.GetSubscriptionRequest,
    ) -> main_models.GetSubscriptionResponse:
        runtime = RuntimeOptions()
        return self.get_subscription_with_options(request, runtime)

    async def get_subscription_async(
        self,
        request: main_models.GetSubscriptionRequest,
    ) -> main_models.GetSubscriptionResponse:
        runtime = RuntimeOptions()
        return await self.get_subscription_with_options_async(request, runtime)

    def get_trial_access_channel_with_options(
        self,
        request: main_models.GetTrialAccessChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTrialAccessChannelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTrialAccessChannel',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTrialAccessChannelResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_trial_access_channel_with_options_async(
        self,
        request: main_models.GetTrialAccessChannelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTrialAccessChannelResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTrialAccessChannel',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTrialAccessChannelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_trial_access_channel(
        self,
        request: main_models.GetTrialAccessChannelRequest,
    ) -> main_models.GetTrialAccessChannelResponse:
        runtime = RuntimeOptions()
        return self.get_trial_access_channel_with_options(request, runtime)

    async def get_trial_access_channel_async(
        self,
        request: main_models.GetTrialAccessChannelRequest,
    ) -> main_models.GetTrialAccessChannelResponse:
        runtime = RuntimeOptions()
        return await self.get_trial_access_channel_with_options_async(request, runtime)

    def get_trial_data_channel_credential_with_options(
        self,
        request: main_models.GetTrialDataChannelCredentialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTrialDataChannelCredentialResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTrialDataChannelCredential',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTrialDataChannelCredentialResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_trial_data_channel_credential_with_options_async(
        self,
        request: main_models.GetTrialDataChannelCredentialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTrialDataChannelCredentialResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTrialDataChannelCredential',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTrialDataChannelCredentialResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_trial_data_channel_credential(
        self,
        request: main_models.GetTrialDataChannelCredentialRequest,
    ) -> main_models.GetTrialDataChannelCredentialResponse:
        runtime = RuntimeOptions()
        return self.get_trial_data_channel_credential_with_options(request, runtime)

    async def get_trial_data_channel_credential_async(
        self,
        request: main_models.GetTrialDataChannelCredentialRequest,
    ) -> main_models.GetTrialDataChannelCredentialResponse:
        runtime = RuntimeOptions()
        return await self.get_trial_data_channel_credential_with_options_async(request, runtime)

    def list_asr_models_with_options(
        self,
        request: main_models.ListAsrModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAsrModelsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAsrModels',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAsrModelsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_asr_models_with_options_async(
        self,
        request: main_models.ListAsrModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAsrModelsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAsrModels',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAsrModelsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_asr_models(
        self,
        request: main_models.ListAsrModelsRequest,
    ) -> main_models.ListAsrModelsResponse:
        runtime = RuntimeOptions()
        return self.list_asr_models_with_options(request, runtime)

    async def list_asr_models_async(
        self,
        request: main_models.ListAsrModelsRequest,
    ) -> main_models.ListAsrModelsResponse:
        runtime = RuntimeOptions()
        return await self.list_asr_models_with_options_async(request, runtime)

    def list_call_detail_records_with_options(
        self,
        tmp_req: main_models.ListCallDetailRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCallDetailRecordsResponse:
        tmp_req.validate()
        request = main_models.ListCallDetailRecordsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.disposition_codes):
            request.disposition_codes_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_codes, 'DispositionCodes', 'json')
        if not DaraCore.is_null(tmp_req.disposition_reasons):
            request.disposition_reasons_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_reasons, 'DispositionReasons', 'json')
        if not DaraCore.is_null(tmp_req.label_search):
            request.label_search_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_search, 'LabelSearch', 'json')
        if not DaraCore.is_null(tmp_req.session_ids):
            request.session_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.session_ids, 'SessionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.access_channel_id):
            query['AccessChannelId'] = request.access_channel_id
        if not DaraCore.is_null(request.access_channel_type):
            query['AccessChannelType'] = request.access_channel_type
        if not DaraCore.is_null(request.callee):
            query['Callee'] = request.callee
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.case_id):
            query['CaseId'] = request.case_id
        if not DaraCore.is_null(request.disposition_codes_shrink):
            query['DispositionCodes'] = request.disposition_codes_shrink
        if not DaraCore.is_null(request.disposition_reasons_shrink):
            query['DispositionReasons'] = request.disposition_reasons_shrink
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.include_transcripts):
            query['IncludeTranscripts'] = request.include_transcripts
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.label_search_shrink):
            query['LabelSearch'] = request.label_search_shrink
        if not DaraCore.is_null(request.max_talk_turns):
            query['MaxTalkTurns'] = request.max_talk_turns
        if not DaraCore.is_null(request.min_talk_turns):
            query['MinTalkTurns'] = request.min_talk_turns
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_ids_shrink):
            query['SessionIds'] = request.session_ids_shrink
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_completed):
            query['TaskCompleted'] = request.task_completed
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCallDetailRecords',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCallDetailRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_call_detail_records_with_options_async(
        self,
        tmp_req: main_models.ListCallDetailRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCallDetailRecordsResponse:
        tmp_req.validate()
        request = main_models.ListCallDetailRecordsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.disposition_codes):
            request.disposition_codes_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_codes, 'DispositionCodes', 'json')
        if not DaraCore.is_null(tmp_req.disposition_reasons):
            request.disposition_reasons_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_reasons, 'DispositionReasons', 'json')
        if not DaraCore.is_null(tmp_req.label_search):
            request.label_search_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_search, 'LabelSearch', 'json')
        if not DaraCore.is_null(tmp_req.session_ids):
            request.session_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.session_ids, 'SessionIds', 'json')
        query = {}
        if not DaraCore.is_null(request.access_channel_id):
            query['AccessChannelId'] = request.access_channel_id
        if not DaraCore.is_null(request.access_channel_type):
            query['AccessChannelType'] = request.access_channel_type
        if not DaraCore.is_null(request.callee):
            query['Callee'] = request.callee
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.case_id):
            query['CaseId'] = request.case_id
        if not DaraCore.is_null(request.disposition_codes_shrink):
            query['DispositionCodes'] = request.disposition_codes_shrink
        if not DaraCore.is_null(request.disposition_reasons_shrink):
            query['DispositionReasons'] = request.disposition_reasons_shrink
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.include_transcripts):
            query['IncludeTranscripts'] = request.include_transcripts
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.label_search_shrink):
            query['LabelSearch'] = request.label_search_shrink
        if not DaraCore.is_null(request.max_talk_turns):
            query['MaxTalkTurns'] = request.max_talk_turns
        if not DaraCore.is_null(request.min_talk_turns):
            query['MinTalkTurns'] = request.min_talk_turns
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_ids_shrink):
            query['SessionIds'] = request.session_ids_shrink
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.task_completed):
            query['TaskCompleted'] = request.task_completed
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCallDetailRecords',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCallDetailRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_call_detail_records(
        self,
        request: main_models.ListCallDetailRecordsRequest,
    ) -> main_models.ListCallDetailRecordsResponse:
        runtime = RuntimeOptions()
        return self.list_call_detail_records_with_options(request, runtime)

    async def list_call_detail_records_async(
        self,
        request: main_models.ListCallDetailRecordsRequest,
    ) -> main_models.ListCallDetailRecordsResponse:
        runtime = RuntimeOptions()
        return await self.list_call_detail_records_with_options_async(request, runtime)

    def list_campaigns_with_options(
        self,
        request: main_models.ListCampaignsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCampaignsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.actual_start_time_from):
            query['ActualStartTimeFrom'] = request.actual_start_time_from
        if not DaraCore.is_null(request.actual_start_time_to):
            query['ActualStartTimeTo'] = request.actual_start_time_to
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.planned_start_time_from):
            query['PlannedStartTimeFrom'] = request.planned_start_time_from
        if not DaraCore.is_null(request.planned_start_time_to):
            query['PlannedStartTimeTo'] = request.planned_start_time_to
        if not DaraCore.is_null(request.state):
            query['State'] = request.state
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCampaigns',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCampaignsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_campaigns_with_options_async(
        self,
        request: main_models.ListCampaignsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCampaignsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.actual_start_time_from):
            query['ActualStartTimeFrom'] = request.actual_start_time_from
        if not DaraCore.is_null(request.actual_start_time_to):
            query['ActualStartTimeTo'] = request.actual_start_time_to
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.planned_start_time_from):
            query['PlannedStartTimeFrom'] = request.planned_start_time_from
        if not DaraCore.is_null(request.planned_start_time_to):
            query['PlannedStartTimeTo'] = request.planned_start_time_to
        if not DaraCore.is_null(request.state):
            query['State'] = request.state
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCampaigns',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCampaignsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_campaigns(
        self,
        request: main_models.ListCampaignsRequest,
    ) -> main_models.ListCampaignsResponse:
        runtime = RuntimeOptions()
        return self.list_campaigns_with_options(request, runtime)

    async def list_campaigns_async(
        self,
        request: main_models.ListCampaignsRequest,
    ) -> main_models.ListCampaignsResponse:
        runtime = RuntimeOptions()
        return await self.list_campaigns_with_options_async(request, runtime)

    def list_cases_with_options(
        self,
        tmp_req: main_models.ListCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCasesResponse:
        tmp_req.validate()
        request = main_models.ListCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.case_ids):
            request.case_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.case_ids, 'CaseIds', 'json')
        if not DaraCore.is_null(tmp_req.disposition_codes):
            request.disposition_codes_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_codes, 'DispositionCodes', 'json')
        if not DaraCore.is_null(tmp_req.disposition_reasons):
            request.disposition_reasons_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_reasons, 'DispositionReasons', 'json')
        if not DaraCore.is_null(tmp_req.label_search):
            request.label_search_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_search, 'LabelSearch', 'json')
        if not DaraCore.is_null(tmp_req.states):
            request.states_shrink = Utils.array_to_string_with_specified_style(tmp_req.states, 'States', 'json')
        query = {}
        if not DaraCore.is_null(request.access_channel_id):
            query['AccessChannelId'] = request.access_channel_id
        if not DaraCore.is_null(request.access_channel_type):
            query['AccessChannelType'] = request.access_channel_type
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.case_completed):
            query['CaseCompleted'] = request.case_completed
        if not DaraCore.is_null(request.case_ids_shrink):
            query['CaseIds'] = request.case_ids_shrink
        if not DaraCore.is_null(request.disposition_codes_shrink):
            query['DispositionCodes'] = request.disposition_codes_shrink
        if not DaraCore.is_null(request.disposition_reasons_shrink):
            query['DispositionReasons'] = request.disposition_reasons_shrink
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.label_search_shrink):
            query['LabelSearch'] = request.label_search_shrink
        if not DaraCore.is_null(request.max_ringing_duration):
            query['MaxRingingDuration'] = request.max_ringing_duration
        if not DaraCore.is_null(request.max_talk_time):
            query['MaxTalkTime'] = request.max_talk_time
        if not DaraCore.is_null(request.max_talk_turns):
            query['MaxTalkTurns'] = request.max_talk_turns
        if not DaraCore.is_null(request.min_ringing_duration):
            query['MinRingingDuration'] = request.min_ringing_duration
        if not DaraCore.is_null(request.min_talk_time):
            query['MinTalkTime'] = request.min_talk_time
        if not DaraCore.is_null(request.min_talk_turns):
            query['MinTalkTurns'] = request.min_talk_turns
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.states_shrink):
            query['States'] = request.states_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCases',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_cases_with_options_async(
        self,
        tmp_req: main_models.ListCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCasesResponse:
        tmp_req.validate()
        request = main_models.ListCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.case_ids):
            request.case_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.case_ids, 'CaseIds', 'json')
        if not DaraCore.is_null(tmp_req.disposition_codes):
            request.disposition_codes_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_codes, 'DispositionCodes', 'json')
        if not DaraCore.is_null(tmp_req.disposition_reasons):
            request.disposition_reasons_shrink = Utils.array_to_string_with_specified_style(tmp_req.disposition_reasons, 'DispositionReasons', 'json')
        if not DaraCore.is_null(tmp_req.label_search):
            request.label_search_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_search, 'LabelSearch', 'json')
        if not DaraCore.is_null(tmp_req.states):
            request.states_shrink = Utils.array_to_string_with_specified_style(tmp_req.states, 'States', 'json')
        query = {}
        if not DaraCore.is_null(request.access_channel_id):
            query['AccessChannelId'] = request.access_channel_id
        if not DaraCore.is_null(request.access_channel_type):
            query['AccessChannelType'] = request.access_channel_type
        if not DaraCore.is_null(request.caller):
            query['Caller'] = request.caller
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.case_completed):
            query['CaseCompleted'] = request.case_completed
        if not DaraCore.is_null(request.case_ids_shrink):
            query['CaseIds'] = request.case_ids_shrink
        if not DaraCore.is_null(request.disposition_codes_shrink):
            query['DispositionCodes'] = request.disposition_codes_shrink
        if not DaraCore.is_null(request.disposition_reasons_shrink):
            query['DispositionReasons'] = request.disposition_reasons_shrink
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.label_search_shrink):
            query['LabelSearch'] = request.label_search_shrink
        if not DaraCore.is_null(request.max_ringing_duration):
            query['MaxRingingDuration'] = request.max_ringing_duration
        if not DaraCore.is_null(request.max_talk_time):
            query['MaxTalkTime'] = request.max_talk_time
        if not DaraCore.is_null(request.max_talk_turns):
            query['MaxTalkTurns'] = request.max_talk_turns
        if not DaraCore.is_null(request.min_ringing_duration):
            query['MinRingingDuration'] = request.min_ringing_duration
        if not DaraCore.is_null(request.min_talk_time):
            query['MinTalkTime'] = request.min_talk_time
        if not DaraCore.is_null(request.min_talk_turns):
            query['MinTalkTurns'] = request.min_talk_turns
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.states_shrink):
            query['States'] = request.states_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCases',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_cases(
        self,
        request: main_models.ListCasesRequest,
    ) -> main_models.ListCasesResponse:
        runtime = RuntimeOptions()
        return self.list_cases_with_options(request, runtime)

    async def list_cases_async(
        self,
        request: main_models.ListCasesRequest,
    ) -> main_models.ListCasesResponse:
        runtime = RuntimeOptions()
        return await self.list_cases_with_options_async(request, runtime)

    def list_clone_voice_models_with_options(
        self,
        request: main_models.ListCloneVoiceModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCloneVoiceModelsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCloneVoiceModels',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCloneVoiceModelsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_clone_voice_models_with_options_async(
        self,
        request: main_models.ListCloneVoiceModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCloneVoiceModelsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCloneVoiceModels',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCloneVoiceModelsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_clone_voice_models(
        self,
        request: main_models.ListCloneVoiceModelsRequest,
    ) -> main_models.ListCloneVoiceModelsResponse:
        runtime = RuntimeOptions()
        return self.list_clone_voice_models_with_options(request, runtime)

    async def list_clone_voice_models_async(
        self,
        request: main_models.ListCloneVoiceModelsRequest,
    ) -> main_models.ListCloneVoiceModelsResponse:
        runtime = RuntimeOptions()
        return await self.list_clone_voice_models_with_options_async(request, runtime)

    def list_clone_voices_with_options(
        self,
        request: main_models.ListCloneVoicesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCloneVoicesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCloneVoices',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCloneVoicesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_clone_voices_with_options_async(
        self,
        request: main_models.ListCloneVoicesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCloneVoicesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCloneVoices',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCloneVoicesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_clone_voices(
        self,
        request: main_models.ListCloneVoicesRequest,
    ) -> main_models.ListCloneVoicesResponse:
        runtime = RuntimeOptions()
        return self.list_clone_voices_with_options(request, runtime)

    async def list_clone_voices_async(
        self,
        request: main_models.ListCloneVoicesRequest,
    ) -> main_models.ListCloneVoicesResponse:
        runtime = RuntimeOptions()
        return await self.list_clone_voices_with_options_async(request, runtime)

    def list_corp_numbers_with_options(
        self,
        request: main_models.ListCorpNumbersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCorpNumbersResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sip_trunk_id):
            body['SipTrunkId'] = request.sip_trunk_id
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCorpNumbers',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCorpNumbersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_corp_numbers_with_options_async(
        self,
        request: main_models.ListCorpNumbersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCorpNumbersResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sip_trunk_id):
            body['SipTrunkId'] = request.sip_trunk_id
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListCorpNumbers',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCorpNumbersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_corp_numbers(
        self,
        request: main_models.ListCorpNumbersRequest,
    ) -> main_models.ListCorpNumbersResponse:
        runtime = RuntimeOptions()
        return self.list_corp_numbers_with_options(request, runtime)

    async def list_corp_numbers_async(
        self,
        request: main_models.ListCorpNumbersRequest,
    ) -> main_models.ListCorpNumbersResponse:
        runtime = RuntimeOptions()
        return await self.list_corp_numbers_with_options_async(request, runtime)

    def list_flash_sms_access_profiles_with_options(
        self,
        request: main_models.ListFlashSmsAccessProfilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFlashSmsAccessProfilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListFlashSmsAccessProfiles',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFlashSmsAccessProfilesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_flash_sms_access_profiles_with_options_async(
        self,
        request: main_models.ListFlashSmsAccessProfilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFlashSmsAccessProfilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListFlashSmsAccessProfiles',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFlashSmsAccessProfilesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_flash_sms_access_profiles(
        self,
        request: main_models.ListFlashSmsAccessProfilesRequest,
    ) -> main_models.ListFlashSmsAccessProfilesResponse:
        runtime = RuntimeOptions()
        return self.list_flash_sms_access_profiles_with_options(request, runtime)

    async def list_flash_sms_access_profiles_async(
        self,
        request: main_models.ListFlashSmsAccessProfilesRequest,
    ) -> main_models.ListFlashSmsAccessProfilesResponse:
        runtime = RuntimeOptions()
        return await self.list_flash_sms_access_profiles_with_options_async(request, runtime)

    def list_flash_sms_providers_with_options(
        self,
        request: main_models.ListFlashSmsProvidersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFlashSmsProvidersResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListFlashSmsProviders',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFlashSmsProvidersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_flash_sms_providers_with_options_async(
        self,
        request: main_models.ListFlashSmsProvidersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFlashSmsProvidersResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListFlashSmsProviders',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFlashSmsProvidersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_flash_sms_providers(
        self,
        request: main_models.ListFlashSmsProvidersRequest,
    ) -> main_models.ListFlashSmsProvidersResponse:
        runtime = RuntimeOptions()
        return self.list_flash_sms_providers_with_options(request, runtime)

    async def list_flash_sms_providers_async(
        self,
        request: main_models.ListFlashSmsProvidersRequest,
    ) -> main_models.ListFlashSmsProvidersResponse:
        runtime = RuntimeOptions()
        return await self.list_flash_sms_providers_with_options_async(request, runtime)

    def list_flash_sms_templates_with_options(
        self,
        request: main_models.ListFlashSmsTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFlashSmsTemplatesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_id):
            body['ProviderId'] = request.provider_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListFlashSmsTemplates',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFlashSmsTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_flash_sms_templates_with_options_async(
        self,
        request: main_models.ListFlashSmsTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFlashSmsTemplatesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider_id):
            body['ProviderId'] = request.provider_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListFlashSmsTemplates',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFlashSmsTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_flash_sms_templates(
        self,
        request: main_models.ListFlashSmsTemplatesRequest,
    ) -> main_models.ListFlashSmsTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_flash_sms_templates_with_options(request, runtime)

    async def list_flash_sms_templates_async(
        self,
        request: main_models.ListFlashSmsTemplatesRequest,
    ) -> main_models.ListFlashSmsTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_flash_sms_templates_with_options_async(request, runtime)

    def list_instance_bindings_of_number_with_options(
        self,
        request: main_models.ListInstanceBindingsOfNumberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInstanceBindingsOfNumberResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListInstanceBindingsOfNumber',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInstanceBindingsOfNumberResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_instance_bindings_of_number_with_options_async(
        self,
        request: main_models.ListInstanceBindingsOfNumberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInstanceBindingsOfNumberResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListInstanceBindingsOfNumber',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInstanceBindingsOfNumberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_instance_bindings_of_number(
        self,
        request: main_models.ListInstanceBindingsOfNumberRequest,
    ) -> main_models.ListInstanceBindingsOfNumberResponse:
        runtime = RuntimeOptions()
        return self.list_instance_bindings_of_number_with_options(request, runtime)

    async def list_instance_bindings_of_number_async(
        self,
        request: main_models.ListInstanceBindingsOfNumberRequest,
    ) -> main_models.ListInstanceBindingsOfNumberResponse:
        runtime = RuntimeOptions()
        return await self.list_instance_bindings_of_number_with_options_async(request, runtime)

    def list_instances_with_options(
        self,
        request: main_models.ListInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInstancesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListInstances',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInstancesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_instances_with_options_async(
        self,
        request: main_models.ListInstancesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInstancesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListInstances',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.list_instances_with_options(request, runtime)

    async def list_instances_async(
        self,
        request: main_models.ListInstancesRequest,
    ) -> main_models.ListInstancesResponse:
        runtime = RuntimeOptions()
        return await self.list_instances_with_options_async(request, runtime)

    def list_llm_access_profiles_with_options(
        self,
        request: main_models.ListLlmAccessProfilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLlmAccessProfilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListLlmAccessProfiles',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLlmAccessProfilesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_llm_access_profiles_with_options_async(
        self,
        request: main_models.ListLlmAccessProfilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListLlmAccessProfilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListLlmAccessProfiles',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLlmAccessProfilesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_llm_access_profiles(
        self,
        request: main_models.ListLlmAccessProfilesRequest,
    ) -> main_models.ListLlmAccessProfilesResponse:
        runtime = RuntimeOptions()
        return self.list_llm_access_profiles_with_options(request, runtime)

    async def list_llm_access_profiles_async(
        self,
        request: main_models.ListLlmAccessProfilesRequest,
    ) -> main_models.ListLlmAccessProfilesResponse:
        runtime = RuntimeOptions()
        return await self.list_llm_access_profiles_with_options_async(request, runtime)

    def list_number_bindings_of_instance_with_options(
        self,
        request: main_models.ListNumberBindingsOfInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNumberBindingsOfInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListNumberBindingsOfInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNumberBindingsOfInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_number_bindings_of_instance_with_options_async(
        self,
        request: main_models.ListNumberBindingsOfInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNumberBindingsOfInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListNumberBindingsOfInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNumberBindingsOfInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_number_bindings_of_instance(
        self,
        request: main_models.ListNumberBindingsOfInstanceRequest,
    ) -> main_models.ListNumberBindingsOfInstanceResponse:
        runtime = RuntimeOptions()
        return self.list_number_bindings_of_instance_with_options(request, runtime)

    async def list_number_bindings_of_instance_async(
        self,
        request: main_models.ListNumberBindingsOfInstanceRequest,
    ) -> main_models.ListNumberBindingsOfInstanceResponse:
        runtime = RuntimeOptions()
        return await self.list_number_bindings_of_instance_with_options_async(request, runtime)

    def list_numbers_with_options(
        self,
        request: main_models.ListNumbersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNumbersResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sip_trunk_id):
            body['SipTrunkId'] = request.sip_trunk_id
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListNumbers',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNumbersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_numbers_with_options_async(
        self,
        request: main_models.ListNumbersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListNumbersResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sip_trunk_id):
            body['SipTrunkId'] = request.sip_trunk_id
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListNumbers',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNumbersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_numbers(
        self,
        request: main_models.ListNumbersRequest,
    ) -> main_models.ListNumbersResponse:
        runtime = RuntimeOptions()
        return self.list_numbers_with_options(request, runtime)

    async def list_numbers_async(
        self,
        request: main_models.ListNumbersRequest,
    ) -> main_models.ListNumbersResponse:
        runtime = RuntimeOptions()
        return await self.list_numbers_with_options_async(request, runtime)

    def list_outbound_call_restrictions_with_options(
        self,
        request: main_models.ListOutboundCallRestrictionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListOutboundCallRestrictionsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.policy):
            body['Policy'] = request.policy
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListOutboundCallRestrictions',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOutboundCallRestrictionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_outbound_call_restrictions_with_options_async(
        self,
        request: main_models.ListOutboundCallRestrictionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListOutboundCallRestrictionsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.policy):
            body['Policy'] = request.policy
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListOutboundCallRestrictions',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListOutboundCallRestrictionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_outbound_call_restrictions(
        self,
        request: main_models.ListOutboundCallRestrictionsRequest,
    ) -> main_models.ListOutboundCallRestrictionsResponse:
        runtime = RuntimeOptions()
        return self.list_outbound_call_restrictions_with_options(request, runtime)

    async def list_outbound_call_restrictions_async(
        self,
        request: main_models.ListOutboundCallRestrictionsRequest,
    ) -> main_models.ListOutboundCallRestrictionsResponse:
        runtime = RuntimeOptions()
        return await self.list_outbound_call_restrictions_with_options_async(request, runtime)

    def list_script_profile_templates_with_options(
        self,
        request: main_models.ListScriptProfileTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScriptProfileTemplatesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.nlu_engine):
            body['NluEngine'] = request.nlu_engine
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListScriptProfileTemplates',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScriptProfileTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_script_profile_templates_with_options_async(
        self,
        request: main_models.ListScriptProfileTemplatesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScriptProfileTemplatesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.nlu_engine):
            body['NluEngine'] = request.nlu_engine
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListScriptProfileTemplates',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScriptProfileTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_script_profile_templates(
        self,
        request: main_models.ListScriptProfileTemplatesRequest,
    ) -> main_models.ListScriptProfileTemplatesResponse:
        runtime = RuntimeOptions()
        return self.list_script_profile_templates_with_options(request, runtime)

    async def list_script_profile_templates_async(
        self,
        request: main_models.ListScriptProfileTemplatesRequest,
    ) -> main_models.ListScriptProfileTemplatesResponse:
        runtime = RuntimeOptions()
        return await self.list_script_profile_templates_with_options_async(request, runtime)

    def list_scripts_with_options(
        self,
        tmp_req: main_models.ListScriptsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScriptsResponse:
        tmp_req.validate()
        request = main_models.ListScriptsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.script_ids):
            request.script_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.script_ids, 'ScriptIds', 'json')
        body = {}
        if not DaraCore.is_null(request.builder_type):
            body['BuilderType'] = request.builder_type
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.nlu_engine):
            body['NluEngine'] = request.nlu_engine
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.publish_only):
            body['PublishOnly'] = request.publish_only
        if not DaraCore.is_null(request.script_ids_shrink):
            body['ScriptIds'] = request.script_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListScripts',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScriptsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_scripts_with_options_async(
        self,
        tmp_req: main_models.ListScriptsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScriptsResponse:
        tmp_req.validate()
        request = main_models.ListScriptsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.script_ids):
            request.script_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.script_ids, 'ScriptIds', 'json')
        body = {}
        if not DaraCore.is_null(request.builder_type):
            body['BuilderType'] = request.builder_type
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.nlu_engine):
            body['NluEngine'] = request.nlu_engine
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.publish_only):
            body['PublishOnly'] = request.publish_only
        if not DaraCore.is_null(request.script_ids_shrink):
            body['ScriptIds'] = request.script_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListScripts',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScriptsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_scripts(
        self,
        request: main_models.ListScriptsRequest,
    ) -> main_models.ListScriptsResponse:
        runtime = RuntimeOptions()
        return self.list_scripts_with_options(request, runtime)

    async def list_scripts_async(
        self,
        request: main_models.ListScriptsRequest,
    ) -> main_models.ListScriptsResponse:
        runtime = RuntimeOptions()
        return await self.list_scripts_with_options_async(request, runtime)

    def list_scripts_by_flow_with_options(
        self,
        request: main_models.ListScriptsByFlowRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScriptsByFlowResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.flow_id):
            body['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListScriptsByFlow',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScriptsByFlowResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_scripts_by_flow_with_options_async(
        self,
        request: main_models.ListScriptsByFlowRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScriptsByFlowResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.flow_id):
            body['FlowId'] = request.flow_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListScriptsByFlow',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScriptsByFlowResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_scripts_by_flow(
        self,
        request: main_models.ListScriptsByFlowRequest,
    ) -> main_models.ListScriptsByFlowResponse:
        runtime = RuntimeOptions()
        return self.list_scripts_by_flow_with_options(request, runtime)

    async def list_scripts_by_flow_async(
        self,
        request: main_models.ListScriptsByFlowRequest,
    ) -> main_models.ListScriptsByFlowResponse:
        runtime = RuntimeOptions()
        return await self.list_scripts_by_flow_with_options_async(request, runtime)

    def list_system_configs_with_options(
        self,
        request: main_models.ListSystemConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSystemConfigsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.object_id):
            body['ObjectId'] = request.object_id
        if not DaraCore.is_null(request.object_type):
            body['ObjectType'] = request.object_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListSystemConfigs',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSystemConfigsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_system_configs_with_options_async(
        self,
        request: main_models.ListSystemConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSystemConfigsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.object_id):
            body['ObjectId'] = request.object_id
        if not DaraCore.is_null(request.object_type):
            body['ObjectType'] = request.object_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListSystemConfigs',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSystemConfigsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_system_configs(
        self,
        request: main_models.ListSystemConfigsRequest,
    ) -> main_models.ListSystemConfigsResponse:
        runtime = RuntimeOptions()
        return self.list_system_configs_with_options(request, runtime)

    async def list_system_configs_async(
        self,
        request: main_models.ListSystemConfigsRequest,
    ) -> main_models.ListSystemConfigsResponse:
        runtime = RuntimeOptions()
        return await self.list_system_configs_with_options_async(request, runtime)

    def list_voice_access_profiles_with_options(
        self,
        request: main_models.ListVoiceAccessProfilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVoiceAccessProfilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListVoiceAccessProfiles',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVoiceAccessProfilesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_voice_access_profiles_with_options_async(
        self,
        request: main_models.ListVoiceAccessProfilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVoiceAccessProfilesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.page_number):
            body['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListVoiceAccessProfiles',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVoiceAccessProfilesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_voice_access_profiles(
        self,
        request: main_models.ListVoiceAccessProfilesRequest,
    ) -> main_models.ListVoiceAccessProfilesResponse:
        runtime = RuntimeOptions()
        return self.list_voice_access_profiles_with_options(request, runtime)

    async def list_voice_access_profiles_async(
        self,
        request: main_models.ListVoiceAccessProfilesRequest,
    ) -> main_models.ListVoiceAccessProfilesResponse:
        runtime = RuntimeOptions()
        return await self.list_voice_access_profiles_with_options_async(request, runtime)

    def make_pilot_call_with_options(
        self,
        request: main_models.MakePilotCallRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MakePilotCallResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.call_variables):
            query['CallVariables'] = request.call_variables
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.number):
            query['Number'] = request.number
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.verification_code):
            query['VerificationCode'] = request.verification_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MakePilotCall',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MakePilotCallResponse(),
            self.call_api(params, req, runtime)
        )

    async def make_pilot_call_with_options_async(
        self,
        request: main_models.MakePilotCallRequest,
        runtime: RuntimeOptions,
    ) -> main_models.MakePilotCallResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.call_variables):
            query['CallVariables'] = request.call_variables
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        if not DaraCore.is_null(request.draft_version):
            query['DraftVersion'] = request.draft_version
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.number):
            query['Number'] = request.number
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.tags):
            query['Tags'] = request.tags
        if not DaraCore.is_null(request.verification_code):
            query['VerificationCode'] = request.verification_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MakePilotCall',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MakePilotCallResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def make_pilot_call(
        self,
        request: main_models.MakePilotCallRequest,
    ) -> main_models.MakePilotCallResponse:
        runtime = RuntimeOptions()
        return self.make_pilot_call_with_options(request, runtime)

    async def make_pilot_call_async(
        self,
        request: main_models.MakePilotCallRequest,
    ) -> main_models.MakePilotCallResponse:
        runtime = RuntimeOptions()
        return await self.make_pilot_call_with_options_async(request, runtime)

    def pause_campaign_with_options(
        self,
        request: main_models.PauseCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PauseCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PauseCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PauseCampaignResponse(),
            self.call_api(params, req, runtime)
        )

    async def pause_campaign_with_options_async(
        self,
        request: main_models.PauseCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PauseCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PauseCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PauseCampaignResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def pause_campaign(
        self,
        request: main_models.PauseCampaignRequest,
    ) -> main_models.PauseCampaignResponse:
        runtime = RuntimeOptions()
        return self.pause_campaign_with_options(request, runtime)

    async def pause_campaign_async(
        self,
        request: main_models.PauseCampaignRequest,
    ) -> main_models.PauseCampaignResponse:
        runtime = RuntimeOptions()
        return await self.pause_campaign_with_options_async(request, runtime)

    def publish_script_with_options(
        self,
        request: main_models.PublishScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PublishScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PublishScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PublishScriptResponse(),
            self.call_api(params, req, runtime)
        )

    async def publish_script_with_options_async(
        self,
        request: main_models.PublishScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PublishScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PublishScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PublishScriptResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def publish_script(
        self,
        request: main_models.PublishScriptRequest,
    ) -> main_models.PublishScriptResponse:
        runtime = RuntimeOptions()
        return self.publish_script_with_options(request, runtime)

    async def publish_script_async(
        self,
        request: main_models.PublishScriptRequest,
    ) -> main_models.PublishScriptResponse:
        runtime = RuntimeOptions()
        return await self.publish_script_with_options_async(request, runtime)

    def resume_campaign_with_options(
        self,
        request: main_models.ResumeCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResumeCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResumeCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResumeCampaignResponse(),
            self.call_api(params, req, runtime)
        )

    async def resume_campaign_with_options_async(
        self,
        request: main_models.ResumeCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ResumeCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ResumeCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResumeCampaignResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def resume_campaign(
        self,
        request: main_models.ResumeCampaignRequest,
    ) -> main_models.ResumeCampaignResponse:
        runtime = RuntimeOptions()
        return self.resume_campaign_with_options(request, runtime)

    async def resume_campaign_async(
        self,
        request: main_models.ResumeCampaignRequest,
    ) -> main_models.ResumeCampaignResponse:
        runtime = RuntimeOptions()
        return await self.resume_campaign_with_options_async(request, runtime)

    def submit_campaign_with_options(
        self,
        request: main_models.SubmitCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitCampaignResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_campaign_with_options_async(
        self,
        request: main_models.SubmitCampaignRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitCampaignResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.campaign_id):
            query['CampaignId'] = request.campaign_id
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitCampaign',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitCampaignResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_campaign(
        self,
        request: main_models.SubmitCampaignRequest,
    ) -> main_models.SubmitCampaignResponse:
        runtime = RuntimeOptions()
        return self.submit_campaign_with_options(request, runtime)

    async def submit_campaign_async(
        self,
        request: main_models.SubmitCampaignRequest,
    ) -> main_models.SubmitCampaignResponse:
        runtime = RuntimeOptions()
        return await self.submit_campaign_with_options_async(request, runtime)

    def trial_dialogue_with_sse(
        self,
        request: main_models.TrialDialogueRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.TrialDialogueResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TrialDialogue',
            version = '2025-11-11',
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
                    main_models.TrialDialogueResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def trial_dialogue_with_sse_async(
        self,
        request: main_models.TrialDialogueRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.TrialDialogueResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TrialDialogue',
            version = '2025-11-11',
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
                    main_models.TrialDialogueResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def trial_dialogue_with_options(
        self,
        request: main_models.TrialDialogueRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TrialDialogueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TrialDialogue',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TrialDialogueResponse(),
            self.call_api(params, req, runtime)
        )

    async def trial_dialogue_with_options_async(
        self,
        request: main_models.TrialDialogueRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TrialDialogueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.extras):
            query['Extras'] = request.extras
        if not DaraCore.is_null(request.instance_id):
            query['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.script_id):
            query['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.utterance):
            query['Utterance'] = request.utterance
        if not DaraCore.is_null(request.visitor_token):
            query['VisitorToken'] = request.visitor_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TrialDialogue',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TrialDialogueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def trial_dialogue(
        self,
        request: main_models.TrialDialogueRequest,
    ) -> main_models.TrialDialogueResponse:
        runtime = RuntimeOptions()
        return self.trial_dialogue_with_options(request, runtime)

    async def trial_dialogue_async(
        self,
        request: main_models.TrialDialogueRequest,
    ) -> main_models.TrialDialogueResponse:
        runtime = RuntimeOptions()
        return await self.trial_dialogue_with_options_async(request, runtime)

    def update_clone_voice_with_options(
        self,
        request: main_models.UpdateCloneVoiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCloneVoiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.clone_voice_id):
            body['CloneVoiceId'] = request.clone_voice_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCloneVoice',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCloneVoiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_clone_voice_with_options_async(
        self,
        request: main_models.UpdateCloneVoiceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCloneVoiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.clone_voice_id):
            body['CloneVoiceId'] = request.clone_voice_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCloneVoice',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCloneVoiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_clone_voice(
        self,
        request: main_models.UpdateCloneVoiceRequest,
    ) -> main_models.UpdateCloneVoiceResponse:
        runtime = RuntimeOptions()
        return self.update_clone_voice_with_options(request, runtime)

    async def update_clone_voice_async(
        self,
        request: main_models.UpdateCloneVoiceRequest,
    ) -> main_models.UpdateCloneVoiceResponse:
        runtime = RuntimeOptions()
        return await self.update_clone_voice_with_options_async(request, runtime)

    def update_flash_sms_access_profile_with_options(
        self,
        tmp_req: main_models.UpdateFlashSmsAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateFlashSmsAccessProfileResponse:
        tmp_req.validate()
        request = main_models.UpdateFlashSmsAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.access_profile):
            request.access_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.access_profile, 'AccessProfile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_shrink):
            body['AccessProfile'] = request.access_profile_shrink
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.provider_id):
            body['ProviderId'] = request.provider_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateFlashSmsAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateFlashSmsAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_flash_sms_access_profile_with_options_async(
        self,
        tmp_req: main_models.UpdateFlashSmsAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateFlashSmsAccessProfileResponse:
        tmp_req.validate()
        request = main_models.UpdateFlashSmsAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.access_profile):
            request.access_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.access_profile, 'AccessProfile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_shrink):
            body['AccessProfile'] = request.access_profile_shrink
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.provider_id):
            body['ProviderId'] = request.provider_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateFlashSmsAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateFlashSmsAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_flash_sms_access_profile(
        self,
        request: main_models.UpdateFlashSmsAccessProfileRequest,
    ) -> main_models.UpdateFlashSmsAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.update_flash_sms_access_profile_with_options(request, runtime)

    async def update_flash_sms_access_profile_async(
        self,
        request: main_models.UpdateFlashSmsAccessProfileRequest,
    ) -> main_models.UpdateFlashSmsAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.update_flash_sms_access_profile_with_options_async(request, runtime)

    def update_instance_with_options(
        self,
        request: main_models.UpdateInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.concurrency):
            body['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_instance_with_options_async(
        self,
        request: main_models.UpdateInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateInstanceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.concurrency):
            body['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_instance(
        self,
        request: main_models.UpdateInstanceRequest,
    ) -> main_models.UpdateInstanceResponse:
        runtime = RuntimeOptions()
        return self.update_instance_with_options(request, runtime)

    async def update_instance_async(
        self,
        request: main_models.UpdateInstanceRequest,
    ) -> main_models.UpdateInstanceResponse:
        runtime = RuntimeOptions()
        return await self.update_instance_with_options_async(request, runtime)

    def update_instance_bindings_of_number_with_options(
        self,
        tmp_req: main_models.UpdateInstanceBindingsOfNumberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateInstanceBindingsOfNumberResponse:
        tmp_req.validate()
        request = main_models.UpdateInstanceBindingsOfNumberShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.instance_ids):
            request.instance_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.instance_ids, 'InstanceIds', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_ids_shrink):
            body['InstanceIds'] = request.instance_ids_shrink
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateInstanceBindingsOfNumber',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateInstanceBindingsOfNumberResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_instance_bindings_of_number_with_options_async(
        self,
        tmp_req: main_models.UpdateInstanceBindingsOfNumberRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateInstanceBindingsOfNumberResponse:
        tmp_req.validate()
        request = main_models.UpdateInstanceBindingsOfNumberShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.instance_ids):
            request.instance_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.instance_ids, 'InstanceIds', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_ids_shrink):
            body['InstanceIds'] = request.instance_ids_shrink
        if not DaraCore.is_null(request.number):
            body['Number'] = request.number
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateInstanceBindingsOfNumber',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateInstanceBindingsOfNumberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_instance_bindings_of_number(
        self,
        request: main_models.UpdateInstanceBindingsOfNumberRequest,
    ) -> main_models.UpdateInstanceBindingsOfNumberResponse:
        runtime = RuntimeOptions()
        return self.update_instance_bindings_of_number_with_options(request, runtime)

    async def update_instance_bindings_of_number_async(
        self,
        request: main_models.UpdateInstanceBindingsOfNumberRequest,
    ) -> main_models.UpdateInstanceBindingsOfNumberResponse:
        runtime = RuntimeOptions()
        return await self.update_instance_bindings_of_number_with_options_async(request, runtime)

    def update_llm_access_profile_with_options(
        self,
        tmp_req: main_models.UpdateLlmAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateLlmAccessProfileResponse:
        tmp_req.validate()
        request = main_models.UpdateLlmAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateLlmAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateLlmAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_llm_access_profile_with_options_async(
        self,
        tmp_req: main_models.UpdateLlmAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateLlmAccessProfileResponse:
        tmp_req.validate()
        request = main_models.UpdateLlmAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateLlmAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateLlmAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_llm_access_profile(
        self,
        request: main_models.UpdateLlmAccessProfileRequest,
    ) -> main_models.UpdateLlmAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.update_llm_access_profile_with_options(request, runtime)

    async def update_llm_access_profile_async(
        self,
        request: main_models.UpdateLlmAccessProfileRequest,
    ) -> main_models.UpdateLlmAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.update_llm_access_profile_with_options_async(request, runtime)

    def update_number_bindings_of_instance_with_options(
        self,
        tmp_req: main_models.UpdateNumberBindingsOfInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNumberBindingsOfInstanceResponse:
        tmp_req.validate()
        request = main_models.UpdateNumberBindingsOfInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.numbers):
            request.numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.numbers, 'Numbers', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.numbers_shrink):
            body['Numbers'] = request.numbers_shrink
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNumberBindingsOfInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNumberBindingsOfInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_number_bindings_of_instance_with_options_async(
        self,
        tmp_req: main_models.UpdateNumberBindingsOfInstanceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateNumberBindingsOfInstanceResponse:
        tmp_req.validate()
        request = main_models.UpdateNumberBindingsOfInstanceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.numbers):
            request.numbers_shrink = Utils.array_to_string_with_specified_style(tmp_req.numbers, 'Numbers', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.numbers_shrink):
            body['Numbers'] = request.numbers_shrink
        if not DaraCore.is_null(request.tenant_id):
            body['TenantId'] = request.tenant_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateNumberBindingsOfInstance',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateNumberBindingsOfInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_number_bindings_of_instance(
        self,
        request: main_models.UpdateNumberBindingsOfInstanceRequest,
    ) -> main_models.UpdateNumberBindingsOfInstanceResponse:
        runtime = RuntimeOptions()
        return self.update_number_bindings_of_instance_with_options(request, runtime)

    async def update_number_bindings_of_instance_async(
        self,
        request: main_models.UpdateNumberBindingsOfInstanceRequest,
    ) -> main_models.UpdateNumberBindingsOfInstanceResponse:
        runtime = RuntimeOptions()
        return await self.update_number_bindings_of_instance_with_options_async(request, runtime)

    def update_script_with_options(
        self,
        request: main_models.UpdateScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateScriptResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_script_with_options_async(
        self,
        request: main_models.UpdateScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateScriptResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateScript',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateScriptResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_script(
        self,
        request: main_models.UpdateScriptRequest,
    ) -> main_models.UpdateScriptResponse:
        runtime = RuntimeOptions()
        return self.update_script_with_options(request, runtime)

    async def update_script_async(
        self,
        request: main_models.UpdateScriptRequest,
    ) -> main_models.UpdateScriptResponse:
        runtime = RuntimeOptions()
        return await self.update_script_with_options_async(request, runtime)

    def update_script_version_with_options(
        self,
        tmp_req: main_models.UpdateScriptVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateScriptVersionResponse:
        tmp_req.validate()
        request = main_models.UpdateScriptVersionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.interaction_config):
            request.interaction_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.interaction_config, 'InteractionConfig', 'json')
        if not DaraCore.is_null(tmp_req.label_configs):
            request.label_configs_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_configs, 'LabelConfigs', 'json')
        if not DaraCore.is_null(tmp_req.script_profile):
            request.script_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.script_profile, 'ScriptProfile', 'json')
        if not DaraCore.is_null(tmp_req.synthesizer_config):
            request.synthesizer_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.synthesizer_config, 'SynthesizerConfig', 'json')
        if not DaraCore.is_null(tmp_req.transcriber_config):
            request.transcriber_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.transcriber_config, 'TranscriberConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.interaction_config_shrink):
            body['InteractionConfig'] = request.interaction_config_shrink
        if not DaraCore.is_null(request.label_configs_shrink):
            body['LabelConfigs'] = request.label_configs_shrink
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.script_profile_shrink):
            body['ScriptProfile'] = request.script_profile_shrink
        if not DaraCore.is_null(request.synthesizer_config_shrink):
            body['SynthesizerConfig'] = request.synthesizer_config_shrink
        if not DaraCore.is_null(request.transcriber_config_shrink):
            body['TranscriberConfig'] = request.transcriber_config_shrink
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateScriptVersion',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateScriptVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_script_version_with_options_async(
        self,
        tmp_req: main_models.UpdateScriptVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateScriptVersionResponse:
        tmp_req.validate()
        request = main_models.UpdateScriptVersionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.interaction_config):
            request.interaction_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.interaction_config, 'InteractionConfig', 'json')
        if not DaraCore.is_null(tmp_req.label_configs):
            request.label_configs_shrink = Utils.array_to_string_with_specified_style(tmp_req.label_configs, 'LabelConfigs', 'json')
        if not DaraCore.is_null(tmp_req.script_profile):
            request.script_profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.script_profile, 'ScriptProfile', 'json')
        if not DaraCore.is_null(tmp_req.synthesizer_config):
            request.synthesizer_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.synthesizer_config, 'SynthesizerConfig', 'json')
        if not DaraCore.is_null(tmp_req.transcriber_config):
            request.transcriber_config_shrink = Utils.array_to_string_with_specified_style(tmp_req.transcriber_config, 'TranscriberConfig', 'json')
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.interaction_config_shrink):
            body['InteractionConfig'] = request.interaction_config_shrink
        if not DaraCore.is_null(request.label_configs_shrink):
            body['LabelConfigs'] = request.label_configs_shrink
        if not DaraCore.is_null(request.script_id):
            body['ScriptId'] = request.script_id
        if not DaraCore.is_null(request.script_profile_shrink):
            body['ScriptProfile'] = request.script_profile_shrink
        if not DaraCore.is_null(request.synthesizer_config_shrink):
            body['SynthesizerConfig'] = request.synthesizer_config_shrink
        if not DaraCore.is_null(request.transcriber_config_shrink):
            body['TranscriberConfig'] = request.transcriber_config_shrink
        if not DaraCore.is_null(request.version_id):
            body['VersionId'] = request.version_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateScriptVersion',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateScriptVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_script_version(
        self,
        request: main_models.UpdateScriptVersionRequest,
    ) -> main_models.UpdateScriptVersionResponse:
        runtime = RuntimeOptions()
        return self.update_script_version_with_options(request, runtime)

    async def update_script_version_async(
        self,
        request: main_models.UpdateScriptVersionRequest,
    ) -> main_models.UpdateScriptVersionResponse:
        runtime = RuntimeOptions()
        return await self.update_script_version_with_options_async(request, runtime)

    def update_subscription_with_options(
        self,
        tmp_req: main_models.UpdateSubscriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSubscriptionResponse:
        tmp_req.validate()
        request = main_models.UpdateSubscriptionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.event_subscriptions):
            request.event_subscriptions_shrink = Utils.array_to_string_with_specified_style(tmp_req.event_subscriptions, 'EventSubscriptions', 'json')
        body = {}
        if not DaraCore.is_null(request.endpoint):
            body['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.event_subscriptions_shrink):
            body['EventSubscriptions'] = request.event_subscriptions_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.mq_instance_id):
            body['MqInstanceId'] = request.mq_instance_id
        if not DaraCore.is_null(request.mq_type):
            body['MqType'] = request.mq_type
        if not DaraCore.is_null(request.password):
            body['Password'] = request.password
        if not DaraCore.is_null(request.producer_id):
            body['ProducerId'] = request.producer_id
        if not DaraCore.is_null(request.topic):
            body['Topic'] = request.topic
        if not DaraCore.is_null(request.user_name):
            body['UserName'] = request.user_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSubscription',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSubscriptionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_subscription_with_options_async(
        self,
        tmp_req: main_models.UpdateSubscriptionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSubscriptionResponse:
        tmp_req.validate()
        request = main_models.UpdateSubscriptionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.event_subscriptions):
            request.event_subscriptions_shrink = Utils.array_to_string_with_specified_style(tmp_req.event_subscriptions, 'EventSubscriptions', 'json')
        body = {}
        if not DaraCore.is_null(request.endpoint):
            body['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.event_subscriptions_shrink):
            body['EventSubscriptions'] = request.event_subscriptions_shrink
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.mq_instance_id):
            body['MqInstanceId'] = request.mq_instance_id
        if not DaraCore.is_null(request.mq_type):
            body['MqType'] = request.mq_type
        if not DaraCore.is_null(request.password):
            body['Password'] = request.password
        if not DaraCore.is_null(request.producer_id):
            body['ProducerId'] = request.producer_id
        if not DaraCore.is_null(request.topic):
            body['Topic'] = request.topic
        if not DaraCore.is_null(request.user_name):
            body['UserName'] = request.user_name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSubscription',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSubscriptionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_subscription(
        self,
        request: main_models.UpdateSubscriptionRequest,
    ) -> main_models.UpdateSubscriptionResponse:
        runtime = RuntimeOptions()
        return self.update_subscription_with_options(request, runtime)

    async def update_subscription_async(
        self,
        request: main_models.UpdateSubscriptionRequest,
    ) -> main_models.UpdateSubscriptionResponse:
        runtime = RuntimeOptions()
        return await self.update_subscription_with_options_async(request, runtime)

    def update_system_configs_with_options(
        self,
        tmp_req: main_models.UpdateSystemConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSystemConfigsResponse:
        tmp_req.validate()
        request = main_models.UpdateSystemConfigsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.configs):
            request.configs_shrink = Utils.array_to_string_with_specified_style(tmp_req.configs, 'Configs', 'json')
        body = {}
        if not DaraCore.is_null(request.configs_shrink):
            body['Configs'] = request.configs_shrink
        if not DaraCore.is_null(request.object_id):
            body['ObjectId'] = request.object_id
        if not DaraCore.is_null(request.object_type):
            body['ObjectType'] = request.object_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSystemConfigs',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSystemConfigsResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_system_configs_with_options_async(
        self,
        tmp_req: main_models.UpdateSystemConfigsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSystemConfigsResponse:
        tmp_req.validate()
        request = main_models.UpdateSystemConfigsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.configs):
            request.configs_shrink = Utils.array_to_string_with_specified_style(tmp_req.configs, 'Configs', 'json')
        body = {}
        if not DaraCore.is_null(request.configs_shrink):
            body['Configs'] = request.configs_shrink
        if not DaraCore.is_null(request.object_id):
            body['ObjectId'] = request.object_id
        if not DaraCore.is_null(request.object_type):
            body['ObjectType'] = request.object_type
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSystemConfigs',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSystemConfigsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_system_configs(
        self,
        request: main_models.UpdateSystemConfigsRequest,
    ) -> main_models.UpdateSystemConfigsResponse:
        runtime = RuntimeOptions()
        return self.update_system_configs_with_options(request, runtime)

    async def update_system_configs_async(
        self,
        request: main_models.UpdateSystemConfigsRequest,
    ) -> main_models.UpdateSystemConfigsResponse:
        runtime = RuntimeOptions()
        return await self.update_system_configs_with_options_async(request, runtime)

    def update_voice_access_profile_with_options(
        self,
        tmp_req: main_models.UpdateVoiceAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateVoiceAccessProfileResponse:
        tmp_req.validate()
        request = main_models.UpdateVoiceAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.nls_engine):
            body['NlsEngine'] = request.nls_engine
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateVoiceAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateVoiceAccessProfileResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_voice_access_profile_with_options_async(
        self,
        tmp_req: main_models.UpdateVoiceAccessProfileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateVoiceAccessProfileResponse:
        tmp_req.validate()
        request = main_models.UpdateVoiceAccessProfileShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.profile):
            request.profile_shrink = Utils.array_to_string_with_specified_style(tmp_req.profile, 'Profile', 'json')
        body = {}
        if not DaraCore.is_null(request.access_profile_id):
            body['AccessProfileId'] = request.access_profile_id
        if not DaraCore.is_null(request.instance_id):
            body['InstanceId'] = request.instance_id
        if not DaraCore.is_null(request.nls_engine):
            body['NlsEngine'] = request.nls_engine
        if not DaraCore.is_null(request.profile_shrink):
            body['Profile'] = request.profile_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateVoiceAccessProfile',
            version = '2025-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateVoiceAccessProfileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_voice_access_profile(
        self,
        request: main_models.UpdateVoiceAccessProfileRequest,
    ) -> main_models.UpdateVoiceAccessProfileResponse:
        runtime = RuntimeOptions()
        return self.update_voice_access_profile_with_options(request, runtime)

    async def update_voice_access_profile_async(
        self,
        request: main_models.UpdateVoiceAccessProfileRequest,
    ) -> main_models.UpdateVoiceAccessProfileResponse:
        runtime = RuntimeOptions()
        return await self.update_voice_access_profile_with_options_async(request, runtime)
