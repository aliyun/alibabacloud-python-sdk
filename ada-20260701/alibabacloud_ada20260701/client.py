# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import builtins as _builtins
import importlib as _importlib
import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_ada20260701 import models as main_models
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
        self._product_id = 'Ada'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('ada', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)
        if _builtins.getattr(self, '_attribute_map', None) is not None:
            if self._attribute_map.key is None:
                self._attribute_map.key = {}
            self._attribute_map.key['productVersion'] = _get_product_version("alibabacloud_ada20260701")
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

    def batch_save_data_permission_customer_identities_with_options(
        self,
        tmp_req: main_models.BatchSaveDataPermissionCustomerIdentitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchSaveDataPermissionCustomerIdentitiesResponse:
        tmp_req.validate()
        request = main_models.BatchSaveDataPermissionCustomerIdentitiesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bindings):
            request.bindings_shrink = Utils.array_to_string_with_specified_style(tmp_req.bindings, 'Bindings', 'json')
        body = {}
        if not DaraCore.is_null(request.bindings_shrink):
            body['Bindings'] = request.bindings_shrink
        if not DaraCore.is_null(request.connector_id):
            body['ConnectorId'] = request.connector_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.user_source_id):
            body['UserSourceId'] = request.user_source_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BatchSaveDataPermissionCustomerIdentities',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchSaveDataPermissionCustomerIdentitiesResponse(),
            self.call_api(params, req, runtime)
        )

    async def batch_save_data_permission_customer_identities_with_options_async(
        self,
        tmp_req: main_models.BatchSaveDataPermissionCustomerIdentitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchSaveDataPermissionCustomerIdentitiesResponse:
        tmp_req.validate()
        request = main_models.BatchSaveDataPermissionCustomerIdentitiesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bindings):
            request.bindings_shrink = Utils.array_to_string_with_specified_style(tmp_req.bindings, 'Bindings', 'json')
        body = {}
        if not DaraCore.is_null(request.bindings_shrink):
            body['Bindings'] = request.bindings_shrink
        if not DaraCore.is_null(request.connector_id):
            body['ConnectorId'] = request.connector_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.user_source_id):
            body['UserSourceId'] = request.user_source_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'BatchSaveDataPermissionCustomerIdentities',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchSaveDataPermissionCustomerIdentitiesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def batch_save_data_permission_customer_identities(
        self,
        request: main_models.BatchSaveDataPermissionCustomerIdentitiesRequest,
    ) -> main_models.BatchSaveDataPermissionCustomerIdentitiesResponse:
        runtime = RuntimeOptions()
        return self.batch_save_data_permission_customer_identities_with_options(request, runtime)

    async def batch_save_data_permission_customer_identities_async(
        self,
        request: main_models.BatchSaveDataPermissionCustomerIdentitiesRequest,
    ) -> main_models.BatchSaveDataPermissionCustomerIdentitiesResponse:
        runtime = RuntimeOptions()
        return await self.batch_save_data_permission_customer_identities_with_options_async(request, runtime)

    def cancel_agent_session_with_options(
        self,
        tmp_req: main_models.CancelAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelAgentSessionResponse:
        tmp_req.validate()
        request = main_models.CancelAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_agent_session_with_options_async(
        self,
        tmp_req: main_models.CancelAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelAgentSessionResponse:
        tmp_req.validate()
        request = main_models.CancelAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_agent_session(
        self,
        request: main_models.CancelAgentSessionRequest,
    ) -> main_models.CancelAgentSessionResponse:
        runtime = RuntimeOptions()
        return self.cancel_agent_session_with_options(request, runtime)

    async def cancel_agent_session_async(
        self,
        request: main_models.CancelAgentSessionRequest,
    ) -> main_models.CancelAgentSessionResponse:
        runtime = RuntimeOptions()
        return await self.cancel_agent_session_with_options_async(request, runtime)

    def cancel_dashboard_execution_with_options(
        self,
        request: main_models.CancelDashboardExecutionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelDashboardExecutionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.execution_id):
            body['ExecutionId'] = request.execution_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelDashboardExecution',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelDashboardExecutionResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_dashboard_execution_with_options_async(
        self,
        request: main_models.CancelDashboardExecutionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelDashboardExecutionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.execution_id):
            body['ExecutionId'] = request.execution_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelDashboardExecution',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelDashboardExecutionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_dashboard_execution(
        self,
        request: main_models.CancelDashboardExecutionRequest,
    ) -> main_models.CancelDashboardExecutionResponse:
        runtime = RuntimeOptions()
        return self.cancel_dashboard_execution_with_options(request, runtime)

    async def cancel_dashboard_execution_async(
        self,
        request: main_models.CancelDashboardExecutionRequest,
    ) -> main_models.CancelDashboardExecutionResponse:
        runtime = RuntimeOptions()
        return await self.cancel_dashboard_execution_with_options_async(request, runtime)

    def cancel_embodied_operator_task_with_options(
        self,
        request: main_models.CancelEmbodiedOperatorTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelEmbodiedOperatorTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelEmbodiedOperatorTask',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelEmbodiedOperatorTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_embodied_operator_task_with_options_async(
        self,
        request: main_models.CancelEmbodiedOperatorTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelEmbodiedOperatorTaskResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.task_id):
            body['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CancelEmbodiedOperatorTask',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelEmbodiedOperatorTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_embodied_operator_task(
        self,
        request: main_models.CancelEmbodiedOperatorTaskRequest,
    ) -> main_models.CancelEmbodiedOperatorTaskResponse:
        runtime = RuntimeOptions()
        return self.cancel_embodied_operator_task_with_options(request, runtime)

    async def cancel_embodied_operator_task_async(
        self,
        request: main_models.CancelEmbodiedOperatorTaskRequest,
    ) -> main_models.CancelEmbodiedOperatorTaskResponse:
        runtime = RuntimeOptions()
        return await self.cancel_embodied_operator_task_with_options_async(request, runtime)

    def create_agent_with_options(
        self,
        request: main_models.CreateAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.knowledge_bases):
            body['KnowledgeBases'] = request.knowledge_bases
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.skills):
            body['Skills'] = request.skills
        if not DaraCore.is_null(request.system_prompt):
            body['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools):
            body['Tools'] = request.tools
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_agent_with_options_async(
        self,
        request: main_models.CreateAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.knowledge_bases):
            body['KnowledgeBases'] = request.knowledge_bases
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.skills):
            body['Skills'] = request.skills
        if not DaraCore.is_null(request.system_prompt):
            body['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools):
            body['Tools'] = request.tools
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_agent(
        self,
        request: main_models.CreateAgentRequest,
    ) -> main_models.CreateAgentResponse:
        runtime = RuntimeOptions()
        return self.create_agent_with_options(request, runtime)

    async def create_agent_async(
        self,
        request: main_models.CreateAgentRequest,
    ) -> main_models.CreateAgentResponse:
        runtime = RuntimeOptions()
        return await self.create_agent_with_options_async(request, runtime)

    def create_agent_session_with_options(
        self,
        tmp_req: main_models.CreateAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentSessionResponse:
        tmp_req.validate()
        request = main_models.CreateAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_agent_session_with_options_async(
        self,
        tmp_req: main_models.CreateAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAgentSessionResponse:
        tmp_req.validate()
        request = main_models.CreateAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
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
        return self.create_agent_session_with_options(request, runtime)

    async def create_agent_session_async(
        self,
        request: main_models.CreateAgentSessionRequest,
    ) -> main_models.CreateAgentSessionResponse:
        runtime = RuntimeOptions()
        return await self.create_agent_session_with_options_async(request, runtime)

    def create_dashboard_with_options(
        self,
        request: main_models.CreateDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.commit_message):
            body['CommitMessage'] = request.commit_message
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.filter_values):
            body['FilterValues'] = request.filter_values
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.source):
            body['Source'] = request.source
        if not DaraCore.is_null(request.source_upload_id):
            body['SourceUploadId'] = request.source_upload_id
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDashboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_dashboard_with_options_async(
        self,
        request: main_models.CreateDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.commit_message):
            body['CommitMessage'] = request.commit_message
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.filter_values):
            body['FilterValues'] = request.filter_values
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.source):
            body['Source'] = request.source
        if not DaraCore.is_null(request.source_upload_id):
            body['SourceUploadId'] = request.source_upload_id
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDashboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_dashboard(
        self,
        request: main_models.CreateDashboardRequest,
    ) -> main_models.CreateDashboardResponse:
        runtime = RuntimeOptions()
        return self.create_dashboard_with_options(request, runtime)

    async def create_dashboard_async(
        self,
        request: main_models.CreateDashboardRequest,
    ) -> main_models.CreateDashboardResponse:
        runtime = RuntimeOptions()
        return await self.create_dashboard_with_options_async(request, runtime)

    def create_dashboard_source_upload_with_options(
        self,
        request: main_models.CreateDashboardSourceUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDashboardSourceUploadResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.endpoint):
            body['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.purpose):
            body['Purpose'] = request.purpose
        if not DaraCore.is_null(request.size_bytes):
            body['SizeBytes'] = request.size_bytes
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDashboardSourceUpload',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDashboardSourceUploadResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_dashboard_source_upload_with_options_async(
        self,
        request: main_models.CreateDashboardSourceUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateDashboardSourceUploadResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.endpoint):
            body['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.purpose):
            body['Purpose'] = request.purpose
        if not DaraCore.is_null(request.size_bytes):
            body['SizeBytes'] = request.size_bytes
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateDashboardSourceUpload',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateDashboardSourceUploadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_dashboard_source_upload(
        self,
        request: main_models.CreateDashboardSourceUploadRequest,
    ) -> main_models.CreateDashboardSourceUploadResponse:
        runtime = RuntimeOptions()
        return self.create_dashboard_source_upload_with_options(request, runtime)

    async def create_dashboard_source_upload_async(
        self,
        request: main_models.CreateDashboardSourceUploadRequest,
    ) -> main_models.CreateDashboardSourceUploadResponse:
        runtime = RuntimeOptions()
        return await self.create_dashboard_source_upload_with_options_async(request, runtime)

    def create_skill_with_options(
        self,
        request: main_models.CreateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSkillResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.metadata):
            body['Metadata'] = request.metadata
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_skill_with_options_async(
        self,
        request: main_models.CreateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSkillResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.metadata):
            body['Metadata'] = request.metadata
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_skill(
        self,
        request: main_models.CreateSkillRequest,
    ) -> main_models.CreateSkillResponse:
        runtime = RuntimeOptions()
        return self.create_skill_with_options(request, runtime)

    async def create_skill_async(
        self,
        request: main_models.CreateSkillRequest,
    ) -> main_models.CreateSkillResponse:
        runtime = RuntimeOptions()
        return await self.create_skill_with_options_async(request, runtime)

    def create_transit_upload_policy_with_options(
        self,
        request: main_models.CreateTransitUploadPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateTransitUploadPolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.expire_ms):
            body['ExpireMs'] = request.expire_ms
        if not DaraCore.is_null(request.file_show_name):
            body['FileShowName'] = request.file_show_name
        if not DaraCore.is_null(request.network):
            body['Network'] = request.network
        if not DaraCore.is_null(request.path_prefix):
            body['PathPrefix'] = request.path_prefix
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTransitUploadPolicy',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTransitUploadPolicyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_transit_upload_policy_with_options_async(
        self,
        request: main_models.CreateTransitUploadPolicyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateTransitUploadPolicyResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.expire_ms):
            body['ExpireMs'] = request.expire_ms
        if not DaraCore.is_null(request.file_show_name):
            body['FileShowName'] = request.file_show_name
        if not DaraCore.is_null(request.network):
            body['Network'] = request.network
        if not DaraCore.is_null(request.path_prefix):
            body['PathPrefix'] = request.path_prefix
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTransitUploadPolicy',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTransitUploadPolicyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_transit_upload_policy(
        self,
        request: main_models.CreateTransitUploadPolicyRequest,
    ) -> main_models.CreateTransitUploadPolicyResponse:
        runtime = RuntimeOptions()
        return self.create_transit_upload_policy_with_options(request, runtime)

    async def create_transit_upload_policy_async(
        self,
        request: main_models.CreateTransitUploadPolicyRequest,
    ) -> main_models.CreateTransitUploadPolicyResponse:
        runtime = RuntimeOptions()
        return await self.create_transit_upload_policy_with_options_async(request, runtime)

    def delete_agent_with_options(
        self,
        request: main_models.DeleteAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_agent_with_options_async(
        self,
        request: main_models.DeleteAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_agent(
        self,
        request: main_models.DeleteAgentRequest,
    ) -> main_models.DeleteAgentResponse:
        runtime = RuntimeOptions()
        return self.delete_agent_with_options(request, runtime)

    async def delete_agent_async(
        self,
        request: main_models.DeleteAgentRequest,
    ) -> main_models.DeleteAgentResponse:
        runtime = RuntimeOptions()
        return await self.delete_agent_with_options_async(request, runtime)

    def delete_agent_session_with_options(
        self,
        tmp_req: main_models.DeleteAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentSessionResponse:
        tmp_req.validate()
        request = main_models.DeleteAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_agent_session_with_options_async(
        self,
        tmp_req: main_models.DeleteAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAgentSessionResponse:
        tmp_req.validate()
        request = main_models.DeleteAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_agent_session(
        self,
        request: main_models.DeleteAgentSessionRequest,
    ) -> main_models.DeleteAgentSessionResponse:
        runtime = RuntimeOptions()
        return self.delete_agent_session_with_options(request, runtime)

    async def delete_agent_session_async(
        self,
        request: main_models.DeleteAgentSessionRequest,
    ) -> main_models.DeleteAgentSessionResponse:
        runtime = RuntimeOptions()
        return await self.delete_agent_session_with_options_async(request, runtime)

    def delete_dashboard_with_options(
        self,
        request: main_models.DeleteDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDashboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_dashboard_with_options_async(
        self,
        request: main_models.DeleteDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDashboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_dashboard(
        self,
        request: main_models.DeleteDashboardRequest,
    ) -> main_models.DeleteDashboardResponse:
        runtime = RuntimeOptions()
        return self.delete_dashboard_with_options(request, runtime)

    async def delete_dashboard_async(
        self,
        request: main_models.DeleteDashboardRequest,
    ) -> main_models.DeleteDashboardResponse:
        runtime = RuntimeOptions()
        return await self.delete_dashboard_with_options_async(request, runtime)

    def delete_data_permission_granularity_rows_with_options(
        self,
        tmp_req: main_models.DeleteDataPermissionGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDataPermissionGranularityRowsResponse:
        tmp_req.validate()
        request = main_models.DeleteDataPermissionGranularityRowsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.customer_user_ids):
            request.customer_user_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.customer_user_ids, 'CustomerUserIds', 'json')
        if not DaraCore.is_null(tmp_req.rows):
            request.rows_shrink = Utils.array_to_string_with_specified_style(tmp_req.rows, 'Rows', 'json')
        body = {}
        if not DaraCore.is_null(request.customer_user_ids_shrink):
            body['CustomerUserIds'] = request.customer_user_ids_shrink
        if not DaraCore.is_null(request.granularity_id):
            body['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.rows_shrink):
            body['Rows'] = request.rows_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDataPermissionGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDataPermissionGranularityRowsResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_data_permission_granularity_rows_with_options_async(
        self,
        tmp_req: main_models.DeleteDataPermissionGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteDataPermissionGranularityRowsResponse:
        tmp_req.validate()
        request = main_models.DeleteDataPermissionGranularityRowsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.customer_user_ids):
            request.customer_user_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.customer_user_ids, 'CustomerUserIds', 'json')
        if not DaraCore.is_null(tmp_req.rows):
            request.rows_shrink = Utils.array_to_string_with_specified_style(tmp_req.rows, 'Rows', 'json')
        body = {}
        if not DaraCore.is_null(request.customer_user_ids_shrink):
            body['CustomerUserIds'] = request.customer_user_ids_shrink
        if not DaraCore.is_null(request.granularity_id):
            body['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.rows_shrink):
            body['Rows'] = request.rows_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'DeleteDataPermissionGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteDataPermissionGranularityRowsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_data_permission_granularity_rows(
        self,
        request: main_models.DeleteDataPermissionGranularityRowsRequest,
    ) -> main_models.DeleteDataPermissionGranularityRowsResponse:
        runtime = RuntimeOptions()
        return self.delete_data_permission_granularity_rows_with_options(request, runtime)

    async def delete_data_permission_granularity_rows_async(
        self,
        request: main_models.DeleteDataPermissionGranularityRowsRequest,
    ) -> main_models.DeleteDataPermissionGranularityRowsResponse:
        runtime = RuntimeOptions()
        return await self.delete_data_permission_granularity_rows_with_options_async(request, runtime)

    def delete_skill_with_options(
        self,
        request: main_models.DeleteSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_skill_with_options_async(
        self,
        request: main_models.DeleteSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_skill(
        self,
        request: main_models.DeleteSkillRequest,
    ) -> main_models.DeleteSkillResponse:
        runtime = RuntimeOptions()
        return self.delete_skill_with_options(request, runtime)

    async def delete_skill_async(
        self,
        request: main_models.DeleteSkillRequest,
    ) -> main_models.DeleteSkillResponse:
        runtime = RuntimeOptions()
        return await self.delete_skill_with_options_async(request, runtime)

    def execute_dashboard_queries_with_options(
        self,
        tmp_req: main_models.ExecuteDashboardQueriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteDashboardQueriesResponse:
        tmp_req.validate()
        request = main_models.ExecuteDashboardQueriesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query_ids):
            request.query_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.query_ids, 'QueryIds', 'json')
        body = {}
        if not DaraCore.is_null(request.auto_pin):
            body['AutoPin'] = request.auto_pin
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.filter_values):
            body['FilterValues'] = request.filter_values
        if not DaraCore.is_null(request.query_ids_shrink):
            body['QueryIds'] = request.query_ids_shrink
        if not DaraCore.is_null(request.reuse_succeeded_results):
            body['ReuseSucceededResults'] = request.reuse_succeeded_results
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteDashboardQueries',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteDashboardQueriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def execute_dashboard_queries_with_options_async(
        self,
        tmp_req: main_models.ExecuteDashboardQueriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteDashboardQueriesResponse:
        tmp_req.validate()
        request = main_models.ExecuteDashboardQueriesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query_ids):
            request.query_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.query_ids, 'QueryIds', 'json')
        body = {}
        if not DaraCore.is_null(request.auto_pin):
            body['AutoPin'] = request.auto_pin
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.filter_values):
            body['FilterValues'] = request.filter_values
        if not DaraCore.is_null(request.query_ids_shrink):
            body['QueryIds'] = request.query_ids_shrink
        if not DaraCore.is_null(request.reuse_succeeded_results):
            body['ReuseSucceededResults'] = request.reuse_succeeded_results
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteDashboardQueries',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteDashboardQueriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def execute_dashboard_queries(
        self,
        request: main_models.ExecuteDashboardQueriesRequest,
    ) -> main_models.ExecuteDashboardQueriesResponse:
        runtime = RuntimeOptions()
        return self.execute_dashboard_queries_with_options(request, runtime)

    async def execute_dashboard_queries_async(
        self,
        request: main_models.ExecuteDashboardQueriesRequest,
    ) -> main_models.ExecuteDashboardQueriesResponse:
        runtime = RuntimeOptions()
        return await self.execute_dashboard_queries_with_options_async(request, runtime)

    def get_agent_with_options(
        self,
        request: main_models.GetAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_with_options_async(
        self,
        request: main_models.GetAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent(
        self,
        request: main_models.GetAgentRequest,
    ) -> main_models.GetAgentResponse:
        runtime = RuntimeOptions()
        return self.get_agent_with_options(request, runtime)

    async def get_agent_async(
        self,
        request: main_models.GetAgentRequest,
    ) -> main_models.GetAgentResponse:
        runtime = RuntimeOptions()
        return await self.get_agent_with_options_async(request, runtime)

    def get_agent_session_with_options(
        self,
        tmp_req: main_models.GetAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSessionResponse:
        tmp_req.validate()
        request = main_models.GetAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            query['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            query['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_session_with_options_async(
        self,
        tmp_req: main_models.GetAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSessionResponse:
        tmp_req.validate()
        request = main_models.GetAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            query['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            query['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_session(
        self,
        request: main_models.GetAgentSessionRequest,
    ) -> main_models.GetAgentSessionResponse:
        runtime = RuntimeOptions()
        return self.get_agent_session_with_options(request, runtime)

    async def get_agent_session_async(
        self,
        request: main_models.GetAgentSessionRequest,
    ) -> main_models.GetAgentSessionResponse:
        runtime = RuntimeOptions()
        return await self.get_agent_session_with_options_async(request, runtime)

    def get_agent_session_model_with_options(
        self,
        tmp_req: main_models.GetAgentSessionModelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSessionModelResponse:
        tmp_req.validate()
        request = main_models.GetAgentSessionModelShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            query['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            query['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSessionModel',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSessionModelResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_session_model_with_options_async(
        self,
        tmp_req: main_models.GetAgentSessionModelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentSessionModelResponse:
        tmp_req.validate()
        request = main_models.GetAgentSessionModelShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            query['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            query['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentSessionModel',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentSessionModelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_session_model(
        self,
        request: main_models.GetAgentSessionModelRequest,
    ) -> main_models.GetAgentSessionModelResponse:
        runtime = RuntimeOptions()
        return self.get_agent_session_model_with_options(request, runtime)

    async def get_agent_session_model_async(
        self,
        request: main_models.GetAgentSessionModelRequest,
    ) -> main_models.GetAgentSessionModelResponse:
        runtime = RuntimeOptions()
        return await self.get_agent_session_model_with_options_async(request, runtime)

    def get_dashboard_with_options(
        self,
        request: main_models.GetDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.include_content):
            body['IncludeContent'] = request.include_content
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDashboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_dashboard_with_options_async(
        self,
        request: main_models.GetDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.include_content):
            body['IncludeContent'] = request.include_content
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDashboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_dashboard(
        self,
        request: main_models.GetDashboardRequest,
    ) -> main_models.GetDashboardResponse:
        runtime = RuntimeOptions()
        return self.get_dashboard_with_options(request, runtime)

    async def get_dashboard_async(
        self,
        request: main_models.GetDashboardRequest,
    ) -> main_models.GetDashboardResponse:
        runtime = RuntimeOptions()
        return await self.get_dashboard_with_options_async(request, runtime)

    def get_dashboard_execution_with_options(
        self,
        request: main_models.GetDashboardExecutionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDashboardExecutionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.execution_id):
            body['ExecutionId'] = request.execution_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDashboardExecution',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDashboardExecutionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_dashboard_execution_with_options_async(
        self,
        request: main_models.GetDashboardExecutionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDashboardExecutionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.execution_id):
            body['ExecutionId'] = request.execution_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDashboardExecution',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDashboardExecutionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_dashboard_execution(
        self,
        request: main_models.GetDashboardExecutionRequest,
    ) -> main_models.GetDashboardExecutionResponse:
        runtime = RuntimeOptions()
        return self.get_dashboard_execution_with_options(request, runtime)

    async def get_dashboard_execution_async(
        self,
        request: main_models.GetDashboardExecutionRequest,
    ) -> main_models.GetDashboardExecutionResponse:
        runtime = RuntimeOptions()
        return await self.get_dashboard_execution_with_options_async(request, runtime)

    def get_dashboard_execution_result_with_options(
        self,
        request: main_models.GetDashboardExecutionResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDashboardExecutionResultResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.execution_id):
            body['ExecutionId'] = request.execution_id
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDashboardExecutionResult',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDashboardExecutionResultResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_dashboard_execution_result_with_options_async(
        self,
        request: main_models.GetDashboardExecutionResultRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetDashboardExecutionResultResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.execution_id):
            body['ExecutionId'] = request.execution_id
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetDashboardExecutionResult',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDashboardExecutionResultResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_dashboard_execution_result(
        self,
        request: main_models.GetDashboardExecutionResultRequest,
    ) -> main_models.GetDashboardExecutionResultResponse:
        runtime = RuntimeOptions()
        return self.get_dashboard_execution_result_with_options(request, runtime)

    async def get_dashboard_execution_result_async(
        self,
        request: main_models.GetDashboardExecutionResultRequest,
    ) -> main_models.GetDashboardExecutionResultResponse:
        runtime = RuntimeOptions()
        return await self.get_dashboard_execution_result_with_options_async(request, runtime)

    def get_embodied_operator_task_with_options(
        self,
        request: main_models.GetEmbodiedOperatorTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetEmbodiedOperatorTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEmbodiedOperatorTask',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEmbodiedOperatorTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_embodied_operator_task_with_options_async(
        self,
        request: main_models.GetEmbodiedOperatorTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetEmbodiedOperatorTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetEmbodiedOperatorTask',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetEmbodiedOperatorTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_embodied_operator_task(
        self,
        request: main_models.GetEmbodiedOperatorTaskRequest,
    ) -> main_models.GetEmbodiedOperatorTaskResponse:
        runtime = RuntimeOptions()
        return self.get_embodied_operator_task_with_options(request, runtime)

    async def get_embodied_operator_task_async(
        self,
        request: main_models.GetEmbodiedOperatorTaskRequest,
    ) -> main_models.GetEmbodiedOperatorTaskResponse:
        runtime = RuntimeOptions()
        return await self.get_embodied_operator_task_with_options_async(request, runtime)

    def get_skill_with_options(
        self,
        request: main_models.GetSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.network):
            query['Network'] = request.network
        if not DaraCore.is_null(request.skill_version):
            query['SkillVersion'] = request.skill_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_skill_with_options_async(
        self,
        request: main_models.GetSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.network):
            query['Network'] = request.network
        if not DaraCore.is_null(request.skill_version):
            query['SkillVersion'] = request.skill_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_skill(
        self,
        request: main_models.GetSkillRequest,
    ) -> main_models.GetSkillResponse:
        runtime = RuntimeOptions()
        return self.get_skill_with_options(request, runtime)

    async def get_skill_async(
        self,
        request: main_models.GetSkillRequest,
    ) -> main_models.GetSkillResponse:
        runtime = RuntimeOptions()
        return await self.get_skill_with_options_async(request, runtime)

    def get_transit_meta_with_options(
        self,
        request: main_models.GetTransitMetaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTransitMetaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.expire_ms):
            query['ExpireMs'] = request.expire_ms
        if not DaraCore.is_null(request.file_path):
            query['FilePath'] = request.file_path
        if not DaraCore.is_null(request.network):
            query['Network'] = request.network
        if not DaraCore.is_null(request.transit_id):
            query['TransitId'] = request.transit_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTransitMeta',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTransitMetaResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_transit_meta_with_options_async(
        self,
        request: main_models.GetTransitMetaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTransitMetaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.expire_ms):
            query['ExpireMs'] = request.expire_ms
        if not DaraCore.is_null(request.file_path):
            query['FilePath'] = request.file_path
        if not DaraCore.is_null(request.network):
            query['Network'] = request.network
        if not DaraCore.is_null(request.transit_id):
            query['TransitId'] = request.transit_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTransitMeta',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTransitMetaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_transit_meta(
        self,
        request: main_models.GetTransitMetaRequest,
    ) -> main_models.GetTransitMetaResponse:
        runtime = RuntimeOptions()
        return self.get_transit_meta_with_options(request, runtime)

    async def get_transit_meta_async(
        self,
        request: main_models.GetTransitMetaRequest,
    ) -> main_models.GetTransitMetaResponse:
        runtime = RuntimeOptions()
        return await self.get_transit_meta_with_options_async(request, runtime)

    def get_workflow_global_env_with_options(
        self,
        request: main_models.GetWorkflowGlobalEnvRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkflowGlobalEnvResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetWorkflowGlobalEnv',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkflowGlobalEnvResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_workflow_global_env_with_options_async(
        self,
        request: main_models.GetWorkflowGlobalEnvRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkflowGlobalEnvResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetWorkflowGlobalEnv',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkflowGlobalEnvResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_workflow_global_env(
        self,
        request: main_models.GetWorkflowGlobalEnvRequest,
    ) -> main_models.GetWorkflowGlobalEnvResponse:
        runtime = RuntimeOptions()
        return self.get_workflow_global_env_with_options(request, runtime)

    async def get_workflow_global_env_async(
        self,
        request: main_models.GetWorkflowGlobalEnvRequest,
    ) -> main_models.GetWorkflowGlobalEnvResponse:
        runtime = RuntimeOptions()
        return await self.get_workflow_global_env_with_options_async(request, runtime)

    def list_agent_sessions_with_options(
        self,
        tmp_req: main_models.ListAgentSessionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSessionsResponse:
        tmp_req.validate()
        request = main_models.ListAgentSessionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSessions',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentSessionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agent_sessions_with_options_async(
        self,
        tmp_req: main_models.ListAgentSessionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentSessionsResponse:
        tmp_req.validate()
        request = main_models.ListAgentSessionsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListAgentSessions',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.list_agent_sessions_with_options(request, runtime)

    async def list_agent_sessions_async(
        self,
        request: main_models.ListAgentSessionsRequest,
    ) -> main_models.ListAgentSessionsResponse:
        runtime = RuntimeOptions()
        return await self.list_agent_sessions_with_options_async(request, runtime)

    def list_agents_with_options(
        self,
        request: main_models.ListAgentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.creator_id):
            query['CreatorId'] = request.creator_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.q):
            query['Q'] = request.q
        if not DaraCore.is_null(request.required_runtime):
            query['RequiredRuntime'] = request.required_runtime
        if not DaraCore.is_null(request.scope):
            query['Scope'] = request.scope
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.visibility):
            query['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgents',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_agents_with_options_async(
        self,
        request: main_models.ListAgentsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAgentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.creator_id):
            query['CreatorId'] = request.creator_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.q):
            query['Q'] = request.q
        if not DaraCore.is_null(request.required_runtime):
            query['RequiredRuntime'] = request.required_runtime
        if not DaraCore.is_null(request.scope):
            query['Scope'] = request.scope
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        if not DaraCore.is_null(request.visibility):
            query['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAgents',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAgentsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_agents(
        self,
        request: main_models.ListAgentsRequest,
    ) -> main_models.ListAgentsResponse:
        runtime = RuntimeOptions()
        return self.list_agents_with_options(request, runtime)

    async def list_agents_async(
        self,
        request: main_models.ListAgentsRequest,
    ) -> main_models.ListAgentsResponse:
        runtime = RuntimeOptions()
        return await self.list_agents_with_options_async(request, runtime)

    def list_dashboard_versions_with_options(
        self,
        request: main_models.ListDashboardVersionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDashboardVersionsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListDashboardVersions',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDashboardVersionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_dashboard_versions_with_options_async(
        self,
        request: main_models.ListDashboardVersionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDashboardVersionsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListDashboardVersions',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDashboardVersionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_dashboard_versions(
        self,
        request: main_models.ListDashboardVersionsRequest,
    ) -> main_models.ListDashboardVersionsResponse:
        runtime = RuntimeOptions()
        return self.list_dashboard_versions_with_options(request, runtime)

    async def list_dashboard_versions_async(
        self,
        request: main_models.ListDashboardVersionsRequest,
    ) -> main_models.ListDashboardVersionsResponse:
        runtime = RuntimeOptions()
        return await self.list_dashboard_versions_with_options_async(request, runtime)

    def list_dashboards_with_options(
        self,
        request: main_models.ListDashboardsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDashboardsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.keyword):
            body['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.sort_by):
            body['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            body['SortOrder'] = request.sort_order
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListDashboards',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDashboardsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_dashboards_with_options_async(
        self,
        request: main_models.ListDashboardsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDashboardsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.keyword):
            body['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            body['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.next_token):
            body['NextToken'] = request.next_token
        if not DaraCore.is_null(request.sort_by):
            body['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            body['SortOrder'] = request.sort_order
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ListDashboards',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDashboardsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_dashboards(
        self,
        request: main_models.ListDashboardsRequest,
    ) -> main_models.ListDashboardsResponse:
        runtime = RuntimeOptions()
        return self.list_dashboards_with_options(request, runtime)

    async def list_dashboards_async(
        self,
        request: main_models.ListDashboardsRequest,
    ) -> main_models.ListDashboardsResponse:
        runtime = RuntimeOptions()
        return await self.list_dashboards_with_options_async(request, runtime)

    def list_data_permission_customer_identities_with_options(
        self,
        request: main_models.ListDataPermissionCustomerIdentitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDataPermissionCustomerIdentitiesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.connector_id):
            query['ConnectorId'] = request.connector_id
        if not DaraCore.is_null(request.group_id):
            query['GroupId'] = request.group_id
        if not DaraCore.is_null(request.integration_id):
            query['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.mapping_status):
            query['MappingStatus'] = request.mapping_status
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.user_source_id):
            query['UserSourceId'] = request.user_source_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDataPermissionCustomerIdentities',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDataPermissionCustomerIdentitiesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_data_permission_customer_identities_with_options_async(
        self,
        request: main_models.ListDataPermissionCustomerIdentitiesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDataPermissionCustomerIdentitiesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.connector_id):
            query['ConnectorId'] = request.connector_id
        if not DaraCore.is_null(request.group_id):
            query['GroupId'] = request.group_id
        if not DaraCore.is_null(request.integration_id):
            query['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.mapping_status):
            query['MappingStatus'] = request.mapping_status
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.user_source_id):
            query['UserSourceId'] = request.user_source_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDataPermissionCustomerIdentities',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDataPermissionCustomerIdentitiesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_data_permission_customer_identities(
        self,
        request: main_models.ListDataPermissionCustomerIdentitiesRequest,
    ) -> main_models.ListDataPermissionCustomerIdentitiesResponse:
        runtime = RuntimeOptions()
        return self.list_data_permission_customer_identities_with_options(request, runtime)

    async def list_data_permission_customer_identities_async(
        self,
        request: main_models.ListDataPermissionCustomerIdentitiesRequest,
    ) -> main_models.ListDataPermissionCustomerIdentitiesResponse:
        runtime = RuntimeOptions()
        return await self.list_data_permission_customer_identities_with_options_async(request, runtime)

    def list_data_permission_granularity_rows_with_options(
        self,
        request: main_models.ListDataPermissionGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDataPermissionGranularityRowsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.customer_user_id):
            query['CustomerUserId'] = request.customer_user_id
        if not DaraCore.is_null(request.granularity_id):
            query['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDataPermissionGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDataPermissionGranularityRowsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_data_permission_granularity_rows_with_options_async(
        self,
        request: main_models.ListDataPermissionGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListDataPermissionGranularityRowsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.customer_user_id):
            query['CustomerUserId'] = request.customer_user_id
        if not DaraCore.is_null(request.granularity_id):
            query['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListDataPermissionGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListDataPermissionGranularityRowsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_data_permission_granularity_rows(
        self,
        request: main_models.ListDataPermissionGranularityRowsRequest,
    ) -> main_models.ListDataPermissionGranularityRowsResponse:
        runtime = RuntimeOptions()
        return self.list_data_permission_granularity_rows_with_options(request, runtime)

    async def list_data_permission_granularity_rows_async(
        self,
        request: main_models.ListDataPermissionGranularityRowsRequest,
    ) -> main_models.ListDataPermissionGranularityRowsResponse:
        runtime = RuntimeOptions()
        return await self.list_data_permission_granularity_rows_with_options_async(request, runtime)

    def list_embodied_operator_tasks_with_options(
        self,
        request: main_models.ListEmbodiedOperatorTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListEmbodiedOperatorTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.operator_id):
            query['OperatorId'] = request.operator_id
        if not DaraCore.is_null(request.statuses):
            query['Statuses'] = request.statuses
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEmbodiedOperatorTasks',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEmbodiedOperatorTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_embodied_operator_tasks_with_options_async(
        self,
        request: main_models.ListEmbodiedOperatorTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListEmbodiedOperatorTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.operator_id):
            query['OperatorId'] = request.operator_id
        if not DaraCore.is_null(request.statuses):
            query['Statuses'] = request.statuses
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListEmbodiedOperatorTasks',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListEmbodiedOperatorTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_embodied_operator_tasks(
        self,
        request: main_models.ListEmbodiedOperatorTasksRequest,
    ) -> main_models.ListEmbodiedOperatorTasksResponse:
        runtime = RuntimeOptions()
        return self.list_embodied_operator_tasks_with_options(request, runtime)

    async def list_embodied_operator_tasks_async(
        self,
        request: main_models.ListEmbodiedOperatorTasksRequest,
    ) -> main_models.ListEmbodiedOperatorTasksResponse:
        runtime = RuntimeOptions()
        return await self.list_embodied_operator_tasks_with_options_async(request, runtime)

    def list_models_with_options(
        self,
        request: main_models.ListModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.model_type):
            query['ModelType'] = request.model_type
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModels',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_models_with_options_async(
        self,
        request: main_models.ListModelsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListModelsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.model_type):
            query['ModelType'] = request.model_type
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListModels',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListModelsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_models(
        self,
        request: main_models.ListModelsRequest,
    ) -> main_models.ListModelsResponse:
        runtime = RuntimeOptions()
        return self.list_models_with_options(request, runtime)

    async def list_models_async(
        self,
        request: main_models.ListModelsRequest,
    ) -> main_models.ListModelsResponse:
        runtime = RuntimeOptions()
        return await self.list_models_with_options_async(request, runtime)

    def list_skills_with_options(
        self,
        request: main_models.ListSkillsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.creator_id):
            query['CreatorId'] = request.creator_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.q):
            query['Q'] = request.q
        if not DaraCore.is_null(request.scope):
            query['Scope'] = request.scope
        if not DaraCore.is_null(request.visibility):
            query['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSkills',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSkillsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_skills_with_options_async(
        self,
        request: main_models.ListSkillsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSkillsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.creator_id):
            query['CreatorId'] = request.creator_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.q):
            query['Q'] = request.q
        if not DaraCore.is_null(request.scope):
            query['Scope'] = request.scope
        if not DaraCore.is_null(request.visibility):
            query['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSkills',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSkillsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_skills(
        self,
        request: main_models.ListSkillsRequest,
    ) -> main_models.ListSkillsResponse:
        runtime = RuntimeOptions()
        return self.list_skills_with_options(request, runtime)

    async def list_skills_async(
        self,
        request: main_models.ListSkillsRequest,
    ) -> main_models.ListSkillsResponse:
        runtime = RuntimeOptions()
        return await self.list_skills_with_options_async(request, runtime)

    def load_agent_session_with_sse(
        self,
        tmp_req: main_models.LoadAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.LoadAgentSessionResponse, None, None]:
        tmp_req.validate()
        request = main_models.LoadAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LoadAgentSession',
            version = '2026-07-01',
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
                    main_models.LoadAgentSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def load_agent_session_with_sse_async(
        self,
        tmp_req: main_models.LoadAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.LoadAgentSessionResponse, None, None]:
        tmp_req.validate()
        request = main_models.LoadAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LoadAgentSession',
            version = '2026-07-01',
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
                    main_models.LoadAgentSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def load_agent_session_with_options(
        self,
        tmp_req: main_models.LoadAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LoadAgentSessionResponse:
        tmp_req.validate()
        request = main_models.LoadAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LoadAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LoadAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def load_agent_session_with_options_async(
        self,
        tmp_req: main_models.LoadAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LoadAgentSessionResponse:
        tmp_req.validate()
        request = main_models.LoadAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LoadAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LoadAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def load_agent_session(
        self,
        request: main_models.LoadAgentSessionRequest,
    ) -> main_models.LoadAgentSessionResponse:
        runtime = RuntimeOptions()
        return self.load_agent_session_with_options(request, runtime)

    async def load_agent_session_async(
        self,
        request: main_models.LoadAgentSessionRequest,
    ) -> main_models.LoadAgentSessionResponse:
        runtime = RuntimeOptions()
        return await self.load_agent_session_with_options_async(request, runtime)

    def prompt_agent_session_with_sse(
        self,
        tmp_req: main_models.PromptAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.PromptAgentSessionResponse, None, None]:
        tmp_req.validate()
        request = main_models.PromptAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PromptAgentSession',
            version = '2026-07-01',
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
                    main_models.PromptAgentSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def prompt_agent_session_with_sse_async(
        self,
        tmp_req: main_models.PromptAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.PromptAgentSessionResponse, None, None]:
        tmp_req.validate()
        request = main_models.PromptAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PromptAgentSession',
            version = '2026-07-01',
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
                    main_models.PromptAgentSessionResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def prompt_agent_session_with_options(
        self,
        tmp_req: main_models.PromptAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PromptAgentSessionResponse:
        tmp_req.validate()
        request = main_models.PromptAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PromptAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PromptAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def prompt_agent_session_with_options_async(
        self,
        tmp_req: main_models.PromptAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PromptAgentSessionResponse:
        tmp_req.validate()
        request = main_models.PromptAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PromptAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PromptAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def prompt_agent_session(
        self,
        request: main_models.PromptAgentSessionRequest,
    ) -> main_models.PromptAgentSessionResponse:
        runtime = RuntimeOptions()
        return self.prompt_agent_session_with_options(request, runtime)

    async def prompt_agent_session_async(
        self,
        request: main_models.PromptAgentSessionRequest,
    ) -> main_models.PromptAgentSessionResponse:
        runtime = RuntimeOptions()
        return await self.prompt_agent_session_with_options_async(request, runtime)

    def publish_dashboard_version_with_options(
        self,
        request: main_models.PublishDashboardVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PublishDashboardVersionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PublishDashboardVersion',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PublishDashboardVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def publish_dashboard_version_with_options_async(
        self,
        request: main_models.PublishDashboardVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PublishDashboardVersionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PublishDashboardVersion',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PublishDashboardVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def publish_dashboard_version(
        self,
        request: main_models.PublishDashboardVersionRequest,
    ) -> main_models.PublishDashboardVersionResponse:
        runtime = RuntimeOptions()
        return self.publish_dashboard_version_with_options(request, runtime)

    async def publish_dashboard_version_async(
        self,
        request: main_models.PublishDashboardVersionRequest,
    ) -> main_models.PublishDashboardVersionResponse:
        runtime = RuntimeOptions()
        return await self.publish_dashboard_version_with_options_async(request, runtime)

    def replace_data_permission_user_granularity_rows_with_options(
        self,
        tmp_req: main_models.ReplaceDataPermissionUserGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReplaceDataPermissionUserGranularityRowsResponse:
        tmp_req.validate()
        request = main_models.ReplaceDataPermissionUserGranularityRowsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.rows):
            request.rows_shrink = Utils.array_to_string_with_specified_style(tmp_req.rows, 'Rows', 'json')
        body = {}
        if not DaraCore.is_null(request.customer_user_id):
            body['CustomerUserId'] = request.customer_user_id
        if not DaraCore.is_null(request.granularity_id):
            body['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.rows_shrink):
            body['Rows'] = request.rows_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReplaceDataPermissionUserGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReplaceDataPermissionUserGranularityRowsResponse(),
            self.call_api(params, req, runtime)
        )

    async def replace_data_permission_user_granularity_rows_with_options_async(
        self,
        tmp_req: main_models.ReplaceDataPermissionUserGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReplaceDataPermissionUserGranularityRowsResponse:
        tmp_req.validate()
        request = main_models.ReplaceDataPermissionUserGranularityRowsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.rows):
            request.rows_shrink = Utils.array_to_string_with_specified_style(tmp_req.rows, 'Rows', 'json')
        body = {}
        if not DaraCore.is_null(request.customer_user_id):
            body['CustomerUserId'] = request.customer_user_id
        if not DaraCore.is_null(request.granularity_id):
            body['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.rows_shrink):
            body['Rows'] = request.rows_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReplaceDataPermissionUserGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReplaceDataPermissionUserGranularityRowsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def replace_data_permission_user_granularity_rows(
        self,
        request: main_models.ReplaceDataPermissionUserGranularityRowsRequest,
    ) -> main_models.ReplaceDataPermissionUserGranularityRowsResponse:
        runtime = RuntimeOptions()
        return self.replace_data_permission_user_granularity_rows_with_options(request, runtime)

    async def replace_data_permission_user_granularity_rows_async(
        self,
        request: main_models.ReplaceDataPermissionUserGranularityRowsRequest,
    ) -> main_models.ReplaceDataPermissionUserGranularityRowsResponse:
        runtime = RuntimeOptions()
        return await self.replace_data_permission_user_granularity_rows_with_options_async(request, runtime)

    def reply_agent_session_with_options(
        self,
        tmp_req: main_models.ReplyAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReplyAgentSessionResponse:
        tmp_req.validate()
        request = main_models.ReplyAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReplyAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReplyAgentSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def reply_agent_session_with_options_async(
        self,
        tmp_req: main_models.ReplyAgentSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReplyAgentSessionResponse:
        tmp_req.validate()
        request = main_models.ReplyAgentSessionShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReplyAgentSession',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReplyAgentSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reply_agent_session(
        self,
        request: main_models.ReplyAgentSessionRequest,
    ) -> main_models.ReplyAgentSessionResponse:
        runtime = RuntimeOptions()
        return self.reply_agent_session_with_options(request, runtime)

    async def reply_agent_session_async(
        self,
        request: main_models.ReplyAgentSessionRequest,
    ) -> main_models.ReplyAgentSessionResponse:
        runtime = RuntimeOptions()
        return await self.reply_agent_session_with_options_async(request, runtime)

    def restore_dashboard_version_with_options(
        self,
        request: main_models.RestoreDashboardVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestoreDashboardVersionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RestoreDashboardVersion',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestoreDashboardVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def restore_dashboard_version_with_options_async(
        self,
        request: main_models.RestoreDashboardVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestoreDashboardVersionResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.dashboard_version):
            body['DashboardVersion'] = request.dashboard_version
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RestoreDashboardVersion',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestoreDashboardVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def restore_dashboard_version(
        self,
        request: main_models.RestoreDashboardVersionRequest,
    ) -> main_models.RestoreDashboardVersionResponse:
        runtime = RuntimeOptions()
        return self.restore_dashboard_version_with_options(request, runtime)

    async def restore_dashboard_version_async(
        self,
        request: main_models.RestoreDashboardVersionRequest,
    ) -> main_models.RestoreDashboardVersionResponse:
        runtime = RuntimeOptions()
        return await self.restore_dashboard_version_with_options_async(request, runtime)

    def save_workflow_global_env_with_options(
        self,
        request: main_models.SaveWorkflowGlobalEnvRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SaveWorkflowGlobalEnvResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['Content'] = request.content
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SaveWorkflowGlobalEnv',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SaveWorkflowGlobalEnvResponse(),
            self.call_api(params, req, runtime)
        )

    async def save_workflow_global_env_with_options_async(
        self,
        request: main_models.SaveWorkflowGlobalEnvRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SaveWorkflowGlobalEnvResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['Content'] = request.content
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SaveWorkflowGlobalEnv',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SaveWorkflowGlobalEnvResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def save_workflow_global_env(
        self,
        request: main_models.SaveWorkflowGlobalEnvRequest,
    ) -> main_models.SaveWorkflowGlobalEnvResponse:
        runtime = RuntimeOptions()
        return self.save_workflow_global_env_with_options(request, runtime)

    async def save_workflow_global_env_async(
        self,
        request: main_models.SaveWorkflowGlobalEnvRequest,
    ) -> main_models.SaveWorkflowGlobalEnvResponse:
        runtime = RuntimeOptions()
        return await self.save_workflow_global_env_with_options_async(request, runtime)

    def set_agent_session_model_with_options(
        self,
        tmp_req: main_models.SetAgentSessionModelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetAgentSessionModelResponse:
        tmp_req.validate()
        request = main_models.SetAgentSessionModelShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SetAgentSessionModel',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetAgentSessionModelResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_agent_session_model_with_options_async(
        self,
        tmp_req: main_models.SetAgentSessionModelRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetAgentSessionModelResponse:
        tmp_req.validate()
        request = main_models.SetAgentSessionModelShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.params):
            request.params_shrink = Utils.array_to_string_with_specified_style(tmp_req.params, 'Params', 'json')
        body = {}
        if not DaraCore.is_null(request.id):
            body['Id'] = request.id
        if not DaraCore.is_null(request.jsonrpc):
            body['Jsonrpc'] = request.jsonrpc
        if not DaraCore.is_null(request.params_shrink):
            body['Params'] = request.params_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SetAgentSessionModel',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetAgentSessionModelResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_agent_session_model(
        self,
        request: main_models.SetAgentSessionModelRequest,
    ) -> main_models.SetAgentSessionModelResponse:
        runtime = RuntimeOptions()
        return self.set_agent_session_model_with_options(request, runtime)

    async def set_agent_session_model_async(
        self,
        request: main_models.SetAgentSessionModelRequest,
    ) -> main_models.SetAgentSessionModelResponse:
        runtime = RuntimeOptions()
        return await self.set_agent_session_model_with_options_async(request, runtime)

    def submit_embodied_operator_task_with_options(
        self,
        tmp_req: main_models.SubmitEmbodiedOperatorTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitEmbodiedOperatorTaskResponse:
        tmp_req.validate()
        request = main_models.SubmitEmbodiedOperatorTaskShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input):
            request.input_shrink = Utils.array_to_string_with_specified_style(tmp_req.input, 'Input', 'json')
        if not DaraCore.is_null(tmp_req.parameters):
            request.parameters_shrink = Utils.array_to_string_with_specified_style(tmp_req.parameters, 'Parameters', 'json')
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.input_shrink):
            body['Input'] = request.input_shrink
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.operator_id):
            body['OperatorId'] = request.operator_id
        if not DaraCore.is_null(request.operator_version):
            body['OperatorVersion'] = request.operator_version
        if not DaraCore.is_null(request.output_uri):
            body['OutputUri'] = request.output_uri
        if not DaraCore.is_null(request.parameters_shrink):
            body['Parameters'] = request.parameters_shrink
        if not DaraCore.is_null(request.target_source_id):
            body['TargetSourceId'] = request.target_source_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitEmbodiedOperatorTask',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitEmbodiedOperatorTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_embodied_operator_task_with_options_async(
        self,
        tmp_req: main_models.SubmitEmbodiedOperatorTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitEmbodiedOperatorTaskResponse:
        tmp_req.validate()
        request = main_models.SubmitEmbodiedOperatorTaskShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input):
            request.input_shrink = Utils.array_to_string_with_specified_style(tmp_req.input, 'Input', 'json')
        if not DaraCore.is_null(tmp_req.parameters):
            request.parameters_shrink = Utils.array_to_string_with_specified_style(tmp_req.parameters, 'Parameters', 'json')
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.input_shrink):
            body['Input'] = request.input_shrink
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.operator_id):
            body['OperatorId'] = request.operator_id
        if not DaraCore.is_null(request.operator_version):
            body['OperatorVersion'] = request.operator_version
        if not DaraCore.is_null(request.output_uri):
            body['OutputUri'] = request.output_uri
        if not DaraCore.is_null(request.parameters_shrink):
            body['Parameters'] = request.parameters_shrink
        if not DaraCore.is_null(request.target_source_id):
            body['TargetSourceId'] = request.target_source_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitEmbodiedOperatorTask',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitEmbodiedOperatorTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_embodied_operator_task(
        self,
        request: main_models.SubmitEmbodiedOperatorTaskRequest,
    ) -> main_models.SubmitEmbodiedOperatorTaskResponse:
        runtime = RuntimeOptions()
        return self.submit_embodied_operator_task_with_options(request, runtime)

    async def submit_embodied_operator_task_async(
        self,
        request: main_models.SubmitEmbodiedOperatorTaskRequest,
    ) -> main_models.SubmitEmbodiedOperatorTaskResponse:
        runtime = RuntimeOptions()
        return await self.submit_embodied_operator_task_with_options_async(request, runtime)

    def update_agent_with_options(
        self,
        request: main_models.UpdateAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.expected_version):
            body['ExpectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.knowledge_bases):
            body['KnowledgeBases'] = request.knowledge_bases
        if not DaraCore.is_null(request.skills):
            body['Skills'] = request.skills
        if not DaraCore.is_null(request.system_prompt):
            body['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools):
            body['Tools'] = request.tools
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAgentResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_agent_with_options_async(
        self,
        request: main_models.UpdateAgentRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAgentResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.expected_version):
            body['ExpectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.knowledge_bases):
            body['KnowledgeBases'] = request.knowledge_bases
        if not DaraCore.is_null(request.skills):
            body['Skills'] = request.skills
        if not DaraCore.is_null(request.system_prompt):
            body['SystemPrompt'] = request.system_prompt
        if not DaraCore.is_null(request.tools):
            body['Tools'] = request.tools
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAgent',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAgentResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_agent(
        self,
        request: main_models.UpdateAgentRequest,
    ) -> main_models.UpdateAgentResponse:
        runtime = RuntimeOptions()
        return self.update_agent_with_options(request, runtime)

    async def update_agent_async(
        self,
        request: main_models.UpdateAgentRequest,
    ) -> main_models.UpdateAgentResponse:
        runtime = RuntimeOptions()
        return await self.update_agent_with_options_async(request, runtime)

    def update_dashboard_with_options(
        self,
        request: main_models.UpdateDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.commit_message):
            body['CommitMessage'] = request.commit_message
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        if not DaraCore.is_null(request.filter_values):
            body['FilterValues'] = request.filter_values
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.patch):
            body['Patch'] = request.patch
        if not DaraCore.is_null(request.source):
            body['Source'] = request.source
        if not DaraCore.is_null(request.source_upload_id):
            body['SourceUploadId'] = request.source_upload_id
        if not DaraCore.is_null(request.thumbnail_upload_id):
            body['ThumbnailUploadId'] = request.thumbnail_upload_id
        if not DaraCore.is_null(request.thumbnail_version):
            body['ThumbnailVersion'] = request.thumbnail_version
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDashboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_dashboard_with_options_async(
        self,
        request: main_models.UpdateDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateDashboardResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.commit_message):
            body['CommitMessage'] = request.commit_message
        if not DaraCore.is_null(request.dashboard_id):
            body['DashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.expected_revision):
            body['ExpectedRevision'] = request.expected_revision
        if not DaraCore.is_null(request.filter_values):
            body['FilterValues'] = request.filter_values
        if not DaraCore.is_null(request.name):
            body['Name'] = request.name
        if not DaraCore.is_null(request.patch):
            body['Patch'] = request.patch
        if not DaraCore.is_null(request.source):
            body['Source'] = request.source
        if not DaraCore.is_null(request.source_upload_id):
            body['SourceUploadId'] = request.source_upload_id
        if not DaraCore.is_null(request.thumbnail_upload_id):
            body['ThumbnailUploadId'] = request.thumbnail_upload_id
        if not DaraCore.is_null(request.thumbnail_version):
            body['ThumbnailVersion'] = request.thumbnail_version
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateDashboard',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateDashboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_dashboard(
        self,
        request: main_models.UpdateDashboardRequest,
    ) -> main_models.UpdateDashboardResponse:
        runtime = RuntimeOptions()
        return self.update_dashboard_with_options(request, runtime)

    async def update_dashboard_async(
        self,
        request: main_models.UpdateDashboardRequest,
    ) -> main_models.UpdateDashboardResponse:
        runtime = RuntimeOptions()
        return await self.update_dashboard_with_options_async(request, runtime)

    def update_skill_with_options(
        self,
        request: main_models.UpdateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.expected_version):
            body['ExpectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.metadata):
            body['Metadata'] = request.metadata
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSkillResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_skill_with_options_async(
        self,
        request: main_models.UpdateSkillRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSkillResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        body = {}
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.display_name):
            body['DisplayName'] = request.display_name
        if not DaraCore.is_null(request.expected_version):
            body['ExpectedVersion'] = request.expected_version
        if not DaraCore.is_null(request.metadata):
            body['Metadata'] = request.metadata
        if not DaraCore.is_null(request.visibility):
            body['Visibility'] = request.visibility
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSkill',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSkillResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_skill(
        self,
        request: main_models.UpdateSkillRequest,
    ) -> main_models.UpdateSkillResponse:
        runtime = RuntimeOptions()
        return self.update_skill_with_options(request, runtime)

    async def update_skill_async(
        self,
        request: main_models.UpdateSkillRequest,
    ) -> main_models.UpdateSkillResponse:
        runtime = RuntimeOptions()
        return await self.update_skill_with_options_async(request, runtime)

    def upsert_data_permission_granularity_rows_with_options(
        self,
        tmp_req: main_models.UpsertDataPermissionGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpsertDataPermissionGranularityRowsResponse:
        tmp_req.validate()
        request = main_models.UpsertDataPermissionGranularityRowsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.rows):
            request.rows_shrink = Utils.array_to_string_with_specified_style(tmp_req.rows, 'Rows', 'json')
        body = {}
        if not DaraCore.is_null(request.granularity_id):
            body['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.rows_shrink):
            body['Rows'] = request.rows_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpsertDataPermissionGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertDataPermissionGranularityRowsResponse(),
            self.call_api(params, req, runtime)
        )

    async def upsert_data_permission_granularity_rows_with_options_async(
        self,
        tmp_req: main_models.UpsertDataPermissionGranularityRowsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpsertDataPermissionGranularityRowsResponse:
        tmp_req.validate()
        request = main_models.UpsertDataPermissionGranularityRowsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.rows):
            request.rows_shrink = Utils.array_to_string_with_specified_style(tmp_req.rows, 'Rows', 'json')
        body = {}
        if not DaraCore.is_null(request.granularity_id):
            body['GranularityId'] = request.granularity_id
        if not DaraCore.is_null(request.integration_id):
            body['IntegrationId'] = request.integration_id
        if not DaraCore.is_null(request.rows_shrink):
            body['Rows'] = request.rows_shrink
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpsertDataPermissionGranularityRows',
            version = '2026-07-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpsertDataPermissionGranularityRowsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upsert_data_permission_granularity_rows(
        self,
        request: main_models.UpsertDataPermissionGranularityRowsRequest,
    ) -> main_models.UpsertDataPermissionGranularityRowsResponse:
        runtime = RuntimeOptions()
        return self.upsert_data_permission_granularity_rows_with_options(request, runtime)

    async def upsert_data_permission_granularity_rows_async(
        self,
        request: main_models.UpsertDataPermissionGranularityRowsRequest,
    ) -> main_models.UpsertDataPermissionGranularityRowsResponse:
        runtime = RuntimeOptions()
        return await self.upsert_data_permission_granularity_rows_with_options_async(request, runtime)
