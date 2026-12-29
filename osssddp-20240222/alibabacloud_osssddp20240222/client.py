# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_osssddp20240222 import models as main_models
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
        self._product_id = 'OssSddp'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('osssddp', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def get_sddp_version_with_options(
        self,
        request: main_models.GetSddpVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSddpVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSddpVersion',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSddpVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_sddp_version_with_options_async(
        self,
        request: main_models.GetSddpVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSddpVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSddpVersion',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSddpVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_sddp_version(
        self,
        request: main_models.GetSddpVersionRequest,
    ) -> main_models.GetSddpVersionResponse:
        runtime = RuntimeOptions()
        return self.get_sddp_version_with_options(request, runtime)

    async def get_sddp_version_async(
        self,
        request: main_models.GetSddpVersionRequest,
    ) -> main_models.GetSddpVersionResponse:
        runtime = RuntimeOptions()
        return await self.get_sddp_version_with_options_async(request, runtime)

    def sddp_batch_create_tasks_with_options(
        self,
        request: main_models.SddpBatchCreateTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpBatchCreateTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_list):
            query['BucketList'] = request.bucket_list
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.concurrency):
            query['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.increment_scan):
            query['IncrementScan'] = request.increment_scan
        if not DaraCore.is_null(request.instantly_scan):
            query['InstantlyScan'] = request.instantly_scan
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.scan_period_config):
            query['ScanPeriodConfig'] = request.scan_period_config
        if not DaraCore.is_null(request.un_struct_identify_range):
            query['UnStructIdentifyRange'] = request.un_struct_identify_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpBatchCreateTasks',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpBatchCreateTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_batch_create_tasks_with_options_async(
        self,
        request: main_models.SddpBatchCreateTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpBatchCreateTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_list):
            query['BucketList'] = request.bucket_list
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.concurrency):
            query['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.increment_scan):
            query['IncrementScan'] = request.increment_scan
        if not DaraCore.is_null(request.instantly_scan):
            query['InstantlyScan'] = request.instantly_scan
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.scan_period_config):
            query['ScanPeriodConfig'] = request.scan_period_config
        if not DaraCore.is_null(request.un_struct_identify_range):
            query['UnStructIdentifyRange'] = request.un_struct_identify_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpBatchCreateTasks',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpBatchCreateTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_batch_create_tasks(
        self,
        request: main_models.SddpBatchCreateTasksRequest,
    ) -> main_models.SddpBatchCreateTasksResponse:
        runtime = RuntimeOptions()
        return self.sddp_batch_create_tasks_with_options(request, runtime)

    async def sddp_batch_create_tasks_async(
        self,
        request: main_models.SddpBatchCreateTasksRequest,
    ) -> main_models.SddpBatchCreateTasksResponse:
        runtime = RuntimeOptions()
        return await self.sddp_batch_create_tasks_with_options_async(request, runtime)

    def sddp_check_service_linked_role_with_options(
        self,
        request: main_models.SddpCheckServiceLinkedRoleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpCheckServiceLinkedRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpCheckServiceLinkedRole',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpCheckServiceLinkedRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_check_service_linked_role_with_options_async(
        self,
        request: main_models.SddpCheckServiceLinkedRoleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpCheckServiceLinkedRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpCheckServiceLinkedRole',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpCheckServiceLinkedRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_check_service_linked_role(
        self,
        request: main_models.SddpCheckServiceLinkedRoleRequest,
    ) -> main_models.SddpCheckServiceLinkedRoleResponse:
        runtime = RuntimeOptions()
        return self.sddp_check_service_linked_role_with_options(request, runtime)

    async def sddp_check_service_linked_role_async(
        self,
        request: main_models.SddpCheckServiceLinkedRoleRequest,
    ) -> main_models.SddpCheckServiceLinkedRoleResponse:
        runtime = RuntimeOptions()
        return await self.sddp_check_service_linked_role_with_options_async(request, runtime)

    def sddp_create_service_linked_role_with_options(
        self,
        request: main_models.SddpCreateServiceLinkedRoleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpCreateServiceLinkedRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpCreateServiceLinkedRole',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpCreateServiceLinkedRoleResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_create_service_linked_role_with_options_async(
        self,
        request: main_models.SddpCreateServiceLinkedRoleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpCreateServiceLinkedRoleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpCreateServiceLinkedRole',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpCreateServiceLinkedRoleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_create_service_linked_role(
        self,
        request: main_models.SddpCreateServiceLinkedRoleRequest,
    ) -> main_models.SddpCreateServiceLinkedRoleResponse:
        runtime = RuntimeOptions()
        return self.sddp_create_service_linked_role_with_options(request, runtime)

    async def sddp_create_service_linked_role_async(
        self,
        request: main_models.SddpCreateServiceLinkedRoleRequest,
    ) -> main_models.SddpCreateServiceLinkedRoleResponse:
        runtime = RuntimeOptions()
        return await self.sddp_create_service_linked_role_with_options_async(request, runtime)

    def sddp_create_task_with_options(
        self,
        request: main_models.SddpCreateTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpCreateTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.concurrency):
            query['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.increment_scan):
            query['IncrementScan'] = request.increment_scan
        if not DaraCore.is_null(request.instantly_scan):
            query['InstantlyScan'] = request.instantly_scan
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.scan_period_config):
            query['ScanPeriodConfig'] = request.scan_period_config
        if not DaraCore.is_null(request.un_struct_identify_range):
            query['UnStructIdentifyRange'] = request.un_struct_identify_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpCreateTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpCreateTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_create_task_with_options_async(
        self,
        request: main_models.SddpCreateTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpCreateTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.concurrency):
            query['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.increment_scan):
            query['IncrementScan'] = request.increment_scan
        if not DaraCore.is_null(request.instantly_scan):
            query['InstantlyScan'] = request.instantly_scan
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.scan_period_config):
            query['ScanPeriodConfig'] = request.scan_period_config
        if not DaraCore.is_null(request.un_struct_identify_range):
            query['UnStructIdentifyRange'] = request.un_struct_identify_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpCreateTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpCreateTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_create_task(
        self,
        request: main_models.SddpCreateTaskRequest,
    ) -> main_models.SddpCreateTaskResponse:
        runtime = RuntimeOptions()
        return self.sddp_create_task_with_options(request, runtime)

    async def sddp_create_task_async(
        self,
        request: main_models.SddpCreateTaskRequest,
    ) -> main_models.SddpCreateTaskResponse:
        runtime = RuntimeOptions()
        return await self.sddp_create_task_with_options_async(request, runtime)

    def sddp_delete_task_with_options(
        self,
        request: main_models.SddpDeleteTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpDeleteTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpDeleteTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpDeleteTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_delete_task_with_options_async(
        self,
        request: main_models.SddpDeleteTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpDeleteTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpDeleteTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpDeleteTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_delete_task(
        self,
        request: main_models.SddpDeleteTaskRequest,
    ) -> main_models.SddpDeleteTaskResponse:
        runtime = RuntimeOptions()
        return self.sddp_delete_task_with_options(request, runtime)

    async def sddp_delete_task_async(
        self,
        request: main_models.SddpDeleteTaskRequest,
    ) -> main_models.SddpDeleteTaskResponse:
        runtime = RuntimeOptions()
        return await self.sddp_delete_task_with_options_async(request, runtime)

    def sddp_detect_oss_object_with_options(
        self,
        request: main_models.SddpDetectOssObjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpDetectOssObjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.object_key):
            query['ObjectKey'] = request.object_key
        if not DaraCore.is_null(request.result_id):
            query['ResultId'] = request.result_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpDetectOssObject',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpDetectOssObjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_detect_oss_object_with_options_async(
        self,
        request: main_models.SddpDetectOssObjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpDetectOssObjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.object_key):
            query['ObjectKey'] = request.object_key
        if not DaraCore.is_null(request.result_id):
            query['ResultId'] = request.result_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpDetectOssObject',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpDetectOssObjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_detect_oss_object(
        self,
        request: main_models.SddpDetectOssObjectRequest,
    ) -> main_models.SddpDetectOssObjectResponse:
        runtime = RuntimeOptions()
        return self.sddp_detect_oss_object_with_options(request, runtime)

    async def sddp_detect_oss_object_async(
        self,
        request: main_models.SddpDetectOssObjectRequest,
    ) -> main_models.SddpDetectOssObjectResponse:
        runtime = RuntimeOptions()
        return await self.sddp_detect_oss_object_with_options_async(request, runtime)

    def sddp_get_bucket_info_with_options(
        self,
        request: main_models.SddpGetBucketInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetBucketInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetBucketInfo',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetBucketInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_get_bucket_info_with_options_async(
        self,
        request: main_models.SddpGetBucketInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetBucketInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetBucketInfo',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetBucketInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_get_bucket_info(
        self,
        request: main_models.SddpGetBucketInfoRequest,
    ) -> main_models.SddpGetBucketInfoResponse:
        runtime = RuntimeOptions()
        return self.sddp_get_bucket_info_with_options(request, runtime)

    async def sddp_get_bucket_info_async(
        self,
        request: main_models.SddpGetBucketInfoRequest,
    ) -> main_models.SddpGetBucketInfoResponse:
        runtime = RuntimeOptions()
        return await self.sddp_get_bucket_info_with_options_async(request, runtime)

    def sddp_get_bucket_statistics_with_options(
        self,
        request: main_models.SddpGetBucketStatisticsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetBucketStatisticsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_query):
            query['AsyncQuery'] = request.async_query
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetBucketStatistics',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetBucketStatisticsResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_get_bucket_statistics_with_options_async(
        self,
        request: main_models.SddpGetBucketStatisticsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetBucketStatisticsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_query):
            query['AsyncQuery'] = request.async_query
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetBucketStatistics',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetBucketStatisticsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_get_bucket_statistics(
        self,
        request: main_models.SddpGetBucketStatisticsRequest,
    ) -> main_models.SddpGetBucketStatisticsResponse:
        runtime = RuntimeOptions()
        return self.sddp_get_bucket_statistics_with_options(request, runtime)

    async def sddp_get_bucket_statistics_async(
        self,
        request: main_models.SddpGetBucketStatisticsRequest,
    ) -> main_models.SddpGetBucketStatisticsResponse:
        runtime = RuntimeOptions()
        return await self.sddp_get_bucket_statistics_with_options_async(request, runtime)

    def sddp_get_data_dashboard_with_options(
        self,
        request: main_models.SddpGetDataDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetDataDashboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_query):
            query['AsyncQuery'] = request.async_query
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetDataDashboard',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetDataDashboardResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_get_data_dashboard_with_options_async(
        self,
        request: main_models.SddpGetDataDashboardRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetDataDashboardResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_query):
            query['AsyncQuery'] = request.async_query
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetDataDashboard',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetDataDashboardResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_get_data_dashboard(
        self,
        request: main_models.SddpGetDataDashboardRequest,
    ) -> main_models.SddpGetDataDashboardResponse:
        runtime = RuntimeOptions()
        return self.sddp_get_data_dashboard_with_options(request, runtime)

    async def sddp_get_data_dashboard_async(
        self,
        request: main_models.SddpGetDataDashboardRequest,
    ) -> main_models.SddpGetDataDashboardResponse:
        runtime = RuntimeOptions()
        return await self.sddp_get_data_dashboard_with_options_async(request, runtime)

    def sddp_get_object_with_options(
        self,
        request: main_models.SddpGetObjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetObjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.object_name):
            query['ObjectName'] = request.object_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetObject',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetObjectResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_get_object_with_options_async(
        self,
        request: main_models.SddpGetObjectRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetObjectResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.object_name):
            query['ObjectName'] = request.object_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetObject',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetObjectResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_get_object(
        self,
        request: main_models.SddpGetObjectRequest,
    ) -> main_models.SddpGetObjectResponse:
        runtime = RuntimeOptions()
        return self.sddp_get_object_with_options(request, runtime)

    async def sddp_get_object_async(
        self,
        request: main_models.SddpGetObjectRequest,
    ) -> main_models.SddpGetObjectResponse:
        runtime = RuntimeOptions()
        return await self.sddp_get_object_with_options_async(request, runtime)

    def sddp_get_task_with_options(
        self,
        request: main_models.SddpGetTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_get_task_with_options_async(
        self,
        request: main_models.SddpGetTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_get_task(
        self,
        request: main_models.SddpGetTaskRequest,
    ) -> main_models.SddpGetTaskResponse:
        runtime = RuntimeOptions()
        return self.sddp_get_task_with_options(request, runtime)

    async def sddp_get_task_async(
        self,
        request: main_models.SddpGetTaskRequest,
    ) -> main_models.SddpGetTaskResponse:
        runtime = RuntimeOptions()
        return await self.sddp_get_task_with_options_async(request, runtime)

    def sddp_get_template_with_options(
        self,
        request: main_models.SddpGetTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetTemplate',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_get_template_with_options_async(
        self,
        request: main_models.SddpGetTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpGetTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpGetTemplate',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpGetTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_get_template(
        self,
        request: main_models.SddpGetTemplateRequest,
    ) -> main_models.SddpGetTemplateResponse:
        runtime = RuntimeOptions()
        return self.sddp_get_template_with_options(request, runtime)

    async def sddp_get_template_async(
        self,
        request: main_models.SddpGetTemplateRequest,
    ) -> main_models.SddpGetTemplateResponse:
        runtime = RuntimeOptions()
        return await self.sddp_get_template_with_options_async(request, runtime)

    def sddp_list_bucket_status_with_options(
        self,
        request: main_models.SddpListBucketStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListBucketStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auth_status):
            query['AuthStatus'] = request.auth_status
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListBucketStatus',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListBucketStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_list_bucket_status_with_options_async(
        self,
        request: main_models.SddpListBucketStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListBucketStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auth_status):
            query['AuthStatus'] = request.auth_status
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListBucketStatus',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListBucketStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_list_bucket_status(
        self,
        request: main_models.SddpListBucketStatusRequest,
    ) -> main_models.SddpListBucketStatusResponse:
        runtime = RuntimeOptions()
        return self.sddp_list_bucket_status_with_options(request, runtime)

    async def sddp_list_bucket_status_async(
        self,
        request: main_models.SddpListBucketStatusRequest,
    ) -> main_models.SddpListBucketStatusResponse:
        runtime = RuntimeOptions()
        return await self.sddp_list_bucket_status_with_options_async(request, runtime)

    def sddp_list_dashboard_buckets_with_options(
        self,
        request: main_models.SddpListDashboardBucketsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListDashboardBucketsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_query):
            query['AsyncQuery'] = request.async_query
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.risk_levels):
            query['RiskLevels'] = request.risk_levels
        if not DaraCore.is_null(request.search_key):
            query['SearchKey'] = request.search_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListDashboardBuckets',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListDashboardBucketsResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_list_dashboard_buckets_with_options_async(
        self,
        request: main_models.SddpListDashboardBucketsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListDashboardBucketsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.async_query):
            query['AsyncQuery'] = request.async_query
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.risk_levels):
            query['RiskLevels'] = request.risk_levels
        if not DaraCore.is_null(request.search_key):
            query['SearchKey'] = request.search_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListDashboardBuckets',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListDashboardBucketsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_list_dashboard_buckets(
        self,
        request: main_models.SddpListDashboardBucketsRequest,
    ) -> main_models.SddpListDashboardBucketsResponse:
        runtime = RuntimeOptions()
        return self.sddp_list_dashboard_buckets_with_options(request, runtime)

    async def sddp_list_dashboard_buckets_async(
        self,
        request: main_models.SddpListDashboardBucketsRequest,
    ) -> main_models.SddpListDashboardBucketsResponse:
        runtime = RuntimeOptions()
        return await self.sddp_list_dashboard_buckets_with_options_async(request, runtime)

    def sddp_list_file_categories_with_options(
        self,
        request: main_models.SddpListFileCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListFileCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListFileCategories',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListFileCategoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_list_file_categories_with_options_async(
        self,
        request: main_models.SddpListFileCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListFileCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListFileCategories',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListFileCategoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_list_file_categories(
        self,
        request: main_models.SddpListFileCategoriesRequest,
    ) -> main_models.SddpListFileCategoriesResponse:
        runtime = RuntimeOptions()
        return self.sddp_list_file_categories_with_options(request, runtime)

    async def sddp_list_file_categories_async(
        self,
        request: main_models.SddpListFileCategoriesRequest,
    ) -> main_models.SddpListFileCategoriesResponse:
        runtime = RuntimeOptions()
        return await self.sddp_list_file_categories_with_options_async(request, runtime)

    def sddp_list_objects_with_options(
        self,
        request: main_models.SddpListObjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListObjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.file_category_code):
            query['FileCategoryCode'] = request.file_category_code
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.risk_levels):
            query['RiskLevels'] = request.risk_levels
        if not DaraCore.is_null(request.rule_ids):
            query['RuleIds'] = request.rule_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListObjects',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListObjectsResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_list_objects_with_options_async(
        self,
        request: main_models.SddpListObjectsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListObjectsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.file_category_code):
            query['FileCategoryCode'] = request.file_category_code
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.risk_levels):
            query['RiskLevels'] = request.risk_levels
        if not DaraCore.is_null(request.rule_ids):
            query['RuleIds'] = request.rule_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListObjects',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListObjectsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_list_objects(
        self,
        request: main_models.SddpListObjectsRequest,
    ) -> main_models.SddpListObjectsResponse:
        runtime = RuntimeOptions()
        return self.sddp_list_objects_with_options(request, runtime)

    async def sddp_list_objects_async(
        self,
        request: main_models.SddpListObjectsRequest,
    ) -> main_models.SddpListObjectsResponse:
        runtime = RuntimeOptions()
        return await self.sddp_list_objects_with_options_async(request, runtime)

    def sddp_list_region_with_options(
        self,
        request: main_models.SddpListRegionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListRegion',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListRegionResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_list_region_with_options_async(
        self,
        request: main_models.SddpListRegionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListRegionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListRegion',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListRegionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_list_region(
        self,
        request: main_models.SddpListRegionRequest,
    ) -> main_models.SddpListRegionResponse:
        runtime = RuntimeOptions()
        return self.sddp_list_region_with_options(request, runtime)

    async def sddp_list_region_async(
        self,
        request: main_models.SddpListRegionRequest,
    ) -> main_models.SddpListRegionResponse:
        runtime = RuntimeOptions()
        return await self.sddp_list_region_with_options_async(request, runtime)

    def sddp_list_tasks_with_options(
        self,
        request: main_models.SddpListTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListTasks',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_list_tasks_with_options_async(
        self,
        request: main_models.SddpListTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpListTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpListTasks',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpListTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_list_tasks(
        self,
        request: main_models.SddpListTasksRequest,
    ) -> main_models.SddpListTasksResponse:
        runtime = RuntimeOptions()
        return self.sddp_list_tasks_with_options(request, runtime)

    async def sddp_list_tasks_async(
        self,
        request: main_models.SddpListTasksRequest,
    ) -> main_models.SddpListTasksResponse:
        runtime = RuntimeOptions()
        return await self.sddp_list_tasks_with_options_async(request, runtime)

    def sddp_modify_task_with_options(
        self,
        request: main_models.SddpModifyTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpModifyTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.concurrency):
            query['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.increment_scan):
            query['IncrementScan'] = request.increment_scan
        if not DaraCore.is_null(request.instantly_scan):
            query['InstantlyScan'] = request.instantly_scan
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.scan_period_config):
            query['ScanPeriodConfig'] = request.scan_period_config
        if not DaraCore.is_null(request.un_struct_identify_range):
            query['UnStructIdentifyRange'] = request.un_struct_identify_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpModifyTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpModifyTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_modify_task_with_options_async(
        self,
        request: main_models.SddpModifyTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpModifyTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.concurrency):
            query['Concurrency'] = request.concurrency
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.increment_scan):
            query['IncrementScan'] = request.increment_scan
        if not DaraCore.is_null(request.instantly_scan):
            query['InstantlyScan'] = request.instantly_scan
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.scan_period_config):
            query['ScanPeriodConfig'] = request.scan_period_config
        if not DaraCore.is_null(request.un_struct_identify_range):
            query['UnStructIdentifyRange'] = request.un_struct_identify_range
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpModifyTask',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpModifyTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_modify_task(
        self,
        request: main_models.SddpModifyTaskRequest,
    ) -> main_models.SddpModifyTaskResponse:
        runtime = RuntimeOptions()
        return self.sddp_modify_task_with_options(request, runtime)

    async def sddp_modify_task_async(
        self,
        request: main_models.SddpModifyTaskRequest,
    ) -> main_models.SddpModifyTaskResponse:
        runtime = RuntimeOptions()
        return await self.sddp_modify_task_with_options_async(request, runtime)

    def sddp_sync_assets_with_options(
        self,
        request: main_models.SddpSyncAssetsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpSyncAssetsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpSyncAssets',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpSyncAssetsResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_sync_assets_with_options_async(
        self,
        request: main_models.SddpSyncAssetsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpSyncAssetsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpSyncAssets',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpSyncAssetsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_sync_assets(
        self,
        request: main_models.SddpSyncAssetsRequest,
    ) -> main_models.SddpSyncAssetsResponse:
        runtime = RuntimeOptions()
        return self.sddp_sync_assets_with_options(request, runtime)

    async def sddp_sync_assets_async(
        self,
        request: main_models.SddpSyncAssetsRequest,
    ) -> main_models.SddpSyncAssetsResponse:
        runtime = RuntimeOptions()
        return await self.sddp_sync_assets_with_options_async(request, runtime)

    def sddp_update_task_status_with_options(
        self,
        request: main_models.SddpUpdateTaskStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpUpdateTaskStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpUpdateTaskStatus',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpUpdateTaskStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_update_task_status_with_options_async(
        self,
        request: main_models.SddpUpdateTaskStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpUpdateTaskStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_region_id):
            query['BucketRegionId'] = request.bucket_region_id
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpUpdateTaskStatus',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpUpdateTaskStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_update_task_status(
        self,
        request: main_models.SddpUpdateTaskStatusRequest,
    ) -> main_models.SddpUpdateTaskStatusResponse:
        runtime = RuntimeOptions()
        return self.sddp_update_task_status_with_options(request, runtime)

    async def sddp_update_task_status_async(
        self,
        request: main_models.SddpUpdateTaskStatusRequest,
    ) -> main_models.SddpUpdateTaskStatusResponse:
        runtime = RuntimeOptions()
        return await self.sddp_update_task_status_with_options_async(request, runtime)

    def sddp_update_template_rule_status_with_options(
        self,
        request: main_models.SddpUpdateTemplateRuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpUpdateTemplateRuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.llm_status):
            query['LlmStatus'] = request.llm_status
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpUpdateTemplateRuleStatus',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpUpdateTemplateRuleStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def sddp_update_template_rule_status_with_options_async(
        self,
        request: main_models.SddpUpdateTemplateRuleStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SddpUpdateTemplateRuleStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.id):
            query['Id'] = request.id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.llm_status):
            query['LlmStatus'] = request.llm_status
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SddpUpdateTemplateRuleStatus',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SddpUpdateTemplateRuleStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sddp_update_template_rule_status(
        self,
        request: main_models.SddpUpdateTemplateRuleStatusRequest,
    ) -> main_models.SddpUpdateTemplateRuleStatusResponse:
        runtime = RuntimeOptions()
        return self.sddp_update_template_rule_status_with_options(request, runtime)

    async def sddp_update_template_rule_status_async(
        self,
        request: main_models.SddpUpdateTemplateRuleStatusRequest,
    ) -> main_models.SddpUpdateTemplateRuleStatusResponse:
        runtime = RuntimeOptions()
        return await self.sddp_update_template_rule_status_with_options_async(request, runtime)

    def upgrade_sddp_version_with_options(
        self,
        request: main_models.UpgradeSddpVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpgradeSddpVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.oss_version):
            query['OssVersion'] = request.oss_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpgradeSddpVersion',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpgradeSddpVersionResponse(),
            self.call_api(params, req, runtime)
        )

    async def upgrade_sddp_version_with_options_async(
        self,
        request: main_models.UpgradeSddpVersionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpgradeSddpVersionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.client_token):
            query['ClientToken'] = request.client_token
        if not DaraCore.is_null(request.oss_version):
            query['OssVersion'] = request.oss_version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpgradeSddpVersion',
            version = '2024-02-22',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpgradeSddpVersionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upgrade_sddp_version(
        self,
        request: main_models.UpgradeSddpVersionRequest,
    ) -> main_models.UpgradeSddpVersionResponse:
        runtime = RuntimeOptions()
        return self.upgrade_sddp_version_with_options(request, runtime)

    async def upgrade_sddp_version_async(
        self,
        request: main_models.UpgradeSddpVersionRequest,
    ) -> main_models.UpgradeSddpVersionResponse:
        runtime = RuntimeOptions()
        return await self.upgrade_sddp_version_with_options_async(request, runtime)
