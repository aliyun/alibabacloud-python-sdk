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
        self._endpoint_rule = ''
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
