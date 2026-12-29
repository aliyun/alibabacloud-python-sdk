# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from alibabacloud_yike20260707 import models as main_models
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
        self._product_id = 'Yike'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('yike', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_project_members_with_options(
        self,
        request: main_models.AddProjectMembersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddProjectMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.yike_user_ids):
            query['YikeUserIds'] = request.yike_user_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddProjectMembers',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddProjectMembersResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_project_members_with_options_async(
        self,
        request: main_models.AddProjectMembersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddProjectMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.yike_user_ids):
            query['YikeUserIds'] = request.yike_user_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddProjectMembers',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddProjectMembersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_project_members(
        self,
        request: main_models.AddProjectMembersRequest,
    ) -> main_models.AddProjectMembersResponse:
        runtime = RuntimeOptions()
        return self.add_project_members_with_options(request, runtime)

    async def add_project_members_async(
        self,
        request: main_models.AddProjectMembersRequest,
    ) -> main_models.AddProjectMembersResponse:
        runtime = RuntimeOptions()
        return await self.add_project_members_with_options_async(request, runtime)

    def batch_get_medias_with_options(
        self,
        request: main_models.BatchGetMediasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchGetMediasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auth_timeout):
            query['AuthTimeout'] = request.auth_timeout
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.is_public_asset):
            query['IsPublicAsset'] = request.is_public_asset
        if not DaraCore.is_null(request.media_ids):
            query['MediaIds'] = request.media_ids
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.reference_ids):
            query['ReferenceIds'] = request.reference_ids
        if not DaraCore.is_null(request.return_dynamic_meta):
            query['ReturnDynamicMeta'] = request.return_dynamic_meta
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchGetMedias',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchGetMediasResponse(),
            self.call_api(params, req, runtime)
        )

    async def batch_get_medias_with_options_async(
        self,
        request: main_models.BatchGetMediasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchGetMediasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auth_timeout):
            query['AuthTimeout'] = request.auth_timeout
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.is_public_asset):
            query['IsPublicAsset'] = request.is_public_asset
        if not DaraCore.is_null(request.media_ids):
            query['MediaIds'] = request.media_ids
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.reference_ids):
            query['ReferenceIds'] = request.reference_ids
        if not DaraCore.is_null(request.return_dynamic_meta):
            query['ReturnDynamicMeta'] = request.return_dynamic_meta
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchGetMedias',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchGetMediasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def batch_get_medias(
        self,
        request: main_models.BatchGetMediasRequest,
    ) -> main_models.BatchGetMediasResponse:
        runtime = RuntimeOptions()
        return self.batch_get_medias_with_options(request, runtime)

    async def batch_get_medias_async(
        self,
        request: main_models.BatchGetMediasRequest,
    ) -> main_models.BatchGetMediasResponse:
        runtime = RuntimeOptions()
        return await self.batch_get_medias_with_options_async(request, runtime)

    def batch_get_video_character_replace_jobs_with_options(
        self,
        request: main_models.BatchGetVideoCharacterReplaceJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchGetVideoCharacterReplaceJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_ids):
            query['JobIds'] = request.job_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchGetVideoCharacterReplaceJobs',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchGetVideoCharacterReplaceJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def batch_get_video_character_replace_jobs_with_options_async(
        self,
        request: main_models.BatchGetVideoCharacterReplaceJobsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchGetVideoCharacterReplaceJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_ids):
            query['JobIds'] = request.job_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchGetVideoCharacterReplaceJobs',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchGetVideoCharacterReplaceJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def batch_get_video_character_replace_jobs(
        self,
        request: main_models.BatchGetVideoCharacterReplaceJobsRequest,
    ) -> main_models.BatchGetVideoCharacterReplaceJobsResponse:
        runtime = RuntimeOptions()
        return self.batch_get_video_character_replace_jobs_with_options(request, runtime)

    async def batch_get_video_character_replace_jobs_async(
        self,
        request: main_models.BatchGetVideoCharacterReplaceJobsRequest,
    ) -> main_models.BatchGetVideoCharacterReplaceJobsResponse:
        runtime = RuntimeOptions()
        return await self.batch_get_video_character_replace_jobs_with_options_async(request, runtime)

    def cancel_generation_job_with_options(
        self,
        request: main_models.CancelGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelGenerationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_generation_job_with_options_async(
        self,
        request: main_models.CancelGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelGenerationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_generation_job(
        self,
        request: main_models.CancelGenerationJobRequest,
    ) -> main_models.CancelGenerationJobResponse:
        runtime = RuntimeOptions()
        return self.cancel_generation_job_with_options(request, runtime)

    async def cancel_generation_job_async(
        self,
        request: main_models.CancelGenerationJobRequest,
    ) -> main_models.CancelGenerationJobResponse:
        runtime = RuntimeOptions()
        return await self.cancel_generation_job_with_options_async(request, runtime)

    def create_asset_category_with_options(
        self,
        request: main_models.CreateAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_name):
            query['CategoryName'] = request.category_name
        if not DaraCore.is_null(request.parent_id):
            query['ParentId'] = request.parent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAssetCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_asset_category_with_options_async(
        self,
        request: main_models.CreateAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_name):
            query['CategoryName'] = request.category_name
        if not DaraCore.is_null(request.parent_id):
            query['ParentId'] = request.parent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAssetCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_asset_category(
        self,
        request: main_models.CreateAssetCategoryRequest,
    ) -> main_models.CreateAssetCategoryResponse:
        runtime = RuntimeOptions()
        return self.create_asset_category_with_options(request, runtime)

    async def create_asset_category_async(
        self,
        request: main_models.CreateAssetCategoryRequest,
    ) -> main_models.CreateAssetCategoryResponse:
        runtime = RuntimeOptions()
        return await self.create_asset_category_with_options_async(request, runtime)

    def create_infinite_canvas_with_options(
        self,
        request: main_models.CreateInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cover_url):
            query['CoverUrl'] = request.cover_url
        if not DaraCore.is_null(request.production_id):
            query['ProductionId'] = request.production_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInfiniteCanvasResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_infinite_canvas_with_options_async(
        self,
        request: main_models.CreateInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cover_url):
            query['CoverUrl'] = request.cover_url
        if not DaraCore.is_null(request.production_id):
            query['ProductionId'] = request.production_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateInfiniteCanvasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_infinite_canvas(
        self,
        request: main_models.CreateInfiniteCanvasRequest,
    ) -> main_models.CreateInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return self.create_infinite_canvas_with_options(request, runtime)

    async def create_infinite_canvas_async(
        self,
        request: main_models.CreateInfiniteCanvasRequest,
    ) -> main_models.CreateInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return await self.create_infinite_canvas_with_options_async(request, runtime)

    def create_oss_upload_with_options(
        self,
        request: main_models.CreateOssUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateOssUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.credential_type):
            query['CredentialType'] = request.credential_type
        if not DaraCore.is_null(request.file_ext):
            query['FileExt'] = request.file_ext
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        if not DaraCore.is_null(request.target_bucket):
            query['TargetBucket'] = request.target_bucket
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateOssUpload',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOssUploadResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_oss_upload_with_options_async(
        self,
        request: main_models.CreateOssUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateOssUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.credential_type):
            query['CredentialType'] = request.credential_type
        if not DaraCore.is_null(request.file_ext):
            query['FileExt'] = request.file_ext
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        if not DaraCore.is_null(request.target_bucket):
            query['TargetBucket'] = request.target_bucket
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateOssUpload',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateOssUploadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_oss_upload(
        self,
        request: main_models.CreateOssUploadRequest,
    ) -> main_models.CreateOssUploadResponse:
        runtime = RuntimeOptions()
        return self.create_oss_upload_with_options(request, runtime)

    async def create_oss_upload_async(
        self,
        request: main_models.CreateOssUploadRequest,
    ) -> main_models.CreateOssUploadResponse:
        runtime = RuntimeOptions()
        return await self.create_oss_upload_with_options_async(request, runtime)

    def create_project_with_options(
        self,
        request: main_models.CreateProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_project_with_options_async(
        self,
        request: main_models.CreateProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.create_project_with_options(request, runtime)

    async def create_project_async(
        self,
        request: main_models.CreateProjectRequest,
    ) -> main_models.CreateProjectResponse:
        runtime = RuntimeOptions()
        return await self.create_project_with_options_async(request, runtime)

    def create_storyboard_with_options(
        self,
        request: main_models.CreateStoryboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateStoryboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.custom_params):
            query['CustomParams'] = request.custom_params
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.script_type):
            query['ScriptType'] = request.script_type
        if not DaraCore.is_null(request.script_url):
            query['ScriptUrl'] = request.script_url
        if not DaraCore.is_null(request.storyboard_type):
            query['StoryboardType'] = request.storyboard_type
        if not DaraCore.is_null(request.style):
            query['Style'] = request.style
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.video_model):
            query['VideoModel'] = request.video_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateStoryboard',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateStoryboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_storyboard_with_options_async(
        self,
        request: main_models.CreateStoryboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateStoryboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.custom_params):
            query['CustomParams'] = request.custom_params
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.script_type):
            query['ScriptType'] = request.script_type
        if not DaraCore.is_null(request.script_url):
            query['ScriptUrl'] = request.script_url
        if not DaraCore.is_null(request.storyboard_type):
            query['StoryboardType'] = request.storyboard_type
        if not DaraCore.is_null(request.style):
            query['Style'] = request.style
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.video_model):
            query['VideoModel'] = request.video_model
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateStoryboard',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateStoryboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_storyboard(
        self,
        request: main_models.CreateStoryboardRequest,
    ) -> main_models.CreateStoryboardResponse:
        runtime = RuntimeOptions()
        return self.create_storyboard_with_options(request, runtime)

    async def create_storyboard_async(
        self,
        request: main_models.CreateStoryboardRequest,
    ) -> main_models.CreateStoryboardResponse:
        runtime = RuntimeOptions()
        return await self.create_storyboard_with_options_async(request, runtime)

    def create_upload_media_with_options(
        self,
        request: main_models.CreateUploadMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateUploadMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.credential_type):
            query['CredentialType'] = request.credential_type
        if not DaraCore.is_null(request.entity_id):
            query['EntityId'] = request.entity_id
        if not DaraCore.is_null(request.file_info):
            query['FileInfo'] = request.file_info
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.media_meta_data):
            query['MediaMetaData'] = request.media_meta_data
        if not DaraCore.is_null(request.overwrite):
            query['Overwrite'] = request.overwrite
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.storage_location):
            query['StorageLocation'] = request.storage_location
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateUploadMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateUploadMediaResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_upload_media_with_options_async(
        self,
        request: main_models.CreateUploadMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateUploadMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.credential_type):
            query['CredentialType'] = request.credential_type
        if not DaraCore.is_null(request.entity_id):
            query['EntityId'] = request.entity_id
        if not DaraCore.is_null(request.file_info):
            query['FileInfo'] = request.file_info
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.media_meta_data):
            query['MediaMetaData'] = request.media_meta_data
        if not DaraCore.is_null(request.overwrite):
            query['Overwrite'] = request.overwrite
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.storage_location):
            query['StorageLocation'] = request.storage_location
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateUploadMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateUploadMediaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_upload_media(
        self,
        request: main_models.CreateUploadMediaRequest,
    ) -> main_models.CreateUploadMediaResponse:
        runtime = RuntimeOptions()
        return self.create_upload_media_with_options(request, runtime)

    async def create_upload_media_async(
        self,
        request: main_models.CreateUploadMediaRequest,
    ) -> main_models.CreateUploadMediaResponse:
        runtime = RuntimeOptions()
        return await self.create_upload_media_with_options_async(request, runtime)

    def create_workspace_with_options(
        self,
        request: main_models.CreateWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.user_count_limit):
            query['UserCountLimit'] = request.user_count_limit
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspace',
            version = '2026-07-07',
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
        request: main_models.CreateWorkspaceRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.user_count_limit):
            query['UserCountLimit'] = request.user_count_limit
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspace',
            version = '2026-07-07',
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

    def delete_asset_category_with_options(
        self,
        request: main_models.DeleteAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAssetCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_asset_category_with_options_async(
        self,
        request: main_models.DeleteAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAssetCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_asset_category(
        self,
        request: main_models.DeleteAssetCategoryRequest,
    ) -> main_models.DeleteAssetCategoryResponse:
        runtime = RuntimeOptions()
        return self.delete_asset_category_with_options(request, runtime)

    async def delete_asset_category_async(
        self,
        request: main_models.DeleteAssetCategoryRequest,
    ) -> main_models.DeleteAssetCategoryResponse:
        runtime = RuntimeOptions()
        return await self.delete_asset_category_with_options_async(request, runtime)

    def delete_infinite_canvas_with_options(
        self,
        request: main_models.DeleteInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.canvas_id):
            query['CanvasId'] = request.canvas_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteInfiniteCanvasResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_infinite_canvas_with_options_async(
        self,
        request: main_models.DeleteInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.canvas_id):
            query['CanvasId'] = request.canvas_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteInfiniteCanvasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_infinite_canvas(
        self,
        request: main_models.DeleteInfiniteCanvasRequest,
    ) -> main_models.DeleteInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return self.delete_infinite_canvas_with_options(request, runtime)

    async def delete_infinite_canvas_async(
        self,
        request: main_models.DeleteInfiniteCanvasRequest,
    ) -> main_models.DeleteInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return await self.delete_infinite_canvas_with_options_async(request, runtime)

    def delete_medias_with_options(
        self,
        request: main_models.DeleteMediasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMediasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.delete_physical_files):
            query['DeletePhysicalFiles'] = request.delete_physical_files
        if not DaraCore.is_null(request.input_urls):
            query['InputURLs'] = request.input_urls
        if not DaraCore.is_null(request.media_ids):
            query['MediaIds'] = request.media_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMedias',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMediasResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_medias_with_options_async(
        self,
        request: main_models.DeleteMediasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteMediasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.delete_physical_files):
            query['DeletePhysicalFiles'] = request.delete_physical_files
        if not DaraCore.is_null(request.input_urls):
            query['InputURLs'] = request.input_urls
        if not DaraCore.is_null(request.media_ids):
            query['MediaIds'] = request.media_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteMedias',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteMediasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_medias(
        self,
        request: main_models.DeleteMediasRequest,
    ) -> main_models.DeleteMediasResponse:
        runtime = RuntimeOptions()
        return self.delete_medias_with_options(request, runtime)

    async def delete_medias_async(
        self,
        request: main_models.DeleteMediasRequest,
    ) -> main_models.DeleteMediasResponse:
        runtime = RuntimeOptions()
        return await self.delete_medias_with_options_async(request, runtime)

    def delete_project_with_options(
        self,
        request: main_models.DeleteProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_project_with_options_async(
        self,
        request: main_models.DeleteProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_project(
        self,
        request: main_models.DeleteProjectRequest,
    ) -> main_models.DeleteProjectResponse:
        runtime = RuntimeOptions()
        return self.delete_project_with_options(request, runtime)

    async def delete_project_async(
        self,
        request: main_models.DeleteProjectRequest,
    ) -> main_models.DeleteProjectResponse:
        runtime = RuntimeOptions()
        return await self.delete_project_with_options_async(request, runtime)

    def generate_yike_login_token_with_options(
        self,
        request: main_models.GenerateYikeLoginTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateYikeLoginTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auto_create_production):
            query['AutoCreateProduction'] = request.auto_create_production
        if not DaraCore.is_null(request.expires):
            query['Expires'] = request.expires
        if not DaraCore.is_null(request.nick_name):
            query['NickName'] = request.nick_name
        if not DaraCore.is_null(request.production_auth):
            query['ProductionAuth'] = request.production_auth
        if not DaraCore.is_null(request.sub_user_credit):
            query['SubUserCredit'] = request.sub_user_credit
        if not DaraCore.is_null(request.tenant):
            query['Tenant'] = request.tenant
        if not DaraCore.is_null(request.user_name):
            query['UserName'] = request.user_name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateYikeLoginToken',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateYikeLoginTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def generate_yike_login_token_with_options_async(
        self,
        request: main_models.GenerateYikeLoginTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateYikeLoginTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auto_create_production):
            query['AutoCreateProduction'] = request.auto_create_production
        if not DaraCore.is_null(request.expires):
            query['Expires'] = request.expires
        if not DaraCore.is_null(request.nick_name):
            query['NickName'] = request.nick_name
        if not DaraCore.is_null(request.production_auth):
            query['ProductionAuth'] = request.production_auth
        if not DaraCore.is_null(request.sub_user_credit):
            query['SubUserCredit'] = request.sub_user_credit
        if not DaraCore.is_null(request.tenant):
            query['Tenant'] = request.tenant
        if not DaraCore.is_null(request.user_name):
            query['UserName'] = request.user_name
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateYikeLoginToken',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateYikeLoginTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def generate_yike_login_token(
        self,
        request: main_models.GenerateYikeLoginTokenRequest,
    ) -> main_models.GenerateYikeLoginTokenResponse:
        runtime = RuntimeOptions()
        return self.generate_yike_login_token_with_options(request, runtime)

    async def generate_yike_login_token_async(
        self,
        request: main_models.GenerateYikeLoginTokenRequest,
    ) -> main_models.GenerateYikeLoginTokenResponse:
        runtime = RuntimeOptions()
        return await self.generate_yike_login_token_with_options_async(request, runtime)

    def get_aiapp_job_with_options(
        self,
        request: main_models.GetAIAppJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAIAppJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.only_outputs):
            query['OnlyOutputs'] = request.only_outputs
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAIAppJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAIAppJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_aiapp_job_with_options_async(
        self,
        request: main_models.GetAIAppJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAIAppJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.only_outputs):
            query['OnlyOutputs'] = request.only_outputs
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAIAppJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAIAppJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_aiapp_job(
        self,
        request: main_models.GetAIAppJobRequest,
    ) -> main_models.GetAIAppJobResponse:
        runtime = RuntimeOptions()
        return self.get_aiapp_job_with_options(request, runtime)

    async def get_aiapp_job_async(
        self,
        request: main_models.GetAIAppJobRequest,
    ) -> main_models.GetAIAppJobResponse:
        runtime = RuntimeOptions()
        return await self.get_aiapp_job_with_options_async(request, runtime)

    def get_agent_job_with_options(
        self,
        request: main_models.GetAgentJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_agent_job_with_options_async(
        self,
        request: main_models.GetAgentJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAgentJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAgentJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAgentJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_agent_job(
        self,
        request: main_models.GetAgentJobRequest,
    ) -> main_models.GetAgentJobResponse:
        runtime = RuntimeOptions()
        return self.get_agent_job_with_options(request, runtime)

    async def get_agent_job_async(
        self,
        request: main_models.GetAgentJobRequest,
    ) -> main_models.GetAgentJobResponse:
        runtime = RuntimeOptions()
        return await self.get_agent_job_with_options_async(request, runtime)

    def get_asset_category_with_options(
        self,
        request: main_models.GetAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAssetCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_asset_category_with_options_async(
        self,
        request: main_models.GetAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAssetCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_asset_category(
        self,
        request: main_models.GetAssetCategoryRequest,
    ) -> main_models.GetAssetCategoryResponse:
        runtime = RuntimeOptions()
        return self.get_asset_category_with_options(request, runtime)

    async def get_asset_category_async(
        self,
        request: main_models.GetAssetCategoryRequest,
    ) -> main_models.GetAssetCategoryResponse:
        runtime = RuntimeOptions()
        return await self.get_asset_category_with_options_async(request, runtime)

    def get_image_generation_job_with_options(
        self,
        request: main_models.GetImageGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImageGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageGenerationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_image_generation_job_with_options_async(
        self,
        request: main_models.GetImageGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetImageGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetImageGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetImageGenerationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_image_generation_job(
        self,
        request: main_models.GetImageGenerationJobRequest,
    ) -> main_models.GetImageGenerationJobResponse:
        runtime = RuntimeOptions()
        return self.get_image_generation_job_with_options(request, runtime)

    async def get_image_generation_job_async(
        self,
        request: main_models.GetImageGenerationJobRequest,
    ) -> main_models.GetImageGenerationJobResponse:
        runtime = RuntimeOptions()
        return await self.get_image_generation_job_with_options_async(request, runtime)

    def get_infinite_canvas_with_options(
        self,
        request: main_models.GetInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.canvas_id):
            query['CanvasId'] = request.canvas_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetInfiniteCanvasResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_infinite_canvas_with_options_async(
        self,
        request: main_models.GetInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.canvas_id):
            query['CanvasId'] = request.canvas_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetInfiniteCanvasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_infinite_canvas(
        self,
        request: main_models.GetInfiniteCanvasRequest,
    ) -> main_models.GetInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return self.get_infinite_canvas_with_options(request, runtime)

    async def get_infinite_canvas_async(
        self,
        request: main_models.GetInfiniteCanvasRequest,
    ) -> main_models.GetInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return await self.get_infinite_canvas_with_options_async(request, runtime)

    def get_media_with_options(
        self,
        request: main_models.GetMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auth_timeout):
            query['AuthTimeout'] = request.auth_timeout
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.input_url):
            query['InputURL'] = request.input_url
        if not DaraCore.is_null(request.is_public_asset):
            query['IsPublicAsset'] = request.is_public_asset
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.reference_id):
            query['ReferenceId'] = request.reference_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMediaResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_media_with_options_async(
        self,
        request: main_models.GetMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auth_timeout):
            query['AuthTimeout'] = request.auth_timeout
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.input_url):
            query['InputURL'] = request.input_url
        if not DaraCore.is_null(request.is_public_asset):
            query['IsPublicAsset'] = request.is_public_asset
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.reference_id):
            query['ReferenceId'] = request.reference_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMediaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_media(
        self,
        request: main_models.GetMediaRequest,
    ) -> main_models.GetMediaResponse:
        runtime = RuntimeOptions()
        return self.get_media_with_options(request, runtime)

    async def get_media_async(
        self,
        request: main_models.GetMediaRequest,
    ) -> main_models.GetMediaResponse:
        runtime = RuntimeOptions()
        return await self.get_media_with_options_async(request, runtime)

    def get_media_comprehension_job_with_options(
        self,
        request: main_models.GetMediaComprehensionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMediaComprehensionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMediaComprehensionJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMediaComprehensionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_media_comprehension_job_with_options_async(
        self,
        request: main_models.GetMediaComprehensionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMediaComprehensionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMediaComprehensionJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMediaComprehensionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_media_comprehension_job(
        self,
        request: main_models.GetMediaComprehensionJobRequest,
    ) -> main_models.GetMediaComprehensionJobResponse:
        runtime = RuntimeOptions()
        return self.get_media_comprehension_job_with_options(request, runtime)

    async def get_media_comprehension_job_async(
        self,
        request: main_models.GetMediaComprehensionJobRequest,
    ) -> main_models.GetMediaComprehensionJobResponse:
        runtime = RuntimeOptions()
        return await self.get_media_comprehension_job_with_options_async(request, runtime)

    def get_montage_job_with_options(
        self,
        request: main_models.GetMontageJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMontageJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMontageJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMontageJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_montage_job_with_options_async(
        self,
        request: main_models.GetMontageJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMontageJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMontageJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMontageJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_montage_job(
        self,
        request: main_models.GetMontageJobRequest,
    ) -> main_models.GetMontageJobResponse:
        runtime = RuntimeOptions()
        return self.get_montage_job_with_options(request, runtime)

    async def get_montage_job_async(
        self,
        request: main_models.GetMontageJobRequest,
    ) -> main_models.GetMontageJobResponse:
        runtime = RuntimeOptions()
        return await self.get_montage_job_with_options_async(request, runtime)

    def get_project_with_options(
        self,
        request: main_models.GetProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_project_with_options_async(
        self,
        request: main_models.GetProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_project(
        self,
        request: main_models.GetProjectRequest,
    ) -> main_models.GetProjectResponse:
        runtime = RuntimeOptions()
        return self.get_project_with_options(request, runtime)

    async def get_project_async(
        self,
        request: main_models.GetProjectRequest,
    ) -> main_models.GetProjectResponse:
        runtime = RuntimeOptions()
        return await self.get_project_with_options_async(request, runtime)

    def get_storyboard_with_options(
        self,
        request: main_models.GetStoryboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStoryboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStoryboard',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStoryboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storyboard_with_options_async(
        self,
        request: main_models.GetStoryboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStoryboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStoryboard',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStoryboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storyboard(
        self,
        request: main_models.GetStoryboardRequest,
    ) -> main_models.GetStoryboardResponse:
        runtime = RuntimeOptions()
        return self.get_storyboard_with_options(request, runtime)

    async def get_storyboard_async(
        self,
        request: main_models.GetStoryboardRequest,
    ) -> main_models.GetStoryboardResponse:
        runtime = RuntimeOptions()
        return await self.get_storyboard_with_options_async(request, runtime)

    def get_storyboard_task_status_with_options(
        self,
        request: main_models.GetStoryboardTaskStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStoryboardTaskStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStoryboardTaskStatus',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStoryboardTaskStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_storyboard_task_status_with_options_async(
        self,
        request: main_models.GetStoryboardTaskStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetStoryboardTaskStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetStoryboardTaskStatus',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetStoryboardTaskStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_storyboard_task_status(
        self,
        request: main_models.GetStoryboardTaskStatusRequest,
    ) -> main_models.GetStoryboardTaskStatusResponse:
        runtime = RuntimeOptions()
        return self.get_storyboard_task_status_with_options(request, runtime)

    async def get_storyboard_task_status_async(
        self,
        request: main_models.GetStoryboardTaskStatusRequest,
    ) -> main_models.GetStoryboardTaskStatusResponse:
        runtime = RuntimeOptions()
        return await self.get_storyboard_task_status_with_options_async(request, runtime)

    def get_video_character_replace_job_with_options(
        self,
        request: main_models.GetVideoCharacterReplaceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoCharacterReplaceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoCharacterReplaceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoCharacterReplaceJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_character_replace_job_with_options_async(
        self,
        request: main_models.GetVideoCharacterReplaceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoCharacterReplaceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoCharacterReplaceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoCharacterReplaceJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_character_replace_job(
        self,
        request: main_models.GetVideoCharacterReplaceJobRequest,
    ) -> main_models.GetVideoCharacterReplaceJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_character_replace_job_with_options(request, runtime)

    async def get_video_character_replace_job_async(
        self,
        request: main_models.GetVideoCharacterReplaceJobRequest,
    ) -> main_models.GetVideoCharacterReplaceJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_character_replace_job_with_options_async(request, runtime)

    def get_video_creative_generation_job_with_options(
        self,
        request: main_models.GetVideoCreativeGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoCreativeGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoCreativeGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoCreativeGenerationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_creative_generation_job_with_options_async(
        self,
        request: main_models.GetVideoCreativeGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoCreativeGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoCreativeGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoCreativeGenerationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_creative_generation_job(
        self,
        request: main_models.GetVideoCreativeGenerationJobRequest,
    ) -> main_models.GetVideoCreativeGenerationJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_creative_generation_job_with_options(request, runtime)

    async def get_video_creative_generation_job_async(
        self,
        request: main_models.GetVideoCreativeGenerationJobRequest,
    ) -> main_models.GetVideoCreativeGenerationJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_creative_generation_job_with_options_async(request, runtime)

    def get_video_detext_job_with_options(
        self,
        request: main_models.GetVideoDetextJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoDetextJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.job_id):
            body['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoDetextJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoDetextJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_detext_job_with_options_async(
        self,
        request: main_models.GetVideoDetextJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoDetextJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.job_id):
            body['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoDetextJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoDetextJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_detext_job(
        self,
        request: main_models.GetVideoDetextJobRequest,
    ) -> main_models.GetVideoDetextJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_detext_job_with_options(request, runtime)

    async def get_video_detext_job_async(
        self,
        request: main_models.GetVideoDetextJobRequest,
    ) -> main_models.GetVideoDetextJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_detext_job_with_options_async(request, runtime)

    def get_video_enhance_job_with_options(
        self,
        request: main_models.GetVideoEnhanceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoEnhanceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoEnhanceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoEnhanceJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_enhance_job_with_options_async(
        self,
        request: main_models.GetVideoEnhanceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoEnhanceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoEnhanceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoEnhanceJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_enhance_job(
        self,
        request: main_models.GetVideoEnhanceJobRequest,
    ) -> main_models.GetVideoEnhanceJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_enhance_job_with_options(request, runtime)

    async def get_video_enhance_job_async(
        self,
        request: main_models.GetVideoEnhanceJobRequest,
    ) -> main_models.GetVideoEnhanceJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_enhance_job_with_options_async(request, runtime)

    def get_video_generation_job_with_options(
        self,
        request: main_models.GetVideoGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoGenerationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_generation_job_with_options_async(
        self,
        request: main_models.GetVideoGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoGenerationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_generation_job(
        self,
        request: main_models.GetVideoGenerationJobRequest,
    ) -> main_models.GetVideoGenerationJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_generation_job_with_options(request, runtime)

    async def get_video_generation_job_async(
        self,
        request: main_models.GetVideoGenerationJobRequest,
    ) -> main_models.GetVideoGenerationJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_generation_job_with_options_async(request, runtime)

    def get_video_remake_render_job_with_options(
        self,
        request: main_models.GetVideoRemakeRenderJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoRemakeRenderJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoRemakeRenderJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoRemakeRenderJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_remake_render_job_with_options_async(
        self,
        request: main_models.GetVideoRemakeRenderJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoRemakeRenderJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoRemakeRenderJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoRemakeRenderJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_remake_render_job(
        self,
        request: main_models.GetVideoRemakeRenderJobRequest,
    ) -> main_models.GetVideoRemakeRenderJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_remake_render_job_with_options(request, runtime)

    async def get_video_remake_render_job_async(
        self,
        request: main_models.GetVideoRemakeRenderJobRequest,
    ) -> main_models.GetVideoRemakeRenderJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_remake_render_job_with_options_async(request, runtime)

    def get_video_translation_job_with_options(
        self,
        request: main_models.GetVideoTranslationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoTranslationJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.job_id):
            body['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoTranslationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoTranslationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_translation_job_with_options_async(
        self,
        request: main_models.GetVideoTranslationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoTranslationJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.job_id):
            body['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoTranslationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoTranslationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_translation_job(
        self,
        request: main_models.GetVideoTranslationJobRequest,
    ) -> main_models.GetVideoTranslationJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_translation_job_with_options(request, runtime)

    async def get_video_translation_job_async(
        self,
        request: main_models.GetVideoTranslationJobRequest,
    ) -> main_models.GetVideoTranslationJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_translation_job_with_options_async(request, runtime)

    def get_yike_account_credit_with_options(
        self,
        request: main_models.GetYikeAccountCreditRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetYikeAccountCreditResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetYikeAccountCredit',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetYikeAccountCreditResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_yike_account_credit_with_options_async(
        self,
        request: main_models.GetYikeAccountCreditRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetYikeAccountCreditResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetYikeAccountCredit',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetYikeAccountCreditResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_yike_account_credit(
        self,
        request: main_models.GetYikeAccountCreditRequest,
    ) -> main_models.GetYikeAccountCreditResponse:
        runtime = RuntimeOptions()
        return self.get_yike_account_credit_with_options(request, runtime)

    async def get_yike_account_credit_async(
        self,
        request: main_models.GetYikeAccountCreditRequest,
    ) -> main_models.GetYikeAccountCreditResponse:
        runtime = RuntimeOptions()
        return await self.get_yike_account_credit_with_options_async(request, runtime)

    def get_yike_job_credit_with_options(
        self,
        request: main_models.GetYikeJobCreditRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetYikeJobCreditResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.job_id):
            body['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetYikeJobCredit',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetYikeJobCreditResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_yike_job_credit_with_options_async(
        self,
        request: main_models.GetYikeJobCreditRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetYikeJobCreditResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.job_id):
            body['JobId'] = request.job_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GetYikeJobCredit',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetYikeJobCreditResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_yike_job_credit(
        self,
        request: main_models.GetYikeJobCreditRequest,
    ) -> main_models.GetYikeJobCreditResponse:
        runtime = RuntimeOptions()
        return self.get_yike_job_credit_with_options(request, runtime)

    async def get_yike_job_credit_async(
        self,
        request: main_models.GetYikeJobCreditRequest,
    ) -> main_models.GetYikeJobCreditResponse:
        runtime = RuntimeOptions()
        return await self.get_yike_job_credit_with_options_async(request, runtime)

    def import_media_with_options(
        self,
        request: main_models.ImportMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImportMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.cover_url):
            query['CoverURL'] = request.cover_url
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.dynamic_meta_data):
            query['DynamicMetaData'] = request.dynamic_meta_data
        if not DaraCore.is_null(request.entity_id):
            query['EntityId'] = request.entity_id
        if not DaraCore.is_null(request.import_source):
            query['ImportSource'] = request.import_source
        if not DaraCore.is_null(request.input_url):
            query['InputURL'] = request.input_url
        if not DaraCore.is_null(request.media_tags):
            query['MediaTags'] = request.media_tags
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.overwrite):
            query['Overwrite'] = request.overwrite
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.reference_id):
            query['ReferenceId'] = request.reference_id
        if not DaraCore.is_null(request.register_config):
            query['RegisterConfig'] = request.register_config
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.yike_asset_config):
            query['YikeAssetConfig'] = request.yike_asset_config
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImportMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImportMediaResponse(),
            self.call_api(params, req, runtime)
        )

    async def import_media_with_options_async(
        self,
        request: main_models.ImportMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ImportMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.cover_url):
            query['CoverURL'] = request.cover_url
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.dynamic_meta_data):
            query['DynamicMetaData'] = request.dynamic_meta_data
        if not DaraCore.is_null(request.entity_id):
            query['EntityId'] = request.entity_id
        if not DaraCore.is_null(request.import_source):
            query['ImportSource'] = request.import_source
        if not DaraCore.is_null(request.input_url):
            query['InputURL'] = request.input_url
        if not DaraCore.is_null(request.media_tags):
            query['MediaTags'] = request.media_tags
        if not DaraCore.is_null(request.media_type):
            query['MediaType'] = request.media_type
        if not DaraCore.is_null(request.overwrite):
            query['Overwrite'] = request.overwrite
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.reference_id):
            query['ReferenceId'] = request.reference_id
        if not DaraCore.is_null(request.register_config):
            query['RegisterConfig'] = request.register_config
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.yike_asset_config):
            query['YikeAssetConfig'] = request.yike_asset_config
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ImportMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ImportMediaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def import_media(
        self,
        request: main_models.ImportMediaRequest,
    ) -> main_models.ImportMediaResponse:
        runtime = RuntimeOptions()
        return self.import_media_with_options(request, runtime)

    async def import_media_async(
        self,
        request: main_models.ImportMediaRequest,
    ) -> main_models.ImportMediaResponse:
        runtime = RuntimeOptions()
        return await self.import_media_with_options_async(request, runtime)

    def list_asset_categories_with_options(
        self,
        request: main_models.ListAssetCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAssetCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAssetCategories',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAssetCategoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_asset_categories_with_options_async(
        self,
        request: main_models.ListAssetCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAssetCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAssetCategories',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAssetCategoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_asset_categories(
        self,
        request: main_models.ListAssetCategoriesRequest,
    ) -> main_models.ListAssetCategoriesResponse:
        runtime = RuntimeOptions()
        return self.list_asset_categories_with_options(request, runtime)

    async def list_asset_categories_async(
        self,
        request: main_models.ListAssetCategoriesRequest,
    ) -> main_models.ListAssetCategoriesResponse:
        runtime = RuntimeOptions()
        return await self.list_asset_categories_with_options_async(request, runtime)

    def list_infinite_canvases_with_options(
        self,
        request: main_models.ListInfiniteCanvasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInfiniteCanvasesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.production_id):
            query['ProductionId'] = request.production_id
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListInfiniteCanvases',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInfiniteCanvasesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_infinite_canvases_with_options_async(
        self,
        request: main_models.ListInfiniteCanvasesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListInfiniteCanvasesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.production_id):
            query['ProductionId'] = request.production_id
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListInfiniteCanvases',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListInfiniteCanvasesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_infinite_canvases(
        self,
        request: main_models.ListInfiniteCanvasesRequest,
    ) -> main_models.ListInfiniteCanvasesResponse:
        runtime = RuntimeOptions()
        return self.list_infinite_canvases_with_options(request, runtime)

    async def list_infinite_canvases_async(
        self,
        request: main_models.ListInfiniteCanvasesRequest,
    ) -> main_models.ListInfiniteCanvasesResponse:
        runtime = RuntimeOptions()
        return await self.list_infinite_canvases_with_options_async(request, runtime)

    def list_media_folders_with_options(
        self,
        request: main_models.ListMediaFoldersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListMediaFoldersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.production_id):
            query['ProductionId'] = request.production_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMediaFolders',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMediaFoldersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_media_folders_with_options_async(
        self,
        request: main_models.ListMediaFoldersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListMediaFoldersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.production_id):
            query['ProductionId'] = request.production_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMediaFolders',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMediaFoldersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_media_folders(
        self,
        request: main_models.ListMediaFoldersRequest,
    ) -> main_models.ListMediaFoldersResponse:
        runtime = RuntimeOptions()
        return self.list_media_folders_with_options(request, runtime)

    async def list_media_folders_async(
        self,
        request: main_models.ListMediaFoldersRequest,
    ) -> main_models.ListMediaFoldersResponse:
        runtime = RuntimeOptions()
        return await self.list_media_folders_with_options_async(request, runtime)

    def list_projects_with_options(
        self,
        request: main_models.ListProjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjects',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_projects_with_options_async(
        self,
        request: main_models.ListProjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListProjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProjects',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.list_projects_with_options(request, runtime)

    async def list_projects_async(
        self,
        request: main_models.ListProjectsRequest,
    ) -> main_models.ListProjectsResponse:
        runtime = RuntimeOptions()
        return await self.list_projects_with_options_async(request, runtime)

    def list_workspaces_with_options(
        self,
        request: main_models.ListWorkspacesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspacesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2026-07-07',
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
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2026-07-07',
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

    def precheck_video_character_replace_job_with_options(
        self,
        request: main_models.PrecheckVideoCharacterReplaceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PrecheckVideoCharacterReplaceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_params):
            query['AppParams'] = request.app_params
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PrecheckVideoCharacterReplaceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PrecheckVideoCharacterReplaceJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def precheck_video_character_replace_job_with_options_async(
        self,
        request: main_models.PrecheckVideoCharacterReplaceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.PrecheckVideoCharacterReplaceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_params):
            query['AppParams'] = request.app_params
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PrecheckVideoCharacterReplaceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PrecheckVideoCharacterReplaceJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def precheck_video_character_replace_job(
        self,
        request: main_models.PrecheckVideoCharacterReplaceJobRequest,
    ) -> main_models.PrecheckVideoCharacterReplaceJobResponse:
        runtime = RuntimeOptions()
        return self.precheck_video_character_replace_job_with_options(request, runtime)

    async def precheck_video_character_replace_job_async(
        self,
        request: main_models.PrecheckVideoCharacterReplaceJobRequest,
    ) -> main_models.PrecheckVideoCharacterReplaceJobResponse:
        runtime = RuntimeOptions()
        return await self.precheck_video_character_replace_job_with_options_async(request, runtime)

    def search_media_with_options(
        self,
        request: main_models.SearchMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SearchMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.is_public_asset):
            query['IsPublicAsset'] = request.is_public_asset
        if not DaraCore.is_null(request.match):
            query['Match'] = request.match
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.scroll_token):
            query['ScrollToken'] = request.scroll_token
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SearchMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SearchMediaResponse(),
            self.call_api(params, req, runtime)
        )

    async def search_media_with_options_async(
        self,
        request: main_models.SearchMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SearchMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.is_public_asset):
            query['IsPublicAsset'] = request.is_public_asset
        if not DaraCore.is_null(request.match):
            query['Match'] = request.match
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.scroll_token):
            query['ScrollToken'] = request.scroll_token
        if not DaraCore.is_null(request.sort_by):
            query['SortBy'] = request.sort_by
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SearchMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SearchMediaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def search_media(
        self,
        request: main_models.SearchMediaRequest,
    ) -> main_models.SearchMediaResponse:
        runtime = RuntimeOptions()
        return self.search_media_with_options(request, runtime)

    async def search_media_async(
        self,
        request: main_models.SearchMediaRequest,
    ) -> main_models.SearchMediaResponse:
        runtime = RuntimeOptions()
        return await self.search_media_with_options_async(request, runtime)

    def submit_aiapp_job_with_options(
        self,
        request: main_models.SubmitAIAppJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAIAppJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        body = {}
        if not DaraCore.is_null(request.inputs):
            body['Inputs'] = request.inputs
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAIAppJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAIAppJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_aiapp_job_with_options_async(
        self,
        request: main_models.SubmitAIAppJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAIAppJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_version):
            query['AppVersion'] = request.app_version
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        body = {}
        if not DaraCore.is_null(request.inputs):
            body['Inputs'] = request.inputs
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAIAppJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAIAppJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_aiapp_job(
        self,
        request: main_models.SubmitAIAppJobRequest,
    ) -> main_models.SubmitAIAppJobResponse:
        runtime = RuntimeOptions()
        return self.submit_aiapp_job_with_options(request, runtime)

    async def submit_aiapp_job_async(
        self,
        request: main_models.SubmitAIAppJobRequest,
    ) -> main_models.SubmitAIAppJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_aiapp_job_with_options_async(request, runtime)

    def submit_agent_job_with_options(
        self,
        request: main_models.SubmitAgentJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAgentJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.notify_url):
            query['NotifyUrl'] = request.notify_url
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.skill):
            query['Skill'] = request.skill
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAgentJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAgentJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_agent_job_with_options_async(
        self,
        request: main_models.SubmitAgentJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAgentJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.notify_url):
            query['NotifyUrl'] = request.notify_url
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.skill):
            query['Skill'] = request.skill
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAgentJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAgentJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_agent_job(
        self,
        request: main_models.SubmitAgentJobRequest,
    ) -> main_models.SubmitAgentJobResponse:
        runtime = RuntimeOptions()
        return self.submit_agent_job_with_options(request, runtime)

    async def submit_agent_job_async(
        self,
        request: main_models.SubmitAgentJobRequest,
    ) -> main_models.SubmitAgentJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_agent_job_with_options_async(request, runtime)

    def submit_image_generation_job_with_options(
        self,
        request: main_models.SubmitImageGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitImageGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            query['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.n):
            query['N'] = request.n
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitImageGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitImageGenerationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_image_generation_job_with_options_async(
        self,
        request: main_models.SubmitImageGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitImageGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            query['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.n):
            query['N'] = request.n
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitImageGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitImageGenerationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_image_generation_job(
        self,
        request: main_models.SubmitImageGenerationJobRequest,
    ) -> main_models.SubmitImageGenerationJobResponse:
        runtime = RuntimeOptions()
        return self.submit_image_generation_job_with_options(request, runtime)

    async def submit_image_generation_job_async(
        self,
        request: main_models.SubmitImageGenerationJobRequest,
    ) -> main_models.SubmitImageGenerationJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_image_generation_job_with_options_async(request, runtime)

    def submit_media_comprehension_job_with_options(
        self,
        request: main_models.SubmitMediaComprehensionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitMediaComprehensionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_params):
            query['JobParams'] = request.job_params
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitMediaComprehensionJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitMediaComprehensionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_media_comprehension_job_with_options_async(
        self,
        request: main_models.SubmitMediaComprehensionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitMediaComprehensionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_params):
            query['JobParams'] = request.job_params
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitMediaComprehensionJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitMediaComprehensionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_media_comprehension_job(
        self,
        request: main_models.SubmitMediaComprehensionJobRequest,
    ) -> main_models.SubmitMediaComprehensionJobResponse:
        runtime = RuntimeOptions()
        return self.submit_media_comprehension_job_with_options(request, runtime)

    async def submit_media_comprehension_job_async(
        self,
        request: main_models.SubmitMediaComprehensionJobRequest,
    ) -> main_models.SubmitMediaComprehensionJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_media_comprehension_job_with_options_async(request, runtime)

    def submit_montage_job_with_options(
        self,
        request: main_models.SubmitMontageJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitMontageJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitMontageJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitMontageJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_montage_job_with_options_async(
        self,
        request: main_models.SubmitMontageJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitMontageJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.config):
            query['Config'] = request.config
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitMontageJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitMontageJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_montage_job(
        self,
        request: main_models.SubmitMontageJobRequest,
    ) -> main_models.SubmitMontageJobResponse:
        runtime = RuntimeOptions()
        return self.submit_montage_job_with_options(request, runtime)

    async def submit_montage_job_async(
        self,
        request: main_models.SubmitMontageJobRequest,
    ) -> main_models.SubmitMontageJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_montage_job_with_options_async(request, runtime)

    def submit_storyboard_compose_with_options(
        self,
        request: main_models.SubmitStoryboardComposeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardComposeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.compose_params):
            query['ComposeParams'] = request.compose_params
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardCompose',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardComposeResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_storyboard_compose_with_options_async(
        self,
        request: main_models.SubmitStoryboardComposeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardComposeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.compose_params):
            query['ComposeParams'] = request.compose_params
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardCompose',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardComposeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_storyboard_compose(
        self,
        request: main_models.SubmitStoryboardComposeRequest,
    ) -> main_models.SubmitStoryboardComposeResponse:
        runtime = RuntimeOptions()
        return self.submit_storyboard_compose_with_options(request, runtime)

    async def submit_storyboard_compose_async(
        self,
        request: main_models.SubmitStoryboardComposeRequest,
    ) -> main_models.SubmitStoryboardComposeResponse:
        runtime = RuntimeOptions()
        return await self.submit_storyboard_compose_with_options_async(request, runtime)

    def submit_storyboard_material_generate_with_options(
        self,
        request: main_models.SubmitStoryboardMaterialGenerateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardMaterialGenerateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.generate_type):
            query['GenerateType'] = request.generate_type
        if not DaraCore.is_null(request.material_ids):
            query['MaterialIds'] = request.material_ids
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardMaterialGenerate',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardMaterialGenerateResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_storyboard_material_generate_with_options_async(
        self,
        request: main_models.SubmitStoryboardMaterialGenerateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardMaterialGenerateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.generate_type):
            query['GenerateType'] = request.generate_type
        if not DaraCore.is_null(request.material_ids):
            query['MaterialIds'] = request.material_ids
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardMaterialGenerate',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardMaterialGenerateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_storyboard_material_generate(
        self,
        request: main_models.SubmitStoryboardMaterialGenerateRequest,
    ) -> main_models.SubmitStoryboardMaterialGenerateResponse:
        runtime = RuntimeOptions()
        return self.submit_storyboard_material_generate_with_options(request, runtime)

    async def submit_storyboard_material_generate_async(
        self,
        request: main_models.SubmitStoryboardMaterialGenerateRequest,
    ) -> main_models.SubmitStoryboardMaterialGenerateResponse:
        runtime = RuntimeOptions()
        return await self.submit_storyboard_material_generate_with_options_async(request, runtime)

    def submit_storyboard_script_generate_with_options(
        self,
        request: main_models.SubmitStoryboardScriptGenerateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardScriptGenerateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.avatar_portrait):
            query['AvatarPortrait'] = request.avatar_portrait
        if not DaraCore.is_null(request.duration_target_seconds):
            query['DurationTargetSeconds'] = request.duration_target_seconds
        if not DaraCore.is_null(request.enable_avatar):
            query['EnableAvatar'] = request.enable_avatar
        if not DaraCore.is_null(request.overwrite_shots):
            query['OverwriteShots'] = request.overwrite_shots
        if not DaraCore.is_null(request.script_params):
            query['ScriptParams'] = request.script_params
        if not DaraCore.is_null(request.script_type):
            query['ScriptType'] = request.script_type
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        if not DaraCore.is_null(request.text_content):
            query['TextContent'] = request.text_content
        if not DaraCore.is_null(request.text_type):
            query['TextType'] = request.text_type
        if not DaraCore.is_null(request.user_materials):
            query['UserMaterials'] = request.user_materials
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardScriptGenerate',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardScriptGenerateResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_storyboard_script_generate_with_options_async(
        self,
        request: main_models.SubmitStoryboardScriptGenerateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardScriptGenerateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.avatar_portrait):
            query['AvatarPortrait'] = request.avatar_portrait
        if not DaraCore.is_null(request.duration_target_seconds):
            query['DurationTargetSeconds'] = request.duration_target_seconds
        if not DaraCore.is_null(request.enable_avatar):
            query['EnableAvatar'] = request.enable_avatar
        if not DaraCore.is_null(request.overwrite_shots):
            query['OverwriteShots'] = request.overwrite_shots
        if not DaraCore.is_null(request.script_params):
            query['ScriptParams'] = request.script_params
        if not DaraCore.is_null(request.script_type):
            query['ScriptType'] = request.script_type
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        if not DaraCore.is_null(request.text_content):
            query['TextContent'] = request.text_content
        if not DaraCore.is_null(request.text_type):
            query['TextType'] = request.text_type
        if not DaraCore.is_null(request.user_materials):
            query['UserMaterials'] = request.user_materials
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardScriptGenerate',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardScriptGenerateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_storyboard_script_generate(
        self,
        request: main_models.SubmitStoryboardScriptGenerateRequest,
    ) -> main_models.SubmitStoryboardScriptGenerateResponse:
        runtime = RuntimeOptions()
        return self.submit_storyboard_script_generate_with_options(request, runtime)

    async def submit_storyboard_script_generate_async(
        self,
        request: main_models.SubmitStoryboardScriptGenerateRequest,
    ) -> main_models.SubmitStoryboardScriptGenerateResponse:
        runtime = RuntimeOptions()
        return await self.submit_storyboard_script_generate_with_options_async(request, runtime)

    def submit_storyboard_shot_generate_with_options(
        self,
        request: main_models.SubmitStoryboardShotGenerateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardShotGenerateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.params):
            query['Params'] = request.params
        if not DaraCore.is_null(request.shot_ids):
            query['ShotIds'] = request.shot_ids
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardShotGenerate',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardShotGenerateResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_storyboard_shot_generate_with_options_async(
        self,
        request: main_models.SubmitStoryboardShotGenerateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitStoryboardShotGenerateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.mode):
            query['Mode'] = request.mode
        if not DaraCore.is_null(request.params):
            query['Params'] = request.params
        if not DaraCore.is_null(request.shot_ids):
            query['ShotIds'] = request.shot_ids
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitStoryboardShotGenerate',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitStoryboardShotGenerateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_storyboard_shot_generate(
        self,
        request: main_models.SubmitStoryboardShotGenerateRequest,
    ) -> main_models.SubmitStoryboardShotGenerateResponse:
        runtime = RuntimeOptions()
        return self.submit_storyboard_shot_generate_with_options(request, runtime)

    async def submit_storyboard_shot_generate_async(
        self,
        request: main_models.SubmitStoryboardShotGenerateRequest,
    ) -> main_models.SubmitStoryboardShotGenerateResponse:
        runtime = RuntimeOptions()
        return await self.submit_storyboard_shot_generate_with_options_async(request, runtime)

    def submit_video_character_replace_job_with_options(
        self,
        request: main_models.SubmitVideoCharacterReplaceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoCharacterReplaceJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_params):
            body['AppParams'] = request.app_params
        if not DaraCore.is_null(request.folder_id):
            body['FolderId'] = request.folder_id
        if not DaraCore.is_null(request.project_id):
            body['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoCharacterReplaceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoCharacterReplaceJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_character_replace_job_with_options_async(
        self,
        request: main_models.SubmitVideoCharacterReplaceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoCharacterReplaceJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.app_id):
            body['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_params):
            body['AppParams'] = request.app_params
        if not DaraCore.is_null(request.folder_id):
            body['FolderId'] = request.folder_id
        if not DaraCore.is_null(request.project_id):
            body['ProjectId'] = request.project_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoCharacterReplaceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoCharacterReplaceJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_character_replace_job(
        self,
        request: main_models.SubmitVideoCharacterReplaceJobRequest,
    ) -> main_models.SubmitVideoCharacterReplaceJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_character_replace_job_with_options(request, runtime)

    async def submit_video_character_replace_job_async(
        self,
        request: main_models.SubmitVideoCharacterReplaceJobRequest,
    ) -> main_models.SubmitVideoCharacterReplaceJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_character_replace_job_with_options_async(request, runtime)

    def submit_video_creative_generation_job_with_options(
        self,
        request: main_models.SubmitVideoCreativeGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoCreativeGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.avatar_data):
            query['AvatarData'] = request.avatar_data
        if not DaraCore.is_null(request.job_params):
            query['JobParams'] = request.job_params
        if not DaraCore.is_null(request.output_languages):
            query['OutputLanguages'] = request.output_languages
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene_type):
            query['SceneType'] = request.scene_type
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.user_materials):
            query['UserMaterials'] = request.user_materials
        if not DaraCore.is_null(request.with_subtitles):
            query['WithSubtitles'] = request.with_subtitles
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoCreativeGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoCreativeGenerationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_creative_generation_job_with_options_async(
        self,
        request: main_models.SubmitVideoCreativeGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoCreativeGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.avatar_data):
            query['AvatarData'] = request.avatar_data
        if not DaraCore.is_null(request.job_params):
            query['JobParams'] = request.job_params
        if not DaraCore.is_null(request.output_languages):
            query['OutputLanguages'] = request.output_languages
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene_type):
            query['SceneType'] = request.scene_type
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.user_materials):
            query['UserMaterials'] = request.user_materials
        if not DaraCore.is_null(request.with_subtitles):
            query['WithSubtitles'] = request.with_subtitles
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoCreativeGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoCreativeGenerationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_creative_generation_job(
        self,
        request: main_models.SubmitVideoCreativeGenerationJobRequest,
    ) -> main_models.SubmitVideoCreativeGenerationJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_creative_generation_job_with_options(request, runtime)

    async def submit_video_creative_generation_job_async(
        self,
        request: main_models.SubmitVideoCreativeGenerationJobRequest,
    ) -> main_models.SubmitVideoCreativeGenerationJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_creative_generation_job_with_options_async(request, runtime)

    def submit_video_detext_job_with_options(
        self,
        request: main_models.SubmitVideoDetextJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoDetextJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.input):
            body['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            body['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.output):
            body['Output'] = request.output
        if not DaraCore.is_null(request.user_data):
            body['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoDetextJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoDetextJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_detext_job_with_options_async(
        self,
        request: main_models.SubmitVideoDetextJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoDetextJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.input):
            body['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            body['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.output):
            body['Output'] = request.output
        if not DaraCore.is_null(request.user_data):
            body['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoDetextJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoDetextJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_detext_job(
        self,
        request: main_models.SubmitVideoDetextJobRequest,
    ) -> main_models.SubmitVideoDetextJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_detext_job_with_options(request, runtime)

    async def submit_video_detext_job_async(
        self,
        request: main_models.SubmitVideoDetextJobRequest,
    ) -> main_models.SubmitVideoDetextJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_detext_job_with_options_async(request, runtime)

    def submit_video_enhance_job_with_options(
        self,
        request: main_models.SubmitVideoEnhanceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoEnhanceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.height):
            query['Height'] = request.height
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_params):
            query['JobParams'] = request.job_params
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.output):
            query['Output'] = request.output
        if not DaraCore.is_null(request.target_short_edge):
            query['TargetShortEdge'] = request.target_short_edge
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.width):
            query['Width'] = request.width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoEnhanceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoEnhanceJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_enhance_job_with_options_async(
        self,
        request: main_models.SubmitVideoEnhanceJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoEnhanceJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.height):
            query['Height'] = request.height
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_params):
            query['JobParams'] = request.job_params
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.output):
            query['Output'] = request.output
        if not DaraCore.is_null(request.target_short_edge):
            query['TargetShortEdge'] = request.target_short_edge
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        if not DaraCore.is_null(request.width):
            query['Width'] = request.width
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoEnhanceJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoEnhanceJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_enhance_job(
        self,
        request: main_models.SubmitVideoEnhanceJobRequest,
    ) -> main_models.SubmitVideoEnhanceJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_enhance_job_with_options(request, runtime)

    async def submit_video_enhance_job_async(
        self,
        request: main_models.SubmitVideoEnhanceJobRequest,
    ) -> main_models.SubmitVideoEnhanceJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_enhance_job_with_options_async(request, runtime)

    def submit_video_generation_job_with_options(
        self,
        request: main_models.SubmitVideoGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.duration):
            query['Duration'] = request.duration
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            query['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.media_processing):
            query['MediaProcessing'] = request.media_processing
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.n):
            query['N'] = request.n
        if not DaraCore.is_null(request.output):
            query['Output'] = request.output
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoGenerationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_generation_job_with_options_async(
        self,
        request: main_models.SubmitVideoGenerationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoGenerationJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.duration):
            query['Duration'] = request.duration
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            query['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.media_processing):
            query['MediaProcessing'] = request.media_processing
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.n):
            query['N'] = request.n
        if not DaraCore.is_null(request.output):
            query['Output'] = request.output
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.scene):
            query['Scene'] = request.scene
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoGenerationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoGenerationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_generation_job(
        self,
        request: main_models.SubmitVideoGenerationJobRequest,
    ) -> main_models.SubmitVideoGenerationJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_generation_job_with_options(request, runtime)

    async def submit_video_generation_job_async(
        self,
        request: main_models.SubmitVideoGenerationJobRequest,
    ) -> main_models.SubmitVideoGenerationJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_generation_job_with_options_async(request, runtime)

    def submit_video_remake_render_job_with_options(
        self,
        request: main_models.SubmitVideoRemakeRenderJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoRemakeRenderJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.remake_params):
            query['RemakeParams'] = request.remake_params
        if not DaraCore.is_null(request.remake_type):
            query['RemakeType'] = request.remake_type
        if not DaraCore.is_null(request.render_params):
            query['RenderParams'] = request.render_params
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoRemakeRenderJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoRemakeRenderJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_remake_render_job_with_options_async(
        self,
        request: main_models.SubmitVideoRemakeRenderJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoRemakeRenderJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.input):
            query['Input'] = request.input
        if not DaraCore.is_null(request.remake_params):
            query['RemakeParams'] = request.remake_params
        if not DaraCore.is_null(request.remake_type):
            query['RemakeType'] = request.remake_type
        if not DaraCore.is_null(request.render_params):
            query['RenderParams'] = request.render_params
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoRemakeRenderJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoRemakeRenderJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_remake_render_job(
        self,
        request: main_models.SubmitVideoRemakeRenderJobRequest,
    ) -> main_models.SubmitVideoRemakeRenderJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_remake_render_job_with_options(request, runtime)

    async def submit_video_remake_render_job_async(
        self,
        request: main_models.SubmitVideoRemakeRenderJobRequest,
    ) -> main_models.SubmitVideoRemakeRenderJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_remake_render_job_with_options_async(request, runtime)

    def submit_video_translation_job_with_options(
        self,
        request: main_models.SubmitVideoTranslationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoTranslationJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.input):
            body['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            body['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.job_type):
            body['JobType'] = request.job_type
        if not DaraCore.is_null(request.output):
            body['Output'] = request.output
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        if not DaraCore.is_null(request.user_data):
            body['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoTranslationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoTranslationJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_translation_job_with_options_async(
        self,
        request: main_models.SubmitVideoTranslationJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoTranslationJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.input):
            body['Input'] = request.input
        if not DaraCore.is_null(request.job_parameters):
            body['JobParameters'] = request.job_parameters
        if not DaraCore.is_null(request.job_type):
            body['JobType'] = request.job_type
        if not DaraCore.is_null(request.output):
            body['Output'] = request.output
        if not DaraCore.is_null(request.title):
            body['Title'] = request.title
        if not DaraCore.is_null(request.user_data):
            body['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoTranslationJob',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoTranslationJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_translation_job(
        self,
        request: main_models.SubmitVideoTranslationJobRequest,
    ) -> main_models.SubmitVideoTranslationJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_translation_job_with_options(request, runtime)

    async def submit_video_translation_job_async(
        self,
        request: main_models.SubmitVideoTranslationJobRequest,
    ) -> main_models.SubmitVideoTranslationJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_translation_job_with_options_async(request, runtime)

    def update_asset_category_with_options(
        self,
        request: main_models.UpdateAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.category_name):
            query['CategoryName'] = request.category_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAssetCategoryResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_asset_category_with_options_async(
        self,
        request: main_models.UpdateAssetCategoryRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateAssetCategoryResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.category_name):
            query['CategoryName'] = request.category_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateAssetCategory',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateAssetCategoryResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_asset_category(
        self,
        request: main_models.UpdateAssetCategoryRequest,
    ) -> main_models.UpdateAssetCategoryResponse:
        runtime = RuntimeOptions()
        return self.update_asset_category_with_options(request, runtime)

    async def update_asset_category_async(
        self,
        request: main_models.UpdateAssetCategoryRequest,
    ) -> main_models.UpdateAssetCategoryResponse:
        runtime = RuntimeOptions()
        return await self.update_asset_category_with_options_async(request, runtime)

    def update_infinite_canvas_with_options(
        self,
        request: main_models.UpdateInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.canvas_id):
            query['CanvasId'] = request.canvas_id
        if not DaraCore.is_null(request.cover_url):
            query['CoverUrl'] = request.cover_url
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateInfiniteCanvasResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_infinite_canvas_with_options_async(
        self,
        request: main_models.UpdateInfiniteCanvasRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateInfiniteCanvasResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.canvas_id):
            query['CanvasId'] = request.canvas_id
        if not DaraCore.is_null(request.cover_url):
            query['CoverUrl'] = request.cover_url
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateInfiniteCanvas',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateInfiniteCanvasResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_infinite_canvas(
        self,
        request: main_models.UpdateInfiniteCanvasRequest,
    ) -> main_models.UpdateInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return self.update_infinite_canvas_with_options(request, runtime)

    async def update_infinite_canvas_async(
        self,
        request: main_models.UpdateInfiniteCanvasRequest,
    ) -> main_models.UpdateInfiniteCanvasResponse:
        runtime = RuntimeOptions()
        return await self.update_infinite_canvas_with_options_async(request, runtime)

    def update_media_with_options(
        self,
        request: main_models.UpdateMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.append_tags):
            query['AppendTags'] = request.append_tags
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.cover_url):
            query['CoverURL'] = request.cover_url
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.dynamic_meta_data):
            query['DynamicMetaData'] = request.dynamic_meta_data
        if not DaraCore.is_null(request.input_url):
            query['InputURL'] = request.input_url
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.media_tags):
            query['MediaTags'] = request.media_tags
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMediaResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_media_with_options_async(
        self,
        request: main_models.UpdateMediaRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateMediaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.append_tags):
            query['AppendTags'] = request.append_tags
        if not DaraCore.is_null(request.biz_config):
            query['BizConfig'] = request.biz_config
        if not DaraCore.is_null(request.category_id):
            query['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.cover_url):
            query['CoverURL'] = request.cover_url
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.dynamic_meta_data):
            query['DynamicMetaData'] = request.dynamic_meta_data
        if not DaraCore.is_null(request.input_url):
            query['InputURL'] = request.input_url
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.media_tags):
            query['MediaTags'] = request.media_tags
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateMedia',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateMediaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_media(
        self,
        request: main_models.UpdateMediaRequest,
    ) -> main_models.UpdateMediaResponse:
        runtime = RuntimeOptions()
        return self.update_media_with_options(request, runtime)

    async def update_media_async(
        self,
        request: main_models.UpdateMediaRequest,
    ) -> main_models.UpdateMediaResponse:
        runtime = RuntimeOptions()
        return await self.update_media_with_options_async(request, runtime)

    def update_project_with_options(
        self,
        request: main_models.UpdateProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_project_with_options_async(
        self,
        request: main_models.UpdateProjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.title):
            query['Title'] = request.title
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProject',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_project(
        self,
        request: main_models.UpdateProjectRequest,
    ) -> main_models.UpdateProjectResponse:
        runtime = RuntimeOptions()
        return self.update_project_with_options(request, runtime)

    async def update_project_async(
        self,
        request: main_models.UpdateProjectRequest,
    ) -> main_models.UpdateProjectResponse:
        runtime = RuntimeOptions()
        return await self.update_project_with_options_async(request, runtime)

    def update_storyboard_material_with_options(
        self,
        request: main_models.UpdateStoryboardMaterialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateStoryboardMaterialResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.materials):
            query['Materials'] = request.materials
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateStoryboardMaterial',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateStoryboardMaterialResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_storyboard_material_with_options_async(
        self,
        request: main_models.UpdateStoryboardMaterialRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateStoryboardMaterialResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.materials):
            query['Materials'] = request.materials
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateStoryboardMaterial',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateStoryboardMaterialResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_storyboard_material(
        self,
        request: main_models.UpdateStoryboardMaterialRequest,
    ) -> main_models.UpdateStoryboardMaterialResponse:
        runtime = RuntimeOptions()
        return self.update_storyboard_material_with_options(request, runtime)

    async def update_storyboard_material_async(
        self,
        request: main_models.UpdateStoryboardMaterialRequest,
    ) -> main_models.UpdateStoryboardMaterialResponse:
        runtime = RuntimeOptions()
        return await self.update_storyboard_material_with_options_async(request, runtime)

    def update_storyboard_shot_with_options(
        self,
        request: main_models.UpdateStoryboardShotRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateStoryboardShotResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.duration_seconds):
            query['DurationSeconds'] = request.duration_seconds
        if not DaraCore.is_null(request.shot_desc):
            query['ShotDesc'] = request.shot_desc
        if not DaraCore.is_null(request.shot_id):
            query['ShotId'] = request.shot_id
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateStoryboardShot',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateStoryboardShotResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_storyboard_shot_with_options_async(
        self,
        request: main_models.UpdateStoryboardShotRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateStoryboardShotResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.duration_seconds):
            query['DurationSeconds'] = request.duration_seconds
        if not DaraCore.is_null(request.shot_desc):
            query['ShotDesc'] = request.shot_desc
        if not DaraCore.is_null(request.shot_id):
            query['ShotId'] = request.shot_id
        if not DaraCore.is_null(request.storyboard_id):
            query['StoryboardId'] = request.storyboard_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateStoryboardShot',
            version = '2026-07-07',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateStoryboardShotResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_storyboard_shot(
        self,
        request: main_models.UpdateStoryboardShotRequest,
    ) -> main_models.UpdateStoryboardShotResponse:
        runtime = RuntimeOptions()
        return self.update_storyboard_shot_with_options(request, runtime)

    async def update_storyboard_shot_async(
        self,
        request: main_models.UpdateStoryboardShotRequest,
    ) -> main_models.UpdateStoryboardShotResponse:
        runtime = RuntimeOptions()
        return await self.update_storyboard_shot_with_options_async(request, runtime)
