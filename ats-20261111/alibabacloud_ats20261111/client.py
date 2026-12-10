# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import json

from typing import Dict, Generator, AsyncGenerator

from alibabacloud_ats20261111 import models as main_models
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
        self._product_id = 'ATS'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = ''
        self.check_config(config)
        self._endpoint = self.get_endpoint('ats', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def cancel_session_run_with_options(
        self,
        request: main_models.CancelSessionRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelSessionRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelSessionRun',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelSessionRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_session_run_with_options_async(
        self,
        request: main_models.CancelSessionRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelSessionRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelSessionRun',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelSessionRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_session_run(
        self,
        request: main_models.CancelSessionRunRequest,
    ) -> main_models.CancelSessionRunResponse:
        runtime = RuntimeOptions()
        return self.cancel_session_run_with_options(request, runtime)

    async def cancel_session_run_async(
        self,
        request: main_models.CancelSessionRunRequest,
    ) -> main_models.CancelSessionRunResponse:
        runtime = RuntimeOptions()
        return await self.cancel_session_run_with_options_async(request, runtime)

    def complete_upload_with_options(
        self,
        request: main_models.CompleteUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CompleteUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CompleteUpload',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CompleteUploadResponse(),
            self.call_api(params, req, runtime)
        )

    async def complete_upload_with_options_async(
        self,
        request: main_models.CompleteUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CompleteUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CompleteUpload',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CompleteUploadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def complete_upload(
        self,
        request: main_models.CompleteUploadRequest,
    ) -> main_models.CompleteUploadResponse:
        runtime = RuntimeOptions()
        return self.complete_upload_with_options(request, runtime)

    async def complete_upload_async(
        self,
        request: main_models.CompleteUploadRequest,
    ) -> main_models.CompleteUploadResponse:
        runtime = RuntimeOptions()
        return await self.complete_upload_with_options_async(request, runtime)

    def create_knowledge_file_with_options(
        self,
        request: main_models.CreateKnowledgeFileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateKnowledgeFileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.relative_path):
            query['RelativePath'] = request.relative_path
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateKnowledgeFile',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateKnowledgeFileResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_knowledge_file_with_options_async(
        self,
        request: main_models.CreateKnowledgeFileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateKnowledgeFileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.relative_path):
            query['RelativePath'] = request.relative_path
        if not DaraCore.is_null(request.upload_id):
            query['UploadId'] = request.upload_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateKnowledgeFile',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateKnowledgeFileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_knowledge_file(
        self,
        request: main_models.CreateKnowledgeFileRequest,
    ) -> main_models.CreateKnowledgeFileResponse:
        runtime = RuntimeOptions()
        return self.create_knowledge_file_with_options(request, runtime)

    async def create_knowledge_file_async(
        self,
        request: main_models.CreateKnowledgeFileRequest,
    ) -> main_models.CreateKnowledgeFileResponse:
        runtime = RuntimeOptions()
        return await self.create_knowledge_file_with_options_async(request, runtime)

    def create_session_with_options(
        self,
        request: main_models.CreateSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.model_tier):
            query['ModelTier'] = request.model_tier
        if not DaraCore.is_null(request.thinking_option):
            query['ThinkingOption'] = request.thinking_option
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_session_with_options_async(
        self,
        request: main_models.CreateSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.model_tier):
            query['ModelTier'] = request.model_tier
        if not DaraCore.is_null(request.thinking_option):
            query['ThinkingOption'] = request.thinking_option
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_session(
        self,
        request: main_models.CreateSessionRequest,
    ) -> main_models.CreateSessionResponse:
        runtime = RuntimeOptions()
        return self.create_session_with_options(request, runtime)

    async def create_session_async(
        self,
        request: main_models.CreateSessionRequest,
    ) -> main_models.CreateSessionResponse:
        runtime = RuntimeOptions()
        return await self.create_session_with_options_async(request, runtime)

    def create_upload_with_options(
        self,
        tmp_req: main_models.CreateUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateUploadResponse:
        tmp_req.validate()
        request = main_models.CreateUploadShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.target_ref):
            request.target_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.target_ref, 'TargetRef', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.file_name):
            query['FileName'] = request.file_name
        if not DaraCore.is_null(request.purpose):
            query['Purpose'] = request.purpose
        if not DaraCore.is_null(request.sha_256):
            query['Sha256'] = request.sha_256
        if not DaraCore.is_null(request.size_bytes):
            query['SizeBytes'] = request.size_bytes
        if not DaraCore.is_null(request.target_ref_shrink):
            query['TargetRef'] = request.target_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateUpload',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateUploadResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_upload_with_options_async(
        self,
        tmp_req: main_models.CreateUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateUploadResponse:
        tmp_req.validate()
        request = main_models.CreateUploadShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.target_ref):
            request.target_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.target_ref, 'TargetRef', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.file_name):
            query['FileName'] = request.file_name
        if not DaraCore.is_null(request.purpose):
            query['Purpose'] = request.purpose
        if not DaraCore.is_null(request.sha_256):
            query['Sha256'] = request.sha_256
        if not DaraCore.is_null(request.size_bytes):
            query['SizeBytes'] = request.size_bytes
        if not DaraCore.is_null(request.target_ref_shrink):
            query['TargetRef'] = request.target_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateUpload',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateUploadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_upload(
        self,
        request: main_models.CreateUploadRequest,
    ) -> main_models.CreateUploadResponse:
        runtime = RuntimeOptions()
        return self.create_upload_with_options(request, runtime)

    async def create_upload_async(
        self,
        request: main_models.CreateUploadRequest,
    ) -> main_models.CreateUploadResponse:
        runtime = RuntimeOptions()
        return await self.create_upload_with_options_async(request, runtime)

    def create_workspace_with_options(
        self,
        tmp_req: main_models.CreateWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceResponse:
        tmp_req.validate()
        request = main_models.CreateWorkspaceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.customer_vswitch_ids):
            request.customer_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.customer_vswitch_ids, 'CustomerVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.probe_targets):
            request.probe_targets_shrink = Utils.array_to_string_with_specified_style(tmp_req.probe_targets, 'ProbeTargets', 'json')
        if not DaraCore.is_null(tmp_req.security_group_hint_ids):
            request.security_group_hint_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_group_hint_ids, 'SecurityGroupHintIds', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.customer_vswitch_ids_shrink):
            query['CustomerVSwitchIds'] = request.customer_vswitch_ids_shrink
        if not DaraCore.is_null(request.customer_vpc_id):
            query['CustomerVpcId'] = request.customer_vpc_id
        if not DaraCore.is_null(request.customer_vpc_region):
            query['CustomerVpcRegion'] = request.customer_vpc_region
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.probe_targets_shrink):
            query['ProbeTargets'] = request.probe_targets_shrink
        if not DaraCore.is_null(request.security_group_hint_ids_shrink):
            query['SecurityGroupHintIds'] = request.security_group_hint_ids_shrink
        if not DaraCore.is_null(request.test_subnet_mode):
            query['TestSubnetMode'] = request.test_subnet_mode
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspace',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_workspace_with_options_async(
        self,
        tmp_req: main_models.CreateWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceResponse:
        tmp_req.validate()
        request = main_models.CreateWorkspaceShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.customer_vswitch_ids):
            request.customer_vswitch_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.customer_vswitch_ids, 'CustomerVSwitchIds', 'json')
        if not DaraCore.is_null(tmp_req.probe_targets):
            request.probe_targets_shrink = Utils.array_to_string_with_specified_style(tmp_req.probe_targets, 'ProbeTargets', 'json')
        if not DaraCore.is_null(tmp_req.security_group_hint_ids):
            request.security_group_hint_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.security_group_hint_ids, 'SecurityGroupHintIds', 'json')
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.customer_vswitch_ids_shrink):
            query['CustomerVSwitchIds'] = request.customer_vswitch_ids_shrink
        if not DaraCore.is_null(request.customer_vpc_id):
            query['CustomerVpcId'] = request.customer_vpc_id
        if not DaraCore.is_null(request.customer_vpc_region):
            query['CustomerVpcRegion'] = request.customer_vpc_region
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.probe_targets_shrink):
            query['ProbeTargets'] = request.probe_targets_shrink
        if not DaraCore.is_null(request.security_group_hint_ids_shrink):
            query['SecurityGroupHintIds'] = request.security_group_hint_ids_shrink
        if not DaraCore.is_null(request.test_subnet_mode):
            query['TestSubnetMode'] = request.test_subnet_mode
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspace',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_workspace(
        self,
        request: main_models.CreateWorkspaceRequest,
    ) -> main_models.CreateWorkspaceResponse:
        runtime = RuntimeOptions()
        return self.create_workspace_with_options(request, runtime)

    async def create_workspace_async(
        self,
        request: main_models.CreateWorkspaceRequest,
    ) -> main_models.CreateWorkspaceResponse:
        runtime = RuntimeOptions()
        return await self.create_workspace_with_options_async(request, runtime)

    def delete_session_with_options(
        self,
        request: main_models.DeleteSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.expected_lifecycle_etag):
            query['ExpectedLifecycleETag'] = request.expected_lifecycle_etag
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_session_with_options_async(
        self,
        request: main_models.DeleteSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.expected_lifecycle_etag):
            query['ExpectedLifecycleETag'] = request.expected_lifecycle_etag
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_session(
        self,
        request: main_models.DeleteSessionRequest,
    ) -> main_models.DeleteSessionResponse:
        runtime = RuntimeOptions()
        return self.delete_session_with_options(request, runtime)

    async def delete_session_async(
        self,
        request: main_models.DeleteSessionRequest,
    ) -> main_models.DeleteSessionResponse:
        runtime = RuntimeOptions()
        return await self.delete_session_with_options_async(request, runtime)

    def get_knowledge_file_with_options(
        self,
        request: main_models.GetKnowledgeFileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetKnowledgeFileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_id):
            query['FileId'] = request.file_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetKnowledgeFile',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKnowledgeFileResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_knowledge_file_with_options_async(
        self,
        request: main_models.GetKnowledgeFileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetKnowledgeFileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_id):
            query['FileId'] = request.file_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetKnowledgeFile',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKnowledgeFileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_knowledge_file(
        self,
        request: main_models.GetKnowledgeFileRequest,
    ) -> main_models.GetKnowledgeFileResponse:
        runtime = RuntimeOptions()
        return self.get_knowledge_file_with_options(request, runtime)

    async def get_knowledge_file_async(
        self,
        request: main_models.GetKnowledgeFileRequest,
    ) -> main_models.GetKnowledgeFileResponse:
        runtime = RuntimeOptions()
        return await self.get_knowledge_file_with_options_async(request, runtime)

    def get_report_with_options(
        self,
        tmp_req: main_models.GetReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetReportResponse:
        tmp_req.validate()
        request = main_models.GetReportShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.task_ref):
            request.task_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_ref, 'TaskRef', 'json')
        query = {}
        if not DaraCore.is_null(request.report_id):
            query['ReportId'] = request.report_id
        if not DaraCore.is_null(request.revision):
            query['Revision'] = request.revision
        if not DaraCore.is_null(request.task_ref_shrink):
            query['TaskRef'] = request.task_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetReport',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetReportResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_report_with_options_async(
        self,
        tmp_req: main_models.GetReportRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetReportResponse:
        tmp_req.validate()
        request = main_models.GetReportShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.task_ref):
            request.task_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_ref, 'TaskRef', 'json')
        query = {}
        if not DaraCore.is_null(request.report_id):
            query['ReportId'] = request.report_id
        if not DaraCore.is_null(request.revision):
            query['Revision'] = request.revision
        if not DaraCore.is_null(request.task_ref_shrink):
            query['TaskRef'] = request.task_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetReport',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetReportResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_report(
        self,
        request: main_models.GetReportRequest,
    ) -> main_models.GetReportResponse:
        runtime = RuntimeOptions()
        return self.get_report_with_options(request, runtime)

    async def get_report_async(
        self,
        request: main_models.GetReportRequest,
    ) -> main_models.GetReportResponse:
        runtime = RuntimeOptions()
        return await self.get_report_with_options_async(request, runtime)

    def get_session_with_options(
        self,
        request: main_models.GetSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.message_limit):
            query['MessageLimit'] = request.message_limit
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_session_with_options_async(
        self,
        request: main_models.GetSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.message_limit):
            query['MessageLimit'] = request.message_limit
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_session(
        self,
        request: main_models.GetSessionRequest,
    ) -> main_models.GetSessionResponse:
        runtime = RuntimeOptions()
        return self.get_session_with_options(request, runtime)

    async def get_session_async(
        self,
        request: main_models.GetSessionRequest,
    ) -> main_models.GetSessionResponse:
        runtime = RuntimeOptions()
        return await self.get_session_with_options_async(request, runtime)

    def get_session_run_event_stream_with_sse(
        self,
        request: main_models.GetSessionRunEventStreamRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.GetSessionRunEventStreamResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.after_sequence):
            query['AfterSequence'] = request.after_sequence
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionRunEventStream',
            version = '2026-11-11',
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
                    main_models.GetSessionRunEventStreamResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def get_session_run_event_stream_with_sse_async(
        self,
        request: main_models.GetSessionRunEventStreamRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.GetSessionRunEventStreamResponse, None, None]:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.after_sequence):
            query['AfterSequence'] = request.after_sequence
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionRunEventStream',
            version = '2026-11-11',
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
                    main_models.GetSessionRunEventStreamResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def get_session_run_event_stream_with_options(
        self,
        request: main_models.GetSessionRunEventStreamRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionRunEventStreamResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.after_sequence):
            query['AfterSequence'] = request.after_sequence
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionRunEventStream',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionRunEventStreamResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_session_run_event_stream_with_options_async(
        self,
        request: main_models.GetSessionRunEventStreamRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionRunEventStreamResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.after_sequence):
            query['AfterSequence'] = request.after_sequence
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionRunEventStream',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionRunEventStreamResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_session_run_event_stream(
        self,
        request: main_models.GetSessionRunEventStreamRequest,
    ) -> main_models.GetSessionRunEventStreamResponse:
        runtime = RuntimeOptions()
        return self.get_session_run_event_stream_with_options(request, runtime)

    async def get_session_run_event_stream_async(
        self,
        request: main_models.GetSessionRunEventStreamRequest,
    ) -> main_models.GetSessionRunEventStreamResponse:
        runtime = RuntimeOptions()
        return await self.get_session_run_event_stream_with_options_async(request, runtime)

    def get_test_object_with_options(
        self,
        tmp_req: main_models.GetTestObjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTestObjectResponse:
        tmp_req.validate()
        request = main_models.GetTestObjectShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.include_overview_metrics):
            query['IncludeOverviewMetrics'] = request.include_overview_metrics
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTestObject',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTestObjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_test_object_with_options_async(
        self,
        tmp_req: main_models.GetTestObjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTestObjectResponse:
        tmp_req.validate()
        request = main_models.GetTestObjectShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.include_overview_metrics):
            query['IncludeOverviewMetrics'] = request.include_overview_metrics
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTestObject',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTestObjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_test_object(
        self,
        request: main_models.GetTestObjectRequest,
    ) -> main_models.GetTestObjectResponse:
        runtime = RuntimeOptions()
        return self.get_test_object_with_options(request, runtime)

    async def get_test_object_async(
        self,
        request: main_models.GetTestObjectRequest,
    ) -> main_models.GetTestObjectResponse:
        runtime = RuntimeOptions()
        return await self.get_test_object_with_options_async(request, runtime)

    def get_test_object_case_with_options(
        self,
        tmp_req: main_models.GetTestObjectCaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTestObjectCaseResponse:
        tmp_req.validate()
        request = main_models.GetTestObjectCaseShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.case_id):
            query['CaseId'] = request.case_id
        if not DaraCore.is_null(request.case_version):
            query['CaseVersion'] = request.case_version
        if not DaraCore.is_null(request.content_digest):
            query['ContentDigest'] = request.content_digest
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTestObjectCase',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTestObjectCaseResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_test_object_case_with_options_async(
        self,
        tmp_req: main_models.GetTestObjectCaseRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTestObjectCaseResponse:
        tmp_req.validate()
        request = main_models.GetTestObjectCaseShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.case_id):
            query['CaseId'] = request.case_id
        if not DaraCore.is_null(request.case_version):
            query['CaseVersion'] = request.case_version
        if not DaraCore.is_null(request.content_digest):
            query['ContentDigest'] = request.content_digest
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTestObjectCase',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTestObjectCaseResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_test_object_case(
        self,
        request: main_models.GetTestObjectCaseRequest,
    ) -> main_models.GetTestObjectCaseResponse:
        runtime = RuntimeOptions()
        return self.get_test_object_case_with_options(request, runtime)

    async def get_test_object_case_async(
        self,
        request: main_models.GetTestObjectCaseRequest,
    ) -> main_models.GetTestObjectCaseResponse:
        runtime = RuntimeOptions()
        return await self.get_test_object_case_with_options_async(request, runtime)

    def get_testing_task_with_options(
        self,
        request: main_models.GetTestingTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTestingTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTestingTask',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTestingTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_testing_task_with_options_async(
        self,
        request: main_models.GetTestingTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetTestingTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTestingTask',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTestingTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_testing_task(
        self,
        request: main_models.GetTestingTaskRequest,
    ) -> main_models.GetTestingTaskResponse:
        runtime = RuntimeOptions()
        return self.get_testing_task_with_options(request, runtime)

    async def get_testing_task_async(
        self,
        request: main_models.GetTestingTaskRequest,
    ) -> main_models.GetTestingTaskResponse:
        runtime = RuntimeOptions()
        return await self.get_testing_task_with_options_async(request, runtime)

    def get_workspace_with_options(
        self,
        request: main_models.GetWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.refresh_runtime):
            query['RefreshRuntime'] = request.refresh_runtime
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspace',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_workspace_with_options_async(
        self,
        request: main_models.GetWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.refresh_runtime):
            query['RefreshRuntime'] = request.refresh_runtime
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspace',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_workspace(
        self,
        request: main_models.GetWorkspaceRequest,
    ) -> main_models.GetWorkspaceResponse:
        runtime = RuntimeOptions()
        return self.get_workspace_with_options(request, runtime)

    async def get_workspace_async(
        self,
        request: main_models.GetWorkspaceRequest,
    ) -> main_models.GetWorkspaceResponse:
        runtime = RuntimeOptions()
        return await self.get_workspace_with_options_async(request, runtime)

    def list_feature_design_cases_with_options(
        self,
        tmp_req: main_models.ListFeatureDesignCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFeatureDesignCasesResponse:
        tmp_req.validate()
        request = main_models.ListFeatureDesignCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.feature_id):
            query['FeatureId'] = request.feature_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFeatureDesignCases',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFeatureDesignCasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_feature_design_cases_with_options_async(
        self,
        tmp_req: main_models.ListFeatureDesignCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFeatureDesignCasesResponse:
        tmp_req.validate()
        request = main_models.ListFeatureDesignCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.feature_id):
            query['FeatureId'] = request.feature_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFeatureDesignCases',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFeatureDesignCasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_feature_design_cases(
        self,
        request: main_models.ListFeatureDesignCasesRequest,
    ) -> main_models.ListFeatureDesignCasesResponse:
        runtime = RuntimeOptions()
        return self.list_feature_design_cases_with_options(request, runtime)

    async def list_feature_design_cases_async(
        self,
        request: main_models.ListFeatureDesignCasesRequest,
    ) -> main_models.ListFeatureDesignCasesResponse:
        runtime = RuntimeOptions()
        return await self.list_feature_design_cases_with_options_async(request, runtime)

    def list_feature_testing_references_with_options(
        self,
        tmp_req: main_models.ListFeatureTestingReferencesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFeatureTestingReferencesResponse:
        tmp_req.validate()
        request = main_models.ListFeatureTestingReferencesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.feature_id):
            query['FeatureId'] = request.feature_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.reference_type):
            query['ReferenceType'] = request.reference_type
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFeatureTestingReferences',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFeatureTestingReferencesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_feature_testing_references_with_options_async(
        self,
        tmp_req: main_models.ListFeatureTestingReferencesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListFeatureTestingReferencesResponse:
        tmp_req.validate()
        request = main_models.ListFeatureTestingReferencesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.feature_id):
            query['FeatureId'] = request.feature_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.reference_type):
            query['ReferenceType'] = request.reference_type
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListFeatureTestingReferences',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListFeatureTestingReferencesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_feature_testing_references(
        self,
        request: main_models.ListFeatureTestingReferencesRequest,
    ) -> main_models.ListFeatureTestingReferencesResponse:
        runtime = RuntimeOptions()
        return self.list_feature_testing_references_with_options(request, runtime)

    async def list_feature_testing_references_async(
        self,
        request: main_models.ListFeatureTestingReferencesRequest,
    ) -> main_models.ListFeatureTestingReferencesResponse:
        runtime = RuntimeOptions()
        return await self.list_feature_testing_references_with_options_async(request, runtime)

    def list_knowledge_bases_with_options(
        self,
        request: main_models.ListKnowledgeBasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKnowledgeBasesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKnowledgeBases',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKnowledgeBasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_knowledge_bases_with_options_async(
        self,
        request: main_models.ListKnowledgeBasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKnowledgeBasesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKnowledgeBases',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKnowledgeBasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_knowledge_bases(
        self,
        request: main_models.ListKnowledgeBasesRequest,
    ) -> main_models.ListKnowledgeBasesResponse:
        runtime = RuntimeOptions()
        return self.list_knowledge_bases_with_options(request, runtime)

    async def list_knowledge_bases_async(
        self,
        request: main_models.ListKnowledgeBasesRequest,
    ) -> main_models.ListKnowledgeBasesResponse:
        runtime = RuntimeOptions()
        return await self.list_knowledge_bases_with_options_async(request, runtime)

    def list_knowledge_files_with_options(
        self,
        request: main_models.ListKnowledgeFilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKnowledgeFilesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.directory_path):
            query['DirectoryPath'] = request.directory_path
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKnowledgeFiles',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKnowledgeFilesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_knowledge_files_with_options_async(
        self,
        request: main_models.ListKnowledgeFilesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListKnowledgeFilesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.directory_path):
            query['DirectoryPath'] = request.directory_path
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.knowledge_base_id):
            query['KnowledgeBaseId'] = request.knowledge_base_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKnowledgeFiles',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKnowledgeFilesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_knowledge_files(
        self,
        request: main_models.ListKnowledgeFilesRequest,
    ) -> main_models.ListKnowledgeFilesResponse:
        runtime = RuntimeOptions()
        return self.list_knowledge_files_with_options(request, runtime)

    async def list_knowledge_files_async(
        self,
        request: main_models.ListKnowledgeFilesRequest,
    ) -> main_models.ListKnowledgeFilesResponse:
        runtime = RuntimeOptions()
        return await self.list_knowledge_files_with_options_async(request, runtime)

    def list_session_messages_with_options(
        self,
        request: main_models.ListSessionMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSessionMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSessionMessages',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSessionMessagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_session_messages_with_options_async(
        self,
        request: main_models.ListSessionMessagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSessionMessagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSessionMessages',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSessionMessagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_session_messages(
        self,
        request: main_models.ListSessionMessagesRequest,
    ) -> main_models.ListSessionMessagesResponse:
        runtime = RuntimeOptions()
        return self.list_session_messages_with_options(request, runtime)

    async def list_session_messages_async(
        self,
        request: main_models.ListSessionMessagesRequest,
    ) -> main_models.ListSessionMessagesResponse:
        runtime = RuntimeOptions()
        return await self.list_session_messages_with_options_async(request, runtime)

    def list_sessions_with_options(
        self,
        request: main_models.ListSessionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSessionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archived):
            query['Archived'] = request.archived
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSessions',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSessionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_sessions_with_options_async(
        self,
        request: main_models.ListSessionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSessionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archived):
            query['Archived'] = request.archived
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSessions',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSessionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_sessions(
        self,
        request: main_models.ListSessionsRequest,
    ) -> main_models.ListSessionsResponse:
        runtime = RuntimeOptions()
        return self.list_sessions_with_options(request, runtime)

    async def list_sessions_async(
        self,
        request: main_models.ListSessionsRequest,
    ) -> main_models.ListSessionsResponse:
        runtime = RuntimeOptions()
        return await self.list_sessions_with_options_async(request, runtime)

    def list_test_object_case_sets_with_options(
        self,
        tmp_req: main_models.ListTestObjectCaseSetsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectCaseSetsResponse:
        tmp_req.validate()
        request = main_models.ListTestObjectCaseSetsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjectCaseSets',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectCaseSetsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_test_object_case_sets_with_options_async(
        self,
        tmp_req: main_models.ListTestObjectCaseSetsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectCaseSetsResponse:
        tmp_req.validate()
        request = main_models.ListTestObjectCaseSetsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjectCaseSets',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectCaseSetsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_test_object_case_sets(
        self,
        request: main_models.ListTestObjectCaseSetsRequest,
    ) -> main_models.ListTestObjectCaseSetsResponse:
        runtime = RuntimeOptions()
        return self.list_test_object_case_sets_with_options(request, runtime)

    async def list_test_object_case_sets_async(
        self,
        request: main_models.ListTestObjectCaseSetsRequest,
    ) -> main_models.ListTestObjectCaseSetsResponse:
        runtime = RuntimeOptions()
        return await self.list_test_object_case_sets_with_options_async(request, runtime)

    def list_test_object_cases_with_options(
        self,
        tmp_req: main_models.ListTestObjectCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectCasesResponse:
        tmp_req.validate()
        request = main_models.ListTestObjectCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.case_set_id):
            query['CaseSetId'] = request.case_set_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjectCases',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectCasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_test_object_cases_with_options_async(
        self,
        tmp_req: main_models.ListTestObjectCasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectCasesResponse:
        tmp_req.validate()
        request = main_models.ListTestObjectCasesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.case_set_id):
            query['CaseSetId'] = request.case_set_id
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjectCases',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectCasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_test_object_cases(
        self,
        request: main_models.ListTestObjectCasesRequest,
    ) -> main_models.ListTestObjectCasesResponse:
        runtime = RuntimeOptions()
        return self.list_test_object_cases_with_options(request, runtime)

    async def list_test_object_cases_async(
        self,
        request: main_models.ListTestObjectCasesRequest,
    ) -> main_models.ListTestObjectCasesResponse:
        runtime = RuntimeOptions()
        return await self.list_test_object_cases_with_options_async(request, runtime)

    def list_test_object_features_with_options(
        self,
        tmp_req: main_models.ListTestObjectFeaturesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectFeaturesResponse:
        tmp_req.validate()
        request = main_models.ListTestObjectFeaturesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.module_id):
            query['ModuleId'] = request.module_id
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjectFeatures',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectFeaturesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_test_object_features_with_options_async(
        self,
        tmp_req: main_models.ListTestObjectFeaturesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectFeaturesResponse:
        tmp_req.validate()
        request = main_models.ListTestObjectFeaturesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.test_object_ref):
            request.test_object_ref_shrink = Utils.array_to_string_with_specified_style(tmp_req.test_object_ref, 'TestObjectRef', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.module_id):
            query['ModuleId'] = request.module_id
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.test_object_ref_shrink):
            query['TestObjectRef'] = request.test_object_ref_shrink
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjectFeatures',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectFeaturesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_test_object_features(
        self,
        request: main_models.ListTestObjectFeaturesRequest,
    ) -> main_models.ListTestObjectFeaturesResponse:
        runtime = RuntimeOptions()
        return self.list_test_object_features_with_options(request, runtime)

    async def list_test_object_features_async(
        self,
        request: main_models.ListTestObjectFeaturesRequest,
    ) -> main_models.ListTestObjectFeaturesResponse:
        runtime = RuntimeOptions()
        return await self.list_test_object_features_with_options_async(request, runtime)

    def list_test_objects_with_options(
        self,
        request: main_models.ListTestObjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.object_type):
            query['ObjectType'] = request.object_type
        if not DaraCore.is_null(request.ref_type):
            query['RefType'] = request.ref_type
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjects',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_test_objects_with_options_async(
        self,
        request: main_models.ListTestObjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTestObjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.object_type):
            query['ObjectType'] = request.object_type
        if not DaraCore.is_null(request.ref_type):
            query['RefType'] = request.ref_type
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTestObjects',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTestObjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_test_objects(
        self,
        request: main_models.ListTestObjectsRequest,
    ) -> main_models.ListTestObjectsResponse:
        runtime = RuntimeOptions()
        return self.list_test_objects_with_options(request, runtime)

    async def list_test_objects_async(
        self,
        request: main_models.ListTestObjectsRequest,
    ) -> main_models.ListTestObjectsResponse:
        runtime = RuntimeOptions()
        return await self.list_test_objects_with_options_async(request, runtime)

    def list_workspaces_with_options(
        self,
        request: main_models.ListWorkspacesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspacesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspacesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_workspaces_with_options_async(
        self,
        request: main_models.ListWorkspacesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspacesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspacesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_workspaces(
        self,
        request: main_models.ListWorkspacesRequest,
    ) -> main_models.ListWorkspacesResponse:
        runtime = RuntimeOptions()
        return self.list_workspaces_with_options(request, runtime)

    async def list_workspaces_async(
        self,
        request: main_models.ListWorkspacesRequest,
    ) -> main_models.ListWorkspacesResponse:
        runtime = RuntimeOptions()
        return await self.list_workspaces_with_options_async(request, runtime)

    def start_session_run_with_sse(
        self,
        tmp_req: main_models.StartSessionRunRequest,
        runtime: RuntimeOptions,
    ) -> Generator[main_models.StartSessionRunResponse, None, None]:
        tmp_req.validate()
        request = main_models.StartSessionRunShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.message):
            request.message_shrink = Utils.array_to_string_with_specified_style(tmp_req.message, 'Message', 'json')
        if not DaraCore.is_null(tmp_req.resources):
            request.resources_shrink = Utils.array_to_string_with_specified_style(tmp_req.resources, 'Resources', 'json')
        if not DaraCore.is_null(tmp_req.resume):
            request.resume_shrink = Utils.array_to_string_with_specified_style(tmp_req.resume, 'Resume', 'json')
        query = {}
        if not DaraCore.is_null(request.resources_shrink):
            query['Resources'] = request.resources_shrink
        if not DaraCore.is_null(request.resume_shrink):
            query['Resume'] = request.resume_shrink
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        body = {}
        if not DaraCore.is_null(request.message_shrink):
            body['Message'] = request.message_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartSessionRun',
            version = '2026-11-11',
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
                    main_models.StartSessionRunResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    async def start_session_run_with_sse_async(
        self,
        tmp_req: main_models.StartSessionRunRequest,
        runtime: RuntimeOptions,
    ) -> AsyncGenerator[main_models.StartSessionRunResponse, None, None]:
        tmp_req.validate()
        request = main_models.StartSessionRunShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.message):
            request.message_shrink = Utils.array_to_string_with_specified_style(tmp_req.message, 'Message', 'json')
        if not DaraCore.is_null(tmp_req.resources):
            request.resources_shrink = Utils.array_to_string_with_specified_style(tmp_req.resources, 'Resources', 'json')
        if not DaraCore.is_null(tmp_req.resume):
            request.resume_shrink = Utils.array_to_string_with_specified_style(tmp_req.resume, 'Resume', 'json')
        query = {}
        if not DaraCore.is_null(request.resources_shrink):
            query['Resources'] = request.resources_shrink
        if not DaraCore.is_null(request.resume_shrink):
            query['Resume'] = request.resume_shrink
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        body = {}
        if not DaraCore.is_null(request.message_shrink):
            body['Message'] = request.message_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartSessionRun',
            version = '2026-11-11',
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
                    main_models.StartSessionRunResponse(),
                    {
                    'statusCode': resp.status_code,
                    'headers': resp.headers,
                    'id': resp.event.id,
                    'event': resp.event.event,
                    'body': data
                })

    def start_session_run_with_options(
        self,
        tmp_req: main_models.StartSessionRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartSessionRunResponse:
        tmp_req.validate()
        request = main_models.StartSessionRunShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.message):
            request.message_shrink = Utils.array_to_string_with_specified_style(tmp_req.message, 'Message', 'json')
        if not DaraCore.is_null(tmp_req.resources):
            request.resources_shrink = Utils.array_to_string_with_specified_style(tmp_req.resources, 'Resources', 'json')
        if not DaraCore.is_null(tmp_req.resume):
            request.resume_shrink = Utils.array_to_string_with_specified_style(tmp_req.resume, 'Resume', 'json')
        query = {}
        if not DaraCore.is_null(request.resources_shrink):
            query['Resources'] = request.resources_shrink
        if not DaraCore.is_null(request.resume_shrink):
            query['Resume'] = request.resume_shrink
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        body = {}
        if not DaraCore.is_null(request.message_shrink):
            body['Message'] = request.message_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartSessionRun',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartSessionRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_session_run_with_options_async(
        self,
        tmp_req: main_models.StartSessionRunRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StartSessionRunResponse:
        tmp_req.validate()
        request = main_models.StartSessionRunShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.message):
            request.message_shrink = Utils.array_to_string_with_specified_style(tmp_req.message, 'Message', 'json')
        if not DaraCore.is_null(tmp_req.resources):
            request.resources_shrink = Utils.array_to_string_with_specified_style(tmp_req.resources, 'Resources', 'json')
        if not DaraCore.is_null(tmp_req.resume):
            request.resume_shrink = Utils.array_to_string_with_specified_style(tmp_req.resume, 'Resume', 'json')
        query = {}
        if not DaraCore.is_null(request.resources_shrink):
            query['Resources'] = request.resources_shrink
        if not DaraCore.is_null(request.resume_shrink):
            query['Resume'] = request.resume_shrink
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        body = {}
        if not DaraCore.is_null(request.message_shrink):
            body['Message'] = request.message_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartSessionRun',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartSessionRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_session_run(
        self,
        request: main_models.StartSessionRunRequest,
    ) -> main_models.StartSessionRunResponse:
        runtime = RuntimeOptions()
        return self.start_session_run_with_options(request, runtime)

    async def start_session_run_async(
        self,
        request: main_models.StartSessionRunRequest,
    ) -> main_models.StartSessionRunResponse:
        runtime = RuntimeOptions()
        return await self.start_session_run_with_options_async(request, runtime)

    def submit_session_run_input_with_options(
        self,
        tmp_req: main_models.SubmitSessionRunInputRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitSessionRunInputResponse:
        tmp_req.validate()
        request = main_models.SubmitSessionRunInputShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.knowledge_refs):
            request.knowledge_refs_shrink = Utils.array_to_string_with_specified_style(tmp_req.knowledge_refs, 'KnowledgeRefs', 'json')
        if not DaraCore.is_null(tmp_req.message):
            request.message_shrink = Utils.array_to_string_with_specified_style(tmp_req.message, 'Message', 'json')
        query = {}
        if not DaraCore.is_null(request.input_id):
            query['InputId'] = request.input_id
        if not DaraCore.is_null(request.knowledge_refs_shrink):
            query['KnowledgeRefs'] = request.knowledge_refs_shrink
        if not DaraCore.is_null(request.message_shrink):
            query['Message'] = request.message_shrink
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitSessionRunInput',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitSessionRunInputResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_session_run_input_with_options_async(
        self,
        tmp_req: main_models.SubmitSessionRunInputRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitSessionRunInputResponse:
        tmp_req.validate()
        request = main_models.SubmitSessionRunInputShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.knowledge_refs):
            request.knowledge_refs_shrink = Utils.array_to_string_with_specified_style(tmp_req.knowledge_refs, 'KnowledgeRefs', 'json')
        if not DaraCore.is_null(tmp_req.message):
            request.message_shrink = Utils.array_to_string_with_specified_style(tmp_req.message, 'Message', 'json')
        query = {}
        if not DaraCore.is_null(request.input_id):
            query['InputId'] = request.input_id
        if not DaraCore.is_null(request.knowledge_refs_shrink):
            query['KnowledgeRefs'] = request.knowledge_refs_shrink
        if not DaraCore.is_null(request.message_shrink):
            query['Message'] = request.message_shrink
        if not DaraCore.is_null(request.run_id):
            query['RunId'] = request.run_id
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitSessionRunInput',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitSessionRunInputResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_session_run_input(
        self,
        request: main_models.SubmitSessionRunInputRequest,
    ) -> main_models.SubmitSessionRunInputResponse:
        runtime = RuntimeOptions()
        return self.submit_session_run_input_with_options(request, runtime)

    async def submit_session_run_input_async(
        self,
        request: main_models.SubmitSessionRunInputRequest,
    ) -> main_models.SubmitSessionRunInputResponse:
        runtime = RuntimeOptions()
        return await self.submit_session_run_input_with_options_async(request, runtime)

    def update_session_with_options(
        self,
        request: main_models.UpdateSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archived):
            query['Archived'] = request.archived
        if not DaraCore.is_null(request.expected_lifecycle_etag):
            query['ExpectedLifecycleETag'] = request.expected_lifecycle_etag
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSessionResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_session_with_options_async(
        self,
        request: main_models.UpdateSessionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateSessionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.archived):
            query['Archived'] = request.archived
        if not DaraCore.is_null(request.expected_lifecycle_etag):
            query['ExpectedLifecycleETag'] = request.expected_lifecycle_etag
        if not DaraCore.is_null(request.session_id):
            query['SessionId'] = request.session_id
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateSession',
            version = '2026-11-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateSessionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_session(
        self,
        request: main_models.UpdateSessionRequest,
    ) -> main_models.UpdateSessionResponse:
        runtime = RuntimeOptions()
        return self.update_session_with_options(request, runtime)

    async def update_session_async(
        self,
        request: main_models.UpdateSessionRequest,
    ) -> main_models.UpdateSessionResponse:
        runtime = RuntimeOptions()
        return await self.update_session_with_options_async(request, runtime)
