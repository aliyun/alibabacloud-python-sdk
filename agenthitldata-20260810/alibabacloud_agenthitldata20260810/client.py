# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import builtins as _builtins
import importlib as _importlib

from typing import Dict

from alibabacloud_agenthitldata20260810 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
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
        self._product_id = 'AgentHITLData'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = ''
        self.check_config(config)
        self._endpoint = self.get_endpoint('agenthitldata', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)
        if _builtins.getattr(self, '_attribute_map', None) is not None:
            if self._attribute_map.key is None:
                self._attribute_map.key = {}
            self._attribute_map.key['productVersion'] = _get_product_version("alibabacloud_agenthitldata20260810")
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

    def get_approval_with_options(
        self,
        request: main_models.GetApprovalRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetApprovalResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.approval_req_id):
            query['ApprovalReqId'] = request.approval_req_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetApproval',
            version = '2026-08-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetApprovalResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_approval_with_options_async(
        self,
        request: main_models.GetApprovalRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetApprovalResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.approval_req_id):
            query['ApprovalReqId'] = request.approval_req_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetApproval',
            version = '2026-08-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetApprovalResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_approval(
        self,
        request: main_models.GetApprovalRequest,
    ) -> main_models.GetApprovalResponse:
        runtime = RuntimeOptions()
        return self.get_approval_with_options(request, runtime)

    async def get_approval_async(
        self,
        request: main_models.GetApprovalRequest,
    ) -> main_models.GetApprovalResponse:
        runtime = RuntimeOptions()
        return await self.get_approval_with_options_async(request, runtime)

    def list_approvals_with_options(
        self,
        request: main_models.ListApprovalsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListApprovalsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.status_filter):
            query['StatusFilter'] = request.status_filter
        if not DaraCore.is_null(request.view_type):
            query['ViewType'] = request.view_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApprovals',
            version = '2026-08-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListApprovalsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_approvals_with_options_async(
        self,
        request: main_models.ListApprovalsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListApprovalsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.status_filter):
            query['StatusFilter'] = request.status_filter
        if not DaraCore.is_null(request.view_type):
            query['ViewType'] = request.view_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApprovals',
            version = '2026-08-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListApprovalsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_approvals(
        self,
        request: main_models.ListApprovalsRequest,
    ) -> main_models.ListApprovalsResponse:
        runtime = RuntimeOptions()
        return self.list_approvals_with_options(request, runtime)

    async def list_approvals_async(
        self,
        request: main_models.ListApprovalsRequest,
    ) -> main_models.ListApprovalsResponse:
        runtime = RuntimeOptions()
        return await self.list_approvals_with_options_async(request, runtime)

    def process_approval_with_options(
        self,
        request: main_models.ProcessApprovalRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ProcessApprovalResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.approval_req_id):
            query['ApprovalReqId'] = request.approval_req_id
        if not DaraCore.is_null(request.decision):
            query['Decision'] = request.decision
        if not DaraCore.is_null(request.post_approval_execution_mode):
            query['PostApprovalExecutionMode'] = request.post_approval_execution_mode
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ProcessApproval',
            version = '2026-08-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ProcessApprovalResponse(),
            self.call_api(params, req, runtime)
        )

    async def process_approval_with_options_async(
        self,
        request: main_models.ProcessApprovalRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ProcessApprovalResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.approval_req_id):
            query['ApprovalReqId'] = request.approval_req_id
        if not DaraCore.is_null(request.decision):
            query['Decision'] = request.decision
        if not DaraCore.is_null(request.post_approval_execution_mode):
            query['PostApprovalExecutionMode'] = request.post_approval_execution_mode
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ProcessApproval',
            version = '2026-08-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ProcessApprovalResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def process_approval(
        self,
        request: main_models.ProcessApprovalRequest,
    ) -> main_models.ProcessApprovalResponse:
        runtime = RuntimeOptions()
        return self.process_approval_with_options(request, runtime)

    async def process_approval_async(
        self,
        request: main_models.ProcessApprovalRequest,
    ) -> main_models.ProcessApprovalResponse:
        runtime = RuntimeOptions()
        return await self.process_approval_with_options_async(request, runtime)
