# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_aiad20261022 import models as main_models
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
        self._product_id = 'Aiad'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'cn-shanghai': 'aiadinner-pre.cn-shanghai.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('aiad', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def batch_get_media_infos_with_options(
        self,
        tmp_req: main_models.BatchGetMediaInfosRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchGetMediaInfosResponse:
        tmp_req.validate()
        request = main_models.BatchGetMediaInfosShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.media_ids):
            request.media_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.media_ids, 'MediaIds', 'json')
        query = {}
        if not DaraCore.is_null(request.media_ids_shrink):
            query['MediaIds'] = request.media_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchGetMediaInfos',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchGetMediaInfosResponse(),
            self.call_api(params, req, runtime)
        )

    async def batch_get_media_infos_with_options_async(
        self,
        tmp_req: main_models.BatchGetMediaInfosRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchGetMediaInfosResponse:
        tmp_req.validate()
        request = main_models.BatchGetMediaInfosShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.media_ids):
            request.media_ids_shrink = Utils.array_to_string_with_specified_style(tmp_req.media_ids, 'MediaIds', 'json')
        query = {}
        if not DaraCore.is_null(request.media_ids_shrink):
            query['MediaIds'] = request.media_ids_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchGetMediaInfos',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchGetMediaInfosResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def batch_get_media_infos(
        self,
        request: main_models.BatchGetMediaInfosRequest,
    ) -> main_models.BatchGetMediaInfosResponse:
        runtime = RuntimeOptions()
        return self.batch_get_media_infos_with_options(request, runtime)

    async def batch_get_media_infos_async(
        self,
        request: main_models.BatchGetMediaInfosRequest,
    ) -> main_models.BatchGetMediaInfosResponse:
        runtime = RuntimeOptions()
        return await self.batch_get_media_infos_with_options_async(request, runtime)

    def confirm_upload_with_options(
        self,
        request: main_models.ConfirmUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfirmUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.upload_record_id):
            query['UploadRecordId'] = request.upload_record_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ConfirmUpload',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfirmUploadResponse(),
            self.call_api(params, req, runtime)
        )

    async def confirm_upload_with_options_async(
        self,
        request: main_models.ConfirmUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConfirmUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.upload_record_id):
            query['UploadRecordId'] = request.upload_record_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ConfirmUpload',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConfirmUploadResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def confirm_upload(
        self,
        request: main_models.ConfirmUploadRequest,
    ) -> main_models.ConfirmUploadResponse:
        runtime = RuntimeOptions()
        return self.confirm_upload_with_options(request, runtime)

    async def confirm_upload_async(
        self,
        request: main_models.ConfirmUploadRequest,
    ) -> main_models.ConfirmUploadResponse:
        runtime = RuntimeOptions()
        return await self.confirm_upload_with_options_async(request, runtime)

    def create_oss_upload_with_options(
        self,
        request: main_models.CreateOssUploadRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateOssUploadResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.file_ext):
            query['FileExt'] = request.file_ext
        if not DaraCore.is_null(request.file_name):
            query['FileName'] = request.file_name
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateOssUpload',
            version = '2026-10-22',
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
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.file_ext):
            query['FileExt'] = request.file_ext
        if not DaraCore.is_null(request.file_name):
            query['FileName'] = request.file_name
        if not DaraCore.is_null(request.file_type):
            query['FileType'] = request.file_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateOssUpload',
            version = '2026-10-22',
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

    def get_ai_generation_with_super_resolution_job_with_options(
        self,
        request: main_models.GetAiGenerationWithSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiGenerationWithSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiGenerationWithSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiGenerationWithSuperResolutionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ai_generation_with_super_resolution_job_with_options_async(
        self,
        request: main_models.GetAiGenerationWithSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAiGenerationWithSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAiGenerationWithSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAiGenerationWithSuperResolutionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ai_generation_with_super_resolution_job(
        self,
        request: main_models.GetAiGenerationWithSuperResolutionJobRequest,
    ) -> main_models.GetAiGenerationWithSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return self.get_ai_generation_with_super_resolution_job_with_options(request, runtime)

    async def get_ai_generation_with_super_resolution_job_async(
        self,
        request: main_models.GetAiGenerationWithSuperResolutionJobRequest,
    ) -> main_models.GetAiGenerationWithSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return await self.get_ai_generation_with_super_resolution_job_with_options_async(request, runtime)

    def get_media_info_with_options(
        self,
        request: main_models.GetMediaInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMediaInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMediaInfo',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMediaInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_media_info_with_options_async(
        self,
        request: main_models.GetMediaInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMediaInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMediaInfo',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMediaInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_media_info(
        self,
        request: main_models.GetMediaInfoRequest,
    ) -> main_models.GetMediaInfoResponse:
        runtime = RuntimeOptions()
        return self.get_media_info_with_options(request, runtime)

    async def get_media_info_async(
        self,
        request: main_models.GetMediaInfoRequest,
    ) -> main_models.GetMediaInfoResponse:
        runtime = RuntimeOptions()
        return await self.get_media_info_with_options_async(request, runtime)

    def get_video_auto_flip_job_with_options(
        self,
        request: main_models.GetVideoAutoFlipJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoAutoFlipJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoAutoFlipJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoAutoFlipJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_auto_flip_job_with_options_async(
        self,
        request: main_models.GetVideoAutoFlipJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoAutoFlipJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoAutoFlipJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoAutoFlipJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_auto_flip_job(
        self,
        request: main_models.GetVideoAutoFlipJobRequest,
    ) -> main_models.GetVideoAutoFlipJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_auto_flip_job_with_options(request, runtime)

    async def get_video_auto_flip_job_async(
        self,
        request: main_models.GetVideoAutoFlipJobRequest,
    ) -> main_models.GetVideoAutoFlipJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_auto_flip_job_with_options_async(request, runtime)

    def get_video_super_resolution_job_with_options(
        self,
        request: main_models.GetVideoSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoSuperResolutionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_video_super_resolution_job_with_options_async(
        self,
        request: main_models.GetVideoSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetVideoSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.job_id):
            query['JobId'] = request.job_id
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVideoSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVideoSuperResolutionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_video_super_resolution_job(
        self,
        request: main_models.GetVideoSuperResolutionJobRequest,
    ) -> main_models.GetVideoSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return self.get_video_super_resolution_job_with_options(request, runtime)

    async def get_video_super_resolution_job_async(
        self,
        request: main_models.GetVideoSuperResolutionJobRequest,
    ) -> main_models.GetVideoSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return await self.get_video_super_resolution_job_with_options_async(request, runtime)

    def list_ai_generation_with_super_resolution_job_with_options(
        self,
        tmp_req: main_models.ListAiGenerationWithSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiGenerationWithSuperResolutionJobResponse:
        tmp_req.validate()
        request = main_models.ListAiGenerationWithSuperResolutionJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.statuses):
            request.statuses_shrink = Utils.array_to_string_with_specified_style(tmp_req.statuses, 'Statuses', 'json')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.statuses_shrink):
            query['Statuses'] = request.statuses_shrink
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiGenerationWithSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiGenerationWithSuperResolutionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ai_generation_with_super_resolution_job_with_options_async(
        self,
        tmp_req: main_models.ListAiGenerationWithSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAiGenerationWithSuperResolutionJobResponse:
        tmp_req.validate()
        request = main_models.ListAiGenerationWithSuperResolutionJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.statuses):
            request.statuses_shrink = Utils.array_to_string_with_specified_style(tmp_req.statuses, 'Statuses', 'json')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.statuses_shrink):
            query['Statuses'] = request.statuses_shrink
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAiGenerationWithSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAiGenerationWithSuperResolutionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ai_generation_with_super_resolution_job(
        self,
        request: main_models.ListAiGenerationWithSuperResolutionJobRequest,
    ) -> main_models.ListAiGenerationWithSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return self.list_ai_generation_with_super_resolution_job_with_options(request, runtime)

    async def list_ai_generation_with_super_resolution_job_async(
        self,
        request: main_models.ListAiGenerationWithSuperResolutionJobRequest,
    ) -> main_models.ListAiGenerationWithSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return await self.list_ai_generation_with_super_resolution_job_with_options_async(request, runtime)

    def list_video_auto_flip_job_with_options(
        self,
        request: main_models.ListVideoAutoFlipJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVideoAutoFlipJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVideoAutoFlipJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVideoAutoFlipJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_video_auto_flip_job_with_options_async(
        self,
        request: main_models.ListVideoAutoFlipJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVideoAutoFlipJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVideoAutoFlipJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVideoAutoFlipJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_video_auto_flip_job(
        self,
        request: main_models.ListVideoAutoFlipJobRequest,
    ) -> main_models.ListVideoAutoFlipJobResponse:
        runtime = RuntimeOptions()
        return self.list_video_auto_flip_job_with_options(request, runtime)

    async def list_video_auto_flip_job_async(
        self,
        request: main_models.ListVideoAutoFlipJobRequest,
    ) -> main_models.ListVideoAutoFlipJobResponse:
        runtime = RuntimeOptions()
        return await self.list_video_auto_flip_job_with_options_async(request, runtime)

    def list_video_super_resolution_job_with_options(
        self,
        request: main_models.ListVideoSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVideoSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVideoSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVideoSuperResolutionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_video_super_resolution_job_with_options_async(
        self,
        request: main_models.ListVideoSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListVideoSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.team_id):
            query['TeamId'] = request.team_id
        if not DaraCore.is_null(request.yike_lang):
            query['YikeLang'] = request.yike_lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVideoSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVideoSuperResolutionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_video_super_resolution_job(
        self,
        request: main_models.ListVideoSuperResolutionJobRequest,
    ) -> main_models.ListVideoSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return self.list_video_super_resolution_job_with_options(request, runtime)

    async def list_video_super_resolution_job_async(
        self,
        request: main_models.ListVideoSuperResolutionJobRequest,
    ) -> main_models.ListVideoSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return await self.list_video_super_resolution_job_with_options_async(request, runtime)

    def submit_ai_generation_with_super_resolution_job_with_options(
        self,
        tmp_req: main_models.SubmitAiGenerationWithSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAiGenerationWithSuperResolutionJobResponse:
        tmp_req.validate()
        request = main_models.SubmitAiGenerationWithSuperResolutionJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input_assets):
            request.input_assets_shrink = Utils.array_to_string_with_specified_style(tmp_req.input_assets, 'InputAssets', 'json')
        if not DaraCore.is_null(tmp_req.job_params):
            request.job_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_params, 'JobParams', 'json')
        if not DaraCore.is_null(tmp_req.super_resolution):
            request.super_resolution_shrink = Utils.array_to_string_with_specified_style(tmp_req.super_resolution, 'SuperResolution', 'json')
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.duration):
            query['Duration'] = request.duration
        if not DaraCore.is_null(request.input_assets_shrink):
            query['InputAssets'] = request.input_assets_shrink
        if not DaraCore.is_null(request.job_params_shrink):
            query['JobParams'] = request.job_params_shrink
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.super_resolution_shrink):
            query['SuperResolution'] = request.super_resolution_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAiGenerationWithSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAiGenerationWithSuperResolutionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_ai_generation_with_super_resolution_job_with_options_async(
        self,
        tmp_req: main_models.SubmitAiGenerationWithSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitAiGenerationWithSuperResolutionJobResponse:
        tmp_req.validate()
        request = main_models.SubmitAiGenerationWithSuperResolutionJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.input_assets):
            request.input_assets_shrink = Utils.array_to_string_with_specified_style(tmp_req.input_assets, 'InputAssets', 'json')
        if not DaraCore.is_null(tmp_req.job_params):
            request.job_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.job_params, 'JobParams', 'json')
        if not DaraCore.is_null(tmp_req.super_resolution):
            request.super_resolution_shrink = Utils.array_to_string_with_specified_style(tmp_req.super_resolution, 'SuperResolution', 'json')
        query = {}
        if not DaraCore.is_null(request.aspect_ratio):
            query['AspectRatio'] = request.aspect_ratio
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.duration):
            query['Duration'] = request.duration
        if not DaraCore.is_null(request.input_assets_shrink):
            query['InputAssets'] = request.input_assets_shrink
        if not DaraCore.is_null(request.job_params_shrink):
            query['JobParams'] = request.job_params_shrink
        if not DaraCore.is_null(request.job_type):
            query['JobType'] = request.job_type
        if not DaraCore.is_null(request.model):
            query['Model'] = request.model
        if not DaraCore.is_null(request.prompt):
            query['Prompt'] = request.prompt
        if not DaraCore.is_null(request.resolution):
            query['Resolution'] = request.resolution
        if not DaraCore.is_null(request.super_resolution_shrink):
            query['SuperResolution'] = request.super_resolution_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitAiGenerationWithSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitAiGenerationWithSuperResolutionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_ai_generation_with_super_resolution_job(
        self,
        request: main_models.SubmitAiGenerationWithSuperResolutionJobRequest,
    ) -> main_models.SubmitAiGenerationWithSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return self.submit_ai_generation_with_super_resolution_job_with_options(request, runtime)

    async def submit_ai_generation_with_super_resolution_job_async(
        self,
        request: main_models.SubmitAiGenerationWithSuperResolutionJobRequest,
    ) -> main_models.SubmitAiGenerationWithSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_ai_generation_with_super_resolution_job_with_options_async(request, runtime)

    def submit_video_auto_flip_job_with_options(
        self,
        request: main_models.SubmitVideoAutoFlipJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoAutoFlipJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.output_height):
            query['OutputHeight'] = request.output_height
        if not DaraCore.is_null(request.output_width):
            query['OutputWidth'] = request.output_width
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoAutoFlipJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoAutoFlipJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_auto_flip_job_with_options_async(
        self,
        request: main_models.SubmitVideoAutoFlipJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoAutoFlipJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.output_height):
            query['OutputHeight'] = request.output_height
        if not DaraCore.is_null(request.output_width):
            query['OutputWidth'] = request.output_width
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoAutoFlipJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoAutoFlipJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_auto_flip_job(
        self,
        request: main_models.SubmitVideoAutoFlipJobRequest,
    ) -> main_models.SubmitVideoAutoFlipJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_auto_flip_job_with_options(request, runtime)

    async def submit_video_auto_flip_job_async(
        self,
        request: main_models.SubmitVideoAutoFlipJobRequest,
    ) -> main_models.SubmitVideoAutoFlipJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_auto_flip_job_with_options_async(request, runtime)

    def submit_video_super_resolution_job_with_options(
        self,
        request: main_models.SubmitVideoSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.algo_type):
            query['AlgoType'] = request.algo_type
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.strength):
            query['Strength'] = request.strength
        if not DaraCore.is_null(request.target_resolution):
            query['TargetResolution'] = request.target_resolution
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoSuperResolutionJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_video_super_resolution_job_with_options_async(
        self,
        request: main_models.SubmitVideoSuperResolutionJobRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SubmitVideoSuperResolutionJobResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.algo_type):
            query['AlgoType'] = request.algo_type
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.media_id):
            query['MediaId'] = request.media_id
        if not DaraCore.is_null(request.strength):
            query['Strength'] = request.strength
        if not DaraCore.is_null(request.target_resolution):
            query['TargetResolution'] = request.target_resolution
        if not DaraCore.is_null(request.user_data):
            query['UserData'] = request.user_data
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SubmitVideoSuperResolutionJob',
            version = '2026-10-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitVideoSuperResolutionJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_video_super_resolution_job(
        self,
        request: main_models.SubmitVideoSuperResolutionJobRequest,
    ) -> main_models.SubmitVideoSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return self.submit_video_super_resolution_job_with_options(request, runtime)

    async def submit_video_super_resolution_job_async(
        self,
        request: main_models.SubmitVideoSuperResolutionJobRequest,
    ) -> main_models.SubmitVideoSuperResolutionJobResponse:
        runtime = RuntimeOptions()
        return await self.submit_video_super_resolution_job_with_options_async(request, runtime)
