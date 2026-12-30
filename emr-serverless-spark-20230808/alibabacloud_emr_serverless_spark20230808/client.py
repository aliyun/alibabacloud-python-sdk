# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import builtins as _builtins
import importlib as _importlib

from typing import Dict

from alibabacloud_emr_serverless_spark20230808 import models as main_models
from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.runtime import RuntimeOptions
from darabonba.url import Url as DaraURL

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
        self._product_id = 'emr-serverless-spark'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('emr-serverless-spark', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)
        if _builtins.getattr(self, '_attribute_map', None) is not None:
            if self._attribute_map.key is None:
                self._attribute_map.key = {}
            self._attribute_map.key['productVersion'] = _get_product_version("alibabacloud_emr_serverless_spark20230808")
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

    def activate_aicenter_with_options(
        self,
        workspace_id: str,
        request: main_models.ActivateAICenterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ActivateAICenterResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ActivateAICenter',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/activateaicenter',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ActivateAICenterResponse(),
            self.call_api(params, req, runtime)
        )

    async def activate_aicenter_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ActivateAICenterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ActivateAICenterResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ActivateAICenter',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/activateaicenter',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ActivateAICenterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def activate_aicenter(
        self,
        workspace_id: str,
        request: main_models.ActivateAICenterRequest,
    ) -> main_models.ActivateAICenterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.activate_aicenter_with_options(workspace_id, request, headers, runtime)

    async def activate_aicenter_async(
        self,
        workspace_id: str,
        request: main_models.ActivateAICenterRequest,
    ) -> main_models.ActivateAICenterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.activate_aicenter_with_options_async(workspace_id, request, headers, runtime)

    def add_members_with_options(
        self,
        request: main_models.AddMembersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.member_arns):
            body['memberArns'] = request.member_arns
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddMembers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/members',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddMembersResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_members_with_options_async(
        self,
        request: main_models.AddMembersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.AddMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.member_arns):
            body['memberArns'] = request.member_arns
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'AddMembers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/members',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddMembersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_members(
        self,
        request: main_models.AddMembersRequest,
    ) -> main_models.AddMembersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.add_members_with_options(request, headers, runtime)

    async def add_members_async(
        self,
        request: main_models.AddMembersRequest,
    ) -> main_models.AddMembersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.add_members_with_options_async(request, headers, runtime)

    def cancel_job_run_with_options(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.CancelJobRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelJobRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelJobRun',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelJobRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_job_run_with_options_async(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.CancelJobRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelJobRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelJobRun',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelJobRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_job_run(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.CancelJobRunRequest,
    ) -> main_models.CancelJobRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.cancel_job_run_with_options(workspace_id, job_run_id, request, headers, runtime)

    async def cancel_job_run_async(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.CancelJobRunRequest,
    ) -> main_models.CancelJobRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.cancel_job_run_with_options_async(workspace_id, job_run_id, request, headers, runtime)

    def cancel_kyuubi_spark_application_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        application_id: str,
        request: main_models.CancelKyuubiSparkApplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelKyuubiSparkApplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelKyuubiSparkApplication',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/application/{DaraURL.percent_encode(application_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelKyuubiSparkApplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_kyuubi_spark_application_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        application_id: str,
        request: main_models.CancelKyuubiSparkApplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelKyuubiSparkApplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelKyuubiSparkApplication',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/application/{DaraURL.percent_encode(application_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelKyuubiSparkApplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_kyuubi_spark_application(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        application_id: str,
        request: main_models.CancelKyuubiSparkApplicationRequest,
    ) -> main_models.CancelKyuubiSparkApplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.cancel_kyuubi_spark_application_with_options(workspace_id, kyuubi_service_id, application_id, request, headers, runtime)

    async def cancel_kyuubi_spark_application_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        application_id: str,
        request: main_models.CancelKyuubiSparkApplicationRequest,
    ) -> main_models.CancelKyuubiSparkApplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.cancel_kyuubi_spark_application_with_options_async(workspace_id, kyuubi_service_id, application_id, request, headers, runtime)

    def cancel_ray_job_with_options(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.CancelRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelRayJobResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CancelRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob/{DaraURL.percent_encode(submission_id)}/cancel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelRayJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_ray_job_with_options_async(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.CancelRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CancelRayJobResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'CancelRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob/{DaraURL.percent_encode(submission_id)}/cancel',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelRayJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_ray_job(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.CancelRayJobRequest,
    ) -> main_models.CancelRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.cancel_ray_job_with_options(workspace_id, submission_id, request, headers, runtime)

    async def cancel_ray_job_async(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.CancelRayJobRequest,
    ) -> main_models.CancelRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.cancel_ray_job_with_options_async(workspace_id, submission_id, request, headers, runtime)

    def change_resource_group_with_options(
        self,
        request: main_models.ChangeResourceGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ChangeResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            query['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/changeResourceGroup',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeResourceGroupResponse(),
            self.call_api(params, req, runtime)
        )

    async def change_resource_group_with_options_async(
        self,
        request: main_models.ChangeResourceGroupRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ChangeResourceGroupResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_id):
            query['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ChangeResourceGroup',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/changeResourceGroup',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ChangeResourceGroupResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def change_resource_group(
        self,
        request: main_models.ChangeResourceGroupRequest,
    ) -> main_models.ChangeResourceGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.change_resource_group_with_options(request, headers, runtime)

    async def change_resource_group_async(
        self,
        request: main_models.ChangeResourceGroupRequest,
    ) -> main_models.ChangeResourceGroupResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.change_resource_group_with_options_async(request, headers, runtime)

    def create_kyuubi_service_with_options(
        self,
        workspace_id: str,
        request: main_models.CreateKyuubiServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateKyuubiServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.compute_instance):
            body['computeInstance'] = request.compute_instance
        if not DaraCore.is_null(request.kyuubi_configs):
            body['kyuubiConfigs'] = request.kyuubi_configs
        if not DaraCore.is_null(request.kyuubi_release_version):
            body['kyuubiReleaseVersion'] = request.kyuubi_release_version
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.public_endpoint_enabled):
            body['publicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.queue):
            body['queue'] = request.queue
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.replica):
            body['replica'] = request.replica
        if not DaraCore.is_null(request.spark_configs):
            body['sparkConfigs'] = request.spark_configs
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateKyuubiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_kyuubi_service_with_options_async(
        self,
        workspace_id: str,
        request: main_models.CreateKyuubiServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateKyuubiServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.compute_instance):
            body['computeInstance'] = request.compute_instance
        if not DaraCore.is_null(request.kyuubi_configs):
            body['kyuubiConfigs'] = request.kyuubi_configs
        if not DaraCore.is_null(request.kyuubi_release_version):
            body['kyuubiReleaseVersion'] = request.kyuubi_release_version
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.public_endpoint_enabled):
            body['publicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.queue):
            body['queue'] = request.queue
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.replica):
            body['replica'] = request.replica
        if not DaraCore.is_null(request.spark_configs):
            body['sparkConfigs'] = request.spark_configs
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateKyuubiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_kyuubi_service(
        self,
        workspace_id: str,
        request: main_models.CreateKyuubiServiceRequest,
    ) -> main_models.CreateKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_kyuubi_service_with_options(workspace_id, request, headers, runtime)

    async def create_kyuubi_service_async(
        self,
        workspace_id: str,
        request: main_models.CreateKyuubiServiceRequest,
    ) -> main_models.CreateKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_kyuubi_service_with_options_async(workspace_id, request, headers, runtime)

    def create_kyuubi_token_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.CreateKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.member_arns):
            body['memberArns'] = request.member_arns
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.spark_role):
            body['sparkRole'] = request.spark_role
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateKyuubiTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_kyuubi_token_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.CreateKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.member_arns):
            body['memberArns'] = request.member_arns
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.spark_role):
            body['sparkRole'] = request.spark_role
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateKyuubiTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_kyuubi_token(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.CreateKyuubiTokenRequest,
    ) -> main_models.CreateKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_kyuubi_token_with_options(workspace_id, kyuubi_service_id, request, headers, runtime)

    async def create_kyuubi_token_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.CreateKyuubiTokenRequest,
    ) -> main_models.CreateKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_kyuubi_token_with_options_async(workspace_id, kyuubi_service_id, request, headers, runtime)

    def create_livy_compute_with_options(
        self,
        workspace_biz_id: str,
        request: main_models.CreateLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auth_type):
            body['authType'] = request.auth_type
        if not DaraCore.is_null(request.auto_start_configuration):
            body['autoStartConfiguration'] = request.auto_start_configuration
        if not DaraCore.is_null(request.auto_stop_configuration):
            body['autoStopConfiguration'] = request.auto_stop_configuration
        if not DaraCore.is_null(request.cpu_limit):
            body['cpuLimit'] = request.cpu_limit
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_public):
            body['enablePublic'] = request.enable_public
        if not DaraCore.is_null(request.environment_id):
            body['environmentId'] = request.environment_id
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.livy_release_version):
            body['livyReleaseVersion'] = request.livy_release_version
        if not DaraCore.is_null(request.livy_server_conf):
            body['livyServerConf'] = request.livy_server_conf
        if not DaraCore.is_null(request.livy_version):
            body['livyVersion'] = request.livy_version
        if not DaraCore.is_null(request.memory_limit):
            body['memoryLimit'] = request.memory_limit
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_name):
            body['networkName'] = request.network_name
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLivyComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_livy_compute_with_options_async(
        self,
        workspace_biz_id: str,
        request: main_models.CreateLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auth_type):
            body['authType'] = request.auth_type
        if not DaraCore.is_null(request.auto_start_configuration):
            body['autoStartConfiguration'] = request.auto_start_configuration
        if not DaraCore.is_null(request.auto_stop_configuration):
            body['autoStopConfiguration'] = request.auto_stop_configuration
        if not DaraCore.is_null(request.cpu_limit):
            body['cpuLimit'] = request.cpu_limit
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_public):
            body['enablePublic'] = request.enable_public
        if not DaraCore.is_null(request.environment_id):
            body['environmentId'] = request.environment_id
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.livy_release_version):
            body['livyReleaseVersion'] = request.livy_release_version
        if not DaraCore.is_null(request.livy_server_conf):
            body['livyServerConf'] = request.livy_server_conf
        if not DaraCore.is_null(request.livy_version):
            body['livyVersion'] = request.livy_version
        if not DaraCore.is_null(request.memory_limit):
            body['memoryLimit'] = request.memory_limit
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_name):
            body['networkName'] = request.network_name
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLivyComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_livy_compute(
        self,
        workspace_biz_id: str,
        request: main_models.CreateLivyComputeRequest,
    ) -> main_models.CreateLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_livy_compute_with_options(workspace_biz_id, request, headers, runtime)

    async def create_livy_compute_async(
        self,
        workspace_biz_id: str,
        request: main_models.CreateLivyComputeRequest,
    ) -> main_models.CreateLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_livy_compute_with_options_async(workspace_biz_id, request, headers, runtime)

    def create_livy_compute_token_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.CreateLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLivyComputeTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_livy_compute_token_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.CreateLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateLivyComputeTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_livy_compute_token(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.CreateLivyComputeTokenRequest,
    ) -> main_models.CreateLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_livy_compute_token_with_options(workspace_biz_id, livy_compute_id, request, headers, runtime)

    async def create_livy_compute_token_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.CreateLivyComputeTokenRequest,
    ) -> main_models.CreateLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_livy_compute_token_with_options_async(workspace_biz_id, livy_compute_id, request, headers, runtime)

    def create_network_service_with_options(
        self,
        workspace_id: str,
        request: main_models.CreateNetworkServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNetworkServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.security_group_id):
            body['securityGroupId'] = request.security_group_id
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.vpc_id):
            body['vpcId'] = request.vpc_id
        if not DaraCore.is_null(request.vswitch_ids):
            body['vswitchIds'] = request.vswitch_ids
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNetworkService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/networkServices',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNetworkServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_network_service_with_options_async(
        self,
        workspace_id: str,
        request: main_models.CreateNetworkServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateNetworkServiceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.security_group_id):
            body['securityGroupId'] = request.security_group_id
        if not DaraCore.is_null(request.type):
            body['type'] = request.type
        if not DaraCore.is_null(request.vpc_id):
            body['vpcId'] = request.vpc_id
        if not DaraCore.is_null(request.vswitch_ids):
            body['vswitchIds'] = request.vswitch_ids
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateNetworkService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/networkServices',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateNetworkServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_network_service(
        self,
        workspace_id: str,
        request: main_models.CreateNetworkServiceRequest,
    ) -> main_models.CreateNetworkServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_network_service_with_options(workspace_id, request, headers, runtime)

    async def create_network_service_async(
        self,
        workspace_id: str,
        request: main_models.CreateNetworkServiceRequest,
    ) -> main_models.CreateNetworkServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_network_service_with_options_async(workspace_id, request, headers, runtime)

    def create_process_definition_with_schedule_with_options(
        self,
        biz_id: str,
        tmp_req: main_models.CreateProcessDefinitionWithScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateProcessDefinitionWithScheduleResponse:
        tmp_req.validate()
        request = main_models.CreateProcessDefinitionWithScheduleShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.global_params):
            request.global_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.global_params, 'globalParams', 'json')
        if not DaraCore.is_null(tmp_req.schedule):
            request.schedule_shrink = Utils.array_to_string_with_specified_style(tmp_req.schedule, 'schedule', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        if not DaraCore.is_null(tmp_req.task_definition_json):
            request.task_definition_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_definition_json, 'taskDefinitionJson', 'json')
        if not DaraCore.is_null(tmp_req.task_relation_json):
            request.task_relation_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_relation_json, 'taskRelationJson', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_email_address):
            query['alertEmailAddress'] = request.alert_email_address
        if not DaraCore.is_null(request.description):
            query['description'] = request.description
        if not DaraCore.is_null(request.execution_type):
            query['executionType'] = request.execution_type
        if not DaraCore.is_null(request.global_params_shrink):
            query['globalParams'] = request.global_params_shrink
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.publish):
            query['publish'] = request.publish
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_queue):
            query['resourceQueue'] = request.resource_queue
        if not DaraCore.is_null(request.retry_times):
            query['retryTimes'] = request.retry_times
        if not DaraCore.is_null(request.run_as):
            query['runAs'] = request.run_as
        if not DaraCore.is_null(request.schedule_shrink):
            query['schedule'] = request.schedule_shrink
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.task_definition_json_shrink):
            query['taskDefinitionJson'] = request.task_definition_json_shrink
        if not DaraCore.is_null(request.task_parallelism):
            query['taskParallelism'] = request.task_parallelism
        if not DaraCore.is_null(request.task_relation_json_shrink):
            query['taskRelationJson'] = request.task_relation_json_shrink
        if not DaraCore.is_null(request.timeout):
            query['timeout'] = request.timeout
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProcessDefinitionWithSchedule',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/process-definition',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProcessDefinitionWithScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_process_definition_with_schedule_with_options_async(
        self,
        biz_id: str,
        tmp_req: main_models.CreateProcessDefinitionWithScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateProcessDefinitionWithScheduleResponse:
        tmp_req.validate()
        request = main_models.CreateProcessDefinitionWithScheduleShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.global_params):
            request.global_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.global_params, 'globalParams', 'json')
        if not DaraCore.is_null(tmp_req.schedule):
            request.schedule_shrink = Utils.array_to_string_with_specified_style(tmp_req.schedule, 'schedule', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        if not DaraCore.is_null(tmp_req.task_definition_json):
            request.task_definition_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_definition_json, 'taskDefinitionJson', 'json')
        if not DaraCore.is_null(tmp_req.task_relation_json):
            request.task_relation_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_relation_json, 'taskRelationJson', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_email_address):
            query['alertEmailAddress'] = request.alert_email_address
        if not DaraCore.is_null(request.description):
            query['description'] = request.description
        if not DaraCore.is_null(request.execution_type):
            query['executionType'] = request.execution_type
        if not DaraCore.is_null(request.global_params_shrink):
            query['globalParams'] = request.global_params_shrink
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.publish):
            query['publish'] = request.publish
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_queue):
            query['resourceQueue'] = request.resource_queue
        if not DaraCore.is_null(request.retry_times):
            query['retryTimes'] = request.retry_times
        if not DaraCore.is_null(request.run_as):
            query['runAs'] = request.run_as
        if not DaraCore.is_null(request.schedule_shrink):
            query['schedule'] = request.schedule_shrink
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.task_definition_json_shrink):
            query['taskDefinitionJson'] = request.task_definition_json_shrink
        if not DaraCore.is_null(request.task_parallelism):
            query['taskParallelism'] = request.task_parallelism
        if not DaraCore.is_null(request.task_relation_json_shrink):
            query['taskRelationJson'] = request.task_relation_json_shrink
        if not DaraCore.is_null(request.timeout):
            query['timeout'] = request.timeout
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateProcessDefinitionWithSchedule',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/process-definition',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateProcessDefinitionWithScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_process_definition_with_schedule(
        self,
        biz_id: str,
        request: main_models.CreateProcessDefinitionWithScheduleRequest,
    ) -> main_models.CreateProcessDefinitionWithScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_process_definition_with_schedule_with_options(biz_id, request, headers, runtime)

    async def create_process_definition_with_schedule_async(
        self,
        biz_id: str,
        request: main_models.CreateProcessDefinitionWithScheduleRequest,
    ) -> main_models.CreateProcessDefinitionWithScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_process_definition_with_schedule_with_options_async(biz_id, request, headers, runtime)

    def create_ray_cluster_with_options(
        self,
        workspace_id: str,
        request: main_models.CreateRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_metrics_upload):
            body['enableMetricsUpload'] = request.enable_metrics_upload
        if not DaraCore.is_null(request.extra_param):
            body['extraParam'] = request.extra_param
        if not DaraCore.is_null(request.head_spec):
            body['headSpec'] = request.head_spec
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_service_name):
            body['networkServiceName'] = request.network_service_name
        if not DaraCore.is_null(request.sls_log_store):
            body['slsLogStore'] = request.sls_log_store
        if not DaraCore.is_null(request.sls_project):
            body['slsProject'] = request.sls_project
        if not DaraCore.is_null(request.volume_ids):
            body['volumeIds'] = request.volume_ids
        if not DaraCore.is_null(request.worker_spec):
            body['workerSpec'] = request.worker_spec
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateRayClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_ray_cluster_with_options_async(
        self,
        workspace_id: str,
        request: main_models.CreateRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_metrics_upload):
            body['enableMetricsUpload'] = request.enable_metrics_upload
        if not DaraCore.is_null(request.extra_param):
            body['extraParam'] = request.extra_param
        if not DaraCore.is_null(request.head_spec):
            body['headSpec'] = request.head_spec
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_service_name):
            body['networkServiceName'] = request.network_service_name
        if not DaraCore.is_null(request.sls_log_store):
            body['slsLogStore'] = request.sls_log_store
        if not DaraCore.is_null(request.sls_project):
            body['slsProject'] = request.sls_project
        if not DaraCore.is_null(request.volume_ids):
            body['volumeIds'] = request.volume_ids
        if not DaraCore.is_null(request.worker_spec):
            body['workerSpec'] = request.worker_spec
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateRayClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_ray_cluster(
        self,
        workspace_id: str,
        request: main_models.CreateRayClusterRequest,
    ) -> main_models.CreateRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_ray_cluster_with_options(workspace_id, request, headers, runtime)

    async def create_ray_cluster_async(
        self,
        workspace_id: str,
        request: main_models.CreateRayClusterRequest,
    ) -> main_models.CreateRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_ray_cluster_with_options_async(workspace_id, request, headers, runtime)

    def create_secret_value_with_options(
        self,
        workspace_id: str,
        request: main_models.CreateSecretValueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSecretValueResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.comment):
            body['comment'] = request.comment
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSecretValue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/secret',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSecretValueResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_secret_value_with_options_async(
        self,
        workspace_id: str,
        request: main_models.CreateSecretValueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSecretValueResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.comment):
            body['comment'] = request.comment
        if not DaraCore.is_null(request.content):
            body['content'] = request.content
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSecretValue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/secret',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSecretValueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_secret_value(
        self,
        workspace_id: str,
        request: main_models.CreateSecretValueRequest,
    ) -> main_models.CreateSecretValueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_secret_value_with_options(workspace_id, request, headers, runtime)

    async def create_secret_value_async(
        self,
        workspace_id: str,
        request: main_models.CreateSecretValueRequest,
    ) -> main_models.CreateSecretValueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_secret_value_with_options_async(workspace_id, request, headers, runtime)

    def create_session_cluster_with_options(
        self,
        workspace_id: str,
        request: main_models.CreateSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.application_configs):
            body['applicationConfigs'] = request.application_configs
        if not DaraCore.is_null(request.auto_start_configuration):
            body['autoStartConfiguration'] = request.auto_start_configuration
        if not DaraCore.is_null(request.auto_stop_configuration):
            body['autoStopConfiguration'] = request.auto_stop_configuration
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.env_id):
            body['envId'] = request.env_id
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.public_endpoint_enabled):
            body['publicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSessionClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_session_cluster_with_options_async(
        self,
        workspace_id: str,
        request: main_models.CreateSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.application_configs):
            body['applicationConfigs'] = request.application_configs
        if not DaraCore.is_null(request.auto_start_configuration):
            body['autoStartConfiguration'] = request.auto_start_configuration
        if not DaraCore.is_null(request.auto_stop_configuration):
            body['autoStopConfiguration'] = request.auto_stop_configuration
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.env_id):
            body['envId'] = request.env_id
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.kind):
            body['kind'] = request.kind
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.public_endpoint_enabled):
            body['publicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSessionClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_session_cluster(
        self,
        workspace_id: str,
        request: main_models.CreateSessionClusterRequest,
    ) -> main_models.CreateSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_session_cluster_with_options(workspace_id, request, headers, runtime)

    async def create_session_cluster_async(
        self,
        workspace_id: str,
        request: main_models.CreateSessionClusterRequest,
    ) -> main_models.CreateSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_session_cluster_with_options_async(workspace_id, request, headers, runtime)

    def create_sql_statement_with_options(
        self,
        workspace_id: str,
        request: main_models.CreateSqlStatementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSqlStatementResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.code_content):
            body['codeContent'] = request.code_content
        if not DaraCore.is_null(request.default_catalog):
            body['defaultCatalog'] = request.default_catalog
        if not DaraCore.is_null(request.default_database):
            body['defaultDatabase'] = request.default_database
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.sql_compute_id):
            body['sqlComputeId'] = request.sql_compute_id
        if not DaraCore.is_null(request.task_biz_id):
            body['taskBizId'] = request.task_biz_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSqlStatement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/statement',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSqlStatementResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_sql_statement_with_options_async(
        self,
        workspace_id: str,
        request: main_models.CreateSqlStatementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSqlStatementResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.code_content):
            body['codeContent'] = request.code_content
        if not DaraCore.is_null(request.default_catalog):
            body['defaultCatalog'] = request.default_catalog
        if not DaraCore.is_null(request.default_database):
            body['defaultDatabase'] = request.default_database
        if not DaraCore.is_null(request.limit):
            body['limit'] = request.limit
        if not DaraCore.is_null(request.sql_compute_id):
            body['sqlComputeId'] = request.sql_compute_id
        if not DaraCore.is_null(request.task_biz_id):
            body['taskBizId'] = request.task_biz_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSqlStatement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/statement',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSqlStatementResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_sql_statement(
        self,
        workspace_id: str,
        request: main_models.CreateSqlStatementRequest,
    ) -> main_models.CreateSqlStatementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_sql_statement_with_options(workspace_id, request, headers, runtime)

    async def create_sql_statement_async(
        self,
        workspace_id: str,
        request: main_models.CreateSqlStatementRequest,
    ) -> main_models.CreateSqlStatementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_sql_statement_with_options_async(workspace_id, request, headers, runtime)

    def create_workspace_with_options(
        self,
        request: main_models.CreateWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_renew):
            body['autoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.auto_renew_period):
            body['autoRenewPeriod'] = request.auto_renew_period
        if not DaraCore.is_null(request.auto_renew_period_unit):
            body['autoRenewPeriodUnit'] = request.auto_renew_period_unit
        if not DaraCore.is_null(request.auto_start_session_cluster):
            body['autoStartSessionCluster'] = request.auto_start_session_cluster
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.dlf_catalog_id):
            body['dlfCatalogId'] = request.dlf_catalog_id
        if not DaraCore.is_null(request.dlf_type):
            body['dlfType'] = request.dlf_type
        if not DaraCore.is_null(request.duration):
            body['duration'] = request.duration
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.oss_bucket):
            body['ossBucket'] = request.oss_bucket
        if not DaraCore.is_null(request.payment_duration_unit):
            body['paymentDurationUnit'] = request.payment_duration_unit
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.promotion_option_no):
            body['promotionOptionNo'] = request.promotion_option_no
        if not DaraCore.is_null(request.ram_role_name):
            body['ramRoleName'] = request.ram_role_name
        if not DaraCore.is_null(request.release_type):
            body['releaseType'] = request.release_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_spec):
            body['resourceSpec'] = request.resource_spec
        if not DaraCore.is_null(request.tag):
            body['tag'] = request.tag
        if not DaraCore.is_null(request.workspace_name):
            body['workspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_workspace_with_options_async(
        self,
        request: main_models.CreateWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_renew):
            body['autoRenew'] = request.auto_renew
        if not DaraCore.is_null(request.auto_renew_period):
            body['autoRenewPeriod'] = request.auto_renew_period
        if not DaraCore.is_null(request.auto_renew_period_unit):
            body['autoRenewPeriodUnit'] = request.auto_renew_period_unit
        if not DaraCore.is_null(request.auto_start_session_cluster):
            body['autoStartSessionCluster'] = request.auto_start_session_cluster
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.dlf_catalog_id):
            body['dlfCatalogId'] = request.dlf_catalog_id
        if not DaraCore.is_null(request.dlf_type):
            body['dlfType'] = request.dlf_type
        if not DaraCore.is_null(request.duration):
            body['duration'] = request.duration
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.oss_bucket):
            body['ossBucket'] = request.oss_bucket
        if not DaraCore.is_null(request.payment_duration_unit):
            body['paymentDurationUnit'] = request.payment_duration_unit
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.promotion_option_no):
            body['promotionOptionNo'] = request.promotion_option_no
        if not DaraCore.is_null(request.ram_role_name):
            body['ramRoleName'] = request.ram_role_name
        if not DaraCore.is_null(request.release_type):
            body['releaseType'] = request.release_type
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_spec):
            body['resourceSpec'] = request.resource_spec
        if not DaraCore.is_null(request.tag):
            body['tag'] = request.tag
        if not DaraCore.is_null(request.workspace_name):
            body['workspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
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
        headers = {}
        return self.create_workspace_with_options(request, headers, runtime)

    async def create_workspace_async(
        self,
        request: main_models.CreateWorkspaceRequest,
    ) -> main_models.CreateWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_workspace_with_options_async(request, headers, runtime)

    def create_workspace_queue_with_options(
        self,
        request: main_models.CreateWorkspaceQueueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceQueueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.preheat):
            body['preheat'] = request.preheat
        if not DaraCore.is_null(request.queue_category):
            body['queueCategory'] = request.queue_category
        if not DaraCore.is_null(request.resource_spec):
            body['resourceSpec'] = request.resource_spec
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_queue_name):
            body['workspaceQueueName'] = request.workspace_queue_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspaceQueue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/queues',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWorkspaceQueueResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_workspace_queue_with_options_async(
        self,
        request: main_models.CreateWorkspaceQueueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateWorkspaceQueueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.payment_type):
            body['paymentType'] = request.payment_type
        if not DaraCore.is_null(request.preheat):
            body['preheat'] = request.preheat
        if not DaraCore.is_null(request.queue_category):
            body['queueCategory'] = request.queue_category
        if not DaraCore.is_null(request.resource_spec):
            body['resourceSpec'] = request.resource_spec
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_queue_name):
            body['workspaceQueueName'] = request.workspace_queue_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWorkspaceQueue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/queues',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWorkspaceQueueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_workspace_queue(
        self,
        request: main_models.CreateWorkspaceQueueRequest,
    ) -> main_models.CreateWorkspaceQueueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_workspace_queue_with_options(request, headers, runtime)

    async def create_workspace_queue_async(
        self,
        request: main_models.CreateWorkspaceQueueRequest,
    ) -> main_models.CreateWorkspaceQueueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_workspace_queue_with_options_async(request, headers, runtime)

    def delete_kyuubi_service_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKyuubiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_kyuubi_service_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKyuubiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_kyuubi_service(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.DeleteKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_kyuubi_service_with_options(workspace_id, kyuubi_service_id, headers, runtime)

    async def delete_kyuubi_service_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.DeleteKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_kyuubi_service_with_options_async(workspace_id, kyuubi_service_id, headers, runtime)

    def delete_kyuubi_token_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.DeleteKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKyuubiTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_kyuubi_token_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.DeleteKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteKyuubiTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_kyuubi_token(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.DeleteKyuubiTokenRequest,
    ) -> main_models.DeleteKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_kyuubi_token_with_options(workspace_id, kyuubi_service_id, token_id, request, headers, runtime)

    async def delete_kyuubi_token_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.DeleteKyuubiTokenRequest,
    ) -> main_models.DeleteKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_kyuubi_token_with_options_async(workspace_id, kyuubi_service_id, token_id, request, headers, runtime)

    def delete_livy_compute_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.DeleteLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLivyComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_livy_compute_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.DeleteLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLivyComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_livy_compute(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.DeleteLivyComputeRequest,
    ) -> main_models.DeleteLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_livy_compute_with_options(workspace_biz_id, livy_compute_id, request, headers, runtime)

    async def delete_livy_compute_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.DeleteLivyComputeRequest,
    ) -> main_models.DeleteLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_livy_compute_with_options_async(workspace_biz_id, livy_compute_id, request, headers, runtime)

    def delete_livy_compute_token_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.DeleteLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLivyComputeTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_livy_compute_token_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.DeleteLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteLivyComputeTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_livy_compute_token(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.DeleteLivyComputeTokenRequest,
    ) -> main_models.DeleteLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_livy_compute_token_with_options(workspace_biz_id, livy_compute_id, token_id, request, headers, runtime)

    async def delete_livy_compute_token_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.DeleteLivyComputeTokenRequest,
    ) -> main_models.DeleteLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_livy_compute_token_with_options_async(workspace_biz_id, livy_compute_id, token_id, request, headers, runtime)

    def delete_ray_cluster_with_options(
        self,
        workspace_id: str,
        cluster_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRayClusterResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRayClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_ray_cluster_with_options_async(
        self,
        workspace_id: str,
        cluster_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteRayClusterResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteRayClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_ray_cluster(
        self,
        workspace_id: str,
        cluster_id: str,
    ) -> main_models.DeleteRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_ray_cluster_with_options(workspace_id, cluster_id, headers, runtime)

    async def delete_ray_cluster_async(
        self,
        workspace_id: str,
        cluster_id: str,
    ) -> main_models.DeleteRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_ray_cluster_with_options_async(workspace_id, cluster_id, headers, runtime)

    def delete_secret_value_with_options(
        self,
        workspace_id: str,
        secret_id: str,
        request: main_models.DeleteSecretValueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSecretValueResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSecretValue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/secret/{DaraURL.percent_encode(secret_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSecretValueResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_secret_value_with_options_async(
        self,
        workspace_id: str,
        secret_id: str,
        request: main_models.DeleteSecretValueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSecretValueResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteSecretValue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/secret/{DaraURL.percent_encode(secret_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSecretValueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_secret_value(
        self,
        workspace_id: str,
        secret_id: str,
        request: main_models.DeleteSecretValueRequest,
    ) -> main_models.DeleteSecretValueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_secret_value_with_options(workspace_id, secret_id, request, headers, runtime)

    async def delete_secret_value_async(
        self,
        workspace_id: str,
        secret_id: str,
        request: main_models.DeleteSecretValueRequest,
    ) -> main_models.DeleteSecretValueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_secret_value_with_options_async(workspace_id, secret_id, request, headers, runtime)

    def delete_workspace_with_options(
        self,
        workspace_id: str,
        request: main_models.DeleteWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_workspace_with_options_async(
        self,
        workspace_id: str,
        request: main_models.DeleteWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_workspace(
        self,
        workspace_id: str,
        request: main_models.DeleteWorkspaceRequest,
    ) -> main_models.DeleteWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_workspace_with_options(workspace_id, request, headers, runtime)

    async def delete_workspace_async(
        self,
        workspace_id: str,
        request: main_models.DeleteWorkspaceRequest,
    ) -> main_models.DeleteWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_workspace_with_options_async(workspace_id, request, headers, runtime)

    def delete_workspace_queue_with_options(
        self,
        workspace_id: str,
        workspace_queue_name: str,
        request: main_models.DeleteWorkspaceQueueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkspaceQueueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkspaceQueue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/queues/{DaraURL.percent_encode(workspace_queue_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkspaceQueueResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_workspace_queue_with_options_async(
        self,
        workspace_id: str,
        workspace_queue_name: str,
        request: main_models.DeleteWorkspaceQueueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWorkspaceQueueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteWorkspaceQueue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/queues/{DaraURL.percent_encode(workspace_queue_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteWorkspaceQueueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_workspace_queue(
        self,
        workspace_id: str,
        workspace_queue_name: str,
        request: main_models.DeleteWorkspaceQueueRequest,
    ) -> main_models.DeleteWorkspaceQueueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_workspace_queue_with_options(workspace_id, workspace_queue_name, request, headers, runtime)

    async def delete_workspace_queue_async(
        self,
        workspace_id: str,
        workspace_queue_name: str,
        request: main_models.DeleteWorkspaceQueueRequest,
    ) -> main_models.DeleteWorkspaceQueueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_workspace_queue_with_options_async(workspace_id, workspace_queue_name, request, headers, runtime)

    def edit_workspace_queue_with_options(
        self,
        request: main_models.EditWorkspaceQueueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EditWorkspaceQueueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.environments):
            body['environments'] = request.environments
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.resource_spec):
            body['resourceSpec'] = request.resource_spec
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_queue_name):
            body['workspaceQueueName'] = request.workspace_queue_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EditWorkspaceQueue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/queues/action/edit',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EditWorkspaceQueueResponse(),
            self.call_api(params, req, runtime)
        )

    async def edit_workspace_queue_with_options_async(
        self,
        request: main_models.EditWorkspaceQueueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.EditWorkspaceQueueResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.environments):
            body['environments'] = request.environments
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        if not DaraCore.is_null(request.resource_spec):
            body['resourceSpec'] = request.resource_spec
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_queue_name):
            body['workspaceQueueName'] = request.workspace_queue_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'EditWorkspaceQueue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/queues/action/edit',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EditWorkspaceQueueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def edit_workspace_queue(
        self,
        request: main_models.EditWorkspaceQueueRequest,
    ) -> main_models.EditWorkspaceQueueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.edit_workspace_queue_with_options(request, headers, runtime)

    async def edit_workspace_queue_async(
        self,
        request: main_models.EditWorkspaceQueueRequest,
    ) -> main_models.EditWorkspaceQueueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.edit_workspace_queue_with_options_async(request, headers, runtime)

    def generate_task_codes_with_options(
        self,
        biz_id: str,
        request: main_models.GenerateTaskCodesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GenerateTaskCodesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gen_num):
            query['genNum'] = request.gen_num
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateTaskCodes',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/task-definition/gen-task-codes',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateTaskCodesResponse(),
            self.call_api(params, req, runtime)
        )

    async def generate_task_codes_with_options_async(
        self,
        biz_id: str,
        request: main_models.GenerateTaskCodesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GenerateTaskCodesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gen_num):
            query['genNum'] = request.gen_num
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateTaskCodes',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/task-definition/gen-task-codes',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateTaskCodesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def generate_task_codes(
        self,
        biz_id: str,
        request: main_models.GenerateTaskCodesRequest,
    ) -> main_models.GenerateTaskCodesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.generate_task_codes_with_options(biz_id, request, headers, runtime)

    async def generate_task_codes_async(
        self,
        biz_id: str,
        request: main_models.GenerateTaskCodesRequest,
    ) -> main_models.GenerateTaskCodesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.generate_task_codes_with_options_async(biz_id, request, headers, runtime)

    def get_aicenter_state_with_options(
        self,
        workspace_id: str,
        request: main_models.GetAICenterStateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAICenterStateResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAICenterState',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/aicenter',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAICenterStateResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_aicenter_state_with_options_async(
        self,
        workspace_id: str,
        request: main_models.GetAICenterStateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetAICenterStateResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetAICenterState',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/aicenter',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAICenterStateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_aicenter_state(
        self,
        workspace_id: str,
        request: main_models.GetAICenterStateRequest,
    ) -> main_models.GetAICenterStateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_aicenter_state_with_options(workspace_id, request, headers, runtime)

    async def get_aicenter_state_async(
        self,
        workspace_id: str,
        request: main_models.GetAICenterStateRequest,
    ) -> main_models.GetAICenterStateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_aicenter_state_with_options_async(workspace_id, request, headers, runtime)

    def get_cache_cluster_with_options(
        self,
        cache_cluster_id: str,
        request: main_models.GetCacheClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCacheClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCacheCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cache/{DaraURL.percent_encode(cache_cluster_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCacheClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_cache_cluster_with_options_async(
        self,
        cache_cluster_id: str,
        request: main_models.GetCacheClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCacheClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCacheCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cache/{DaraURL.percent_encode(cache_cluster_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCacheClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_cache_cluster(
        self,
        cache_cluster_id: str,
        request: main_models.GetCacheClusterRequest,
    ) -> main_models.GetCacheClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_cache_cluster_with_options(cache_cluster_id, request, headers, runtime)

    async def get_cache_cluster_async(
        self,
        cache_cluster_id: str,
        request: main_models.GetCacheClusterRequest,
    ) -> main_models.GetCacheClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_cache_cluster_with_options_async(cache_cluster_id, request, headers, runtime)

    def get_cu_hours_with_options(
        self,
        workspace_id: str,
        queue: str,
        request: main_models.GetCuHoursRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCuHoursResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCuHours',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/metric/cuHours/{DaraURL.percent_encode(queue)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCuHoursResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_cu_hours_with_options_async(
        self,
        workspace_id: str,
        queue: str,
        request: main_models.GetCuHoursRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCuHoursResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCuHours',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/metric/cuHours/{DaraURL.percent_encode(queue)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCuHoursResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_cu_hours(
        self,
        workspace_id: str,
        queue: str,
        request: main_models.GetCuHoursRequest,
    ) -> main_models.GetCuHoursResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_cu_hours_with_options(workspace_id, queue, request, headers, runtime)

    async def get_cu_hours_async(
        self,
        workspace_id: str,
        queue: str,
        request: main_models.GetCuHoursRequest,
    ) -> main_models.GetCuHoursResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_cu_hours_with_options_async(workspace_id, queue, request, headers, runtime)

    def get_doctor_application_with_options(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetDoctorApplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDoctorApplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.locale):
            query['locale'] = request.locale
        if not DaraCore.is_null(request.query_time):
            query['queryTime'] = request.query_time
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDoctorApplication',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/runs/{DaraURL.percent_encode(run_id)}/action/getDoctorApplication',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDoctorApplicationResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_doctor_application_with_options_async(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetDoctorApplicationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetDoctorApplicationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.locale):
            query['locale'] = request.locale
        if not DaraCore.is_null(request.query_time):
            query['queryTime'] = request.query_time
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetDoctorApplication',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/runs/{DaraURL.percent_encode(run_id)}/action/getDoctorApplication',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetDoctorApplicationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_doctor_application(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetDoctorApplicationRequest,
    ) -> main_models.GetDoctorApplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_doctor_application_with_options(workspace_id, run_id, request, headers, runtime)

    async def get_doctor_application_async(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetDoctorApplicationRequest,
    ) -> main_models.GetDoctorApplicationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_doctor_application_with_options_async(workspace_id, run_id, request, headers, runtime)

    def get_job_run_with_options(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.GetJobRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobRun',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_job_run_with_options_async(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.GetJobRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetJobRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetJobRun',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetJobRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_job_run(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.GetJobRunRequest,
    ) -> main_models.GetJobRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_job_run_with_options(workspace_id, job_run_id, request, headers, runtime)

    async def get_job_run_async(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.GetJobRunRequest,
    ) -> main_models.GetJobRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_job_run_with_options_async(workspace_id, job_run_id, request, headers, runtime)

    def get_kyuubi_service_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKyuubiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_kyuubi_service_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKyuubiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_kyuubi_service(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.GetKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_kyuubi_service_with_options(workspace_id, kyuubi_service_id, headers, runtime)

    async def get_kyuubi_service_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.GetKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_kyuubi_service_with_options_async(workspace_id, kyuubi_service_id, headers, runtime)

    def get_kyuubi_token_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.GetKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKyuubiTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_kyuubi_token_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.GetKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetKyuubiTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_kyuubi_token(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.GetKyuubiTokenRequest,
    ) -> main_models.GetKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_kyuubi_token_with_options(workspace_id, kyuubi_service_id, token_id, request, headers, runtime)

    async def get_kyuubi_token_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.GetKyuubiTokenRequest,
    ) -> main_models.GetKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_kyuubi_token_with_options_async(workspace_id, kyuubi_service_id, token_id, request, headers, runtime)

    def get_livy_compute_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.GetLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLivyComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_livy_compute_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.GetLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLivyComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_livy_compute(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.GetLivyComputeRequest,
    ) -> main_models.GetLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_livy_compute_with_options(workspace_biz_id, livy_compute_id, request, headers, runtime)

    async def get_livy_compute_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.GetLivyComputeRequest,
    ) -> main_models.GetLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_livy_compute_with_options_async(workspace_biz_id, livy_compute_id, request, headers, runtime)

    def get_livy_compute_token_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.GetLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLivyComputeTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_livy_compute_token_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.GetLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetLivyComputeTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_livy_compute_token(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.GetLivyComputeTokenRequest,
    ) -> main_models.GetLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_livy_compute_token_with_options(workspace_biz_id, livy_compute_id, token_id, request, headers, runtime)

    async def get_livy_compute_token_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.GetLivyComputeTokenRequest,
    ) -> main_models.GetLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_livy_compute_token_with_options_async(workspace_biz_id, livy_compute_id, token_id, request, headers, runtime)

    def get_ray_cluster_with_options(
        self,
        workspace_id: str,
        cluster_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRayClusterResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRayClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ray_cluster_with_options_async(
        self,
        workspace_id: str,
        cluster_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRayClusterResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRayClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ray_cluster(
        self,
        workspace_id: str,
        cluster_id: str,
    ) -> main_models.GetRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_ray_cluster_with_options(workspace_id, cluster_id, headers, runtime)

    async def get_ray_cluster_async(
        self,
        workspace_id: str,
        cluster_id: str,
    ) -> main_models.GetRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_ray_cluster_with_options_async(workspace_id, cluster_id, headers, runtime)

    def get_ray_job_with_options(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.GetRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRayJobResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob/{DaraURL.percent_encode(submission_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRayJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ray_job_with_options_async(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.GetRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRayJobResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob/{DaraURL.percent_encode(submission_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRayJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ray_job(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.GetRayJobRequest,
    ) -> main_models.GetRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_ray_job_with_options(workspace_id, submission_id, request, headers, runtime)

    async def get_ray_job_async(
        self,
        workspace_id: str,
        submission_id: str,
        request: main_models.GetRayJobRequest,
    ) -> main_models.GetRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_ray_job_with_options_async(workspace_id, submission_id, request, headers, runtime)

    def get_ray_log_with_options(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.GetRayLogRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRayLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['bucketName'] = request.bucket_name
        if not DaraCore.is_null(request.path):
            query['path'] = request.path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRayLog',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/ray/{DaraURL.percent_encode(instance_id)}/log',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRayLogResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_ray_log_with_options_async(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.GetRayLogRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRayLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['bucketName'] = request.bucket_name
        if not DaraCore.is_null(request.path):
            query['path'] = request.path
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRayLog',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/ray/{DaraURL.percent_encode(instance_id)}/log',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRayLogResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_ray_log(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.GetRayLogRequest,
    ) -> main_models.GetRayLogResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_ray_log_with_options(workspace_id, instance_id, request, headers, runtime)

    async def get_ray_log_async(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.GetRayLogRequest,
    ) -> main_models.GetRayLogResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_ray_log_with_options_async(workspace_id, instance_id, request, headers, runtime)

    def get_run_configuration_with_options(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetRunConfigurationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRunConfigurationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRunConfiguration',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/runs/{DaraURL.percent_encode(run_id)}/action/getRunConfiguration',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRunConfigurationResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_run_configuration_with_options_async(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetRunConfigurationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetRunConfigurationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRunConfiguration',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/runs/{DaraURL.percent_encode(run_id)}/action/getRunConfiguration',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRunConfigurationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_run_configuration(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetRunConfigurationRequest,
    ) -> main_models.GetRunConfigurationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_run_configuration_with_options(workspace_id, run_id, request, headers, runtime)

    async def get_run_configuration_async(
        self,
        workspace_id: str,
        run_id: str,
        request: main_models.GetRunConfigurationRequest,
    ) -> main_models.GetRunConfigurationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_run_configuration_with_options_async(workspace_id, run_id, request, headers, runtime)

    def get_session_cluster_with_options(
        self,
        workspace_id: str,
        session_cluster_id: str,
        request: main_models.GetSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters/{DaraURL.percent_encode(session_cluster_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_session_cluster_with_options_async(
        self,
        workspace_id: str,
        session_cluster_id: str,
        request: main_models.GetSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters/{DaraURL.percent_encode(session_cluster_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSessionClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_session_cluster(
        self,
        workspace_id: str,
        session_cluster_id: str,
        request: main_models.GetSessionClusterRequest,
    ) -> main_models.GetSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_session_cluster_with_options(workspace_id, session_cluster_id, request, headers, runtime)

    async def get_session_cluster_async(
        self,
        workspace_id: str,
        session_cluster_id: str,
        request: main_models.GetSessionClusterRequest,
    ) -> main_models.GetSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_session_cluster_with_options_async(workspace_id, session_cluster_id, request, headers, runtime)

    def get_sql_statement_with_options(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.GetSqlStatementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSqlStatementResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSqlStatement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/statement/{DaraURL.percent_encode(statement_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSqlStatementResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_sql_statement_with_options_async(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.GetSqlStatementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSqlStatementResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSqlStatement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/statement/{DaraURL.percent_encode(statement_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSqlStatementResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_sql_statement(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.GetSqlStatementRequest,
    ) -> main_models.GetSqlStatementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_sql_statement_with_options(workspace_id, statement_id, request, headers, runtime)

    async def get_sql_statement_async(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.GetSqlStatementRequest,
    ) -> main_models.GetSqlStatementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_sql_statement_with_options_async(workspace_id, statement_id, request, headers, runtime)

    def get_template_with_options(
        self,
        workspace_biz_id: str,
        request: main_models.GetTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.template_biz_id):
            query['templateBizId'] = request.template_biz_id
        if not DaraCore.is_null(request.template_type):
            query['templateType'] = request.template_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTemplate',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/template',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_template_with_options_async(
        self,
        workspace_biz_id: str,
        request: main_models.GetTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.template_biz_id):
            query['templateBizId'] = request.template_biz_id
        if not DaraCore.is_null(request.template_type):
            query['templateType'] = request.template_type
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTemplate',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/template',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_template(
        self,
        workspace_biz_id: str,
        request: main_models.GetTemplateRequest,
    ) -> main_models.GetTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_template_with_options(workspace_biz_id, request, headers, runtime)

    async def get_template_async(
        self,
        workspace_biz_id: str,
        request: main_models.GetTemplateRequest,
    ) -> main_models.GetTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_template_with_options_async(workspace_biz_id, request, headers, runtime)

    def get_workspace_with_options(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_workspace_with_options_async(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_workspace(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceRequest,
    ) -> main_models.GetWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_workspace_with_options(workspace_id, request, headers, runtime)

    async def get_workspace_async(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceRequest,
    ) -> main_models.GetWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_workspace_with_options_async(workspace_id, request, headers, runtime)

    def get_workspace_operation_with_options(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceOperationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceOperationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.operation_id):
            query['operationId'] = request.operation_id
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspaceOperation',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/action/getWorkspaceOperation',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceOperationResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_workspace_operation_with_options_async(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceOperationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetWorkspaceOperationResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.operation_id):
            query['operationId'] = request.operation_id
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetWorkspaceOperation',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/action/getWorkspaceOperation',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetWorkspaceOperationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_workspace_operation(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceOperationRequest,
    ) -> main_models.GetWorkspaceOperationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_workspace_operation_with_options(workspace_id, request, headers, runtime)

    async def get_workspace_operation_async(
        self,
        workspace_id: str,
        request: main_models.GetWorkspaceOperationRequest,
    ) -> main_models.GetWorkspaceOperationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_workspace_operation_with_options_async(workspace_id, request, headers, runtime)

    def grant_role_to_users_with_options(
        self,
        request: main_models.GrantRoleToUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GrantRoleToUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.user_arns):
            body['userArns'] = request.user_arns
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GrantRoleToUsers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/roles/grant',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GrantRoleToUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def grant_role_to_users_with_options_async(
        self,
        request: main_models.GrantRoleToUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GrantRoleToUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.user_arns):
            body['userArns'] = request.user_arns
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'GrantRoleToUsers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/roles/grant',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GrantRoleToUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def grant_role_to_users(
        self,
        request: main_models.GrantRoleToUsersRequest,
    ) -> main_models.GrantRoleToUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.grant_role_to_users_with_options(request, headers, runtime)

    async def grant_role_to_users_async(
        self,
        request: main_models.GrantRoleToUsersRequest,
    ) -> main_models.GrantRoleToUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.grant_role_to_users_with_options_async(request, headers, runtime)

    def list_catalogs_with_options(
        self,
        workspace_id: str,
        request: main_models.ListCatalogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCatalogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.environment):
            query['environment'] = request.environment
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCatalogs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/catalogs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCatalogsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_catalogs_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListCatalogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCatalogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.environment):
            query['environment'] = request.environment
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCatalogs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/catalogs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCatalogsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_catalogs(
        self,
        workspace_id: str,
        request: main_models.ListCatalogsRequest,
    ) -> main_models.ListCatalogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_catalogs_with_options(workspace_id, request, headers, runtime)

    async def list_catalogs_async(
        self,
        workspace_id: str,
        request: main_models.ListCatalogsRequest,
    ) -> main_models.ListCatalogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_catalogs_with_options_async(workspace_id, request, headers, runtime)

    def list_executor_logs_with_options(
        self,
        workspace_id: str,
        job_run_id: str,
        executor_id: str,
        request: main_models.ListExecutorLogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListExecutorLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.log_type):
            query['logType'] = request.log_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExecutorLogs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}/executors/{DaraURL.percent_encode(executor_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExecutorLogsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_executor_logs_with_options_async(
        self,
        workspace_id: str,
        job_run_id: str,
        executor_id: str,
        request: main_models.ListExecutorLogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListExecutorLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.log_type):
            query['logType'] = request.log_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListExecutorLogs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}/executors/{DaraURL.percent_encode(executor_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListExecutorLogsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_executor_logs(
        self,
        workspace_id: str,
        job_run_id: str,
        executor_id: str,
        request: main_models.ListExecutorLogsRequest,
    ) -> main_models.ListExecutorLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_executor_logs_with_options(workspace_id, job_run_id, executor_id, request, headers, runtime)

    async def list_executor_logs_async(
        self,
        workspace_id: str,
        job_run_id: str,
        executor_id: str,
        request: main_models.ListExecutorLogsRequest,
    ) -> main_models.ListExecutorLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_executor_logs_with_options_async(workspace_id, job_run_id, executor_id, request, headers, runtime)

    def list_job_executors_with_options(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.ListJobExecutorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobExecutorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.executor_type):
            query['executorType'] = request.executor_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobExecutors',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}/executors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobExecutorsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_job_executors_with_options_async(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.ListJobExecutorsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobExecutorsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.executor_type):
            query['executorType'] = request.executor_type
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobExecutors',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns/{DaraURL.percent_encode(job_run_id)}/executors',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobExecutorsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_job_executors(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.ListJobExecutorsRequest,
    ) -> main_models.ListJobExecutorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_job_executors_with_options(workspace_id, job_run_id, request, headers, runtime)

    async def list_job_executors_async(
        self,
        workspace_id: str,
        job_run_id: str,
        request: main_models.ListJobExecutorsRequest,
    ) -> main_models.ListJobExecutorsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_job_executors_with_options_async(workspace_id, job_run_id, request, headers, runtime)

    def list_job_runs_with_options(
        self,
        workspace_id: str,
        tmp_req: main_models.ListJobRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobRunsResponse:
        tmp_req.validate()
        request = main_models.ListJobRunsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.end_time):
            request.end_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.end_time, 'endTime', 'json')
        if not DaraCore.is_null(tmp_req.start_time):
            request.start_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.start_time, 'startTime', 'json')
        if not DaraCore.is_null(tmp_req.states):
            request.states_shrink = Utils.array_to_string_with_specified_style(tmp_req.states, 'states', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.application_configs):
            query['applicationConfigs'] = request.application_configs
        if not DaraCore.is_null(request.creator):
            query['creator'] = request.creator
        if not DaraCore.is_null(request.end_time_shrink):
            query['endTime'] = request.end_time_shrink
        if not DaraCore.is_null(request.group_by_state):
            query['groupByState'] = request.group_by_state
        if not DaraCore.is_null(request.is_workflow):
            query['isWorkflow'] = request.is_workflow
        if not DaraCore.is_null(request.job_run_deployment_id):
            query['jobRunDeploymentId'] = request.job_run_deployment_id
        if not DaraCore.is_null(request.job_run_id):
            query['jobRunId'] = request.job_run_id
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.min_duration):
            query['minDuration'] = request.min_duration
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_queue_id):
            query['resourceQueueId'] = request.resource_queue_id
        if not DaraCore.is_null(request.runtime_configs):
            query['runtimeConfigs'] = request.runtime_configs
        if not DaraCore.is_null(request.start_time_shrink):
            query['startTime'] = request.start_time_shrink
        if not DaraCore.is_null(request.states_shrink):
            query['states'] = request.states_shrink
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobRuns',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobRunsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_job_runs_with_options_async(
        self,
        workspace_id: str,
        tmp_req: main_models.ListJobRunsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListJobRunsResponse:
        tmp_req.validate()
        request = main_models.ListJobRunsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.end_time):
            request.end_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.end_time, 'endTime', 'json')
        if not DaraCore.is_null(tmp_req.start_time):
            request.start_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.start_time, 'startTime', 'json')
        if not DaraCore.is_null(tmp_req.states):
            request.states_shrink = Utils.array_to_string_with_specified_style(tmp_req.states, 'states', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        query = {}
        if not DaraCore.is_null(request.application_configs):
            query['applicationConfigs'] = request.application_configs
        if not DaraCore.is_null(request.creator):
            query['creator'] = request.creator
        if not DaraCore.is_null(request.end_time_shrink):
            query['endTime'] = request.end_time_shrink
        if not DaraCore.is_null(request.group_by_state):
            query['groupByState'] = request.group_by_state
        if not DaraCore.is_null(request.is_workflow):
            query['isWorkflow'] = request.is_workflow
        if not DaraCore.is_null(request.job_run_deployment_id):
            query['jobRunDeploymentId'] = request.job_run_deployment_id
        if not DaraCore.is_null(request.job_run_id):
            query['jobRunId'] = request.job_run_id
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.min_duration):
            query['minDuration'] = request.min_duration
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_queue_id):
            query['resourceQueueId'] = request.resource_queue_id
        if not DaraCore.is_null(request.runtime_configs):
            query['runtimeConfigs'] = request.runtime_configs
        if not DaraCore.is_null(request.start_time_shrink):
            query['startTime'] = request.start_time_shrink
        if not DaraCore.is_null(request.states_shrink):
            query['states'] = request.states_shrink
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListJobRuns',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListJobRunsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_job_runs(
        self,
        workspace_id: str,
        request: main_models.ListJobRunsRequest,
    ) -> main_models.ListJobRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_job_runs_with_options(workspace_id, request, headers, runtime)

    async def list_job_runs_async(
        self,
        workspace_id: str,
        request: main_models.ListJobRunsRequest,
    ) -> main_models.ListJobRunsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_job_runs_with_options_async(workspace_id, request, headers, runtime)

    def list_kyuubi_services_with_options(
        self,
        workspace_id: str,
        request: main_models.ListKyuubiServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListKyuubiServicesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKyuubiServices',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKyuubiServicesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_kyuubi_services_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListKyuubiServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListKyuubiServicesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.token):
            query['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKyuubiServices',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKyuubiServicesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_kyuubi_services(
        self,
        workspace_id: str,
        request: main_models.ListKyuubiServicesRequest,
    ) -> main_models.ListKyuubiServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_kyuubi_services_with_options(workspace_id, request, headers, runtime)

    async def list_kyuubi_services_async(
        self,
        workspace_id: str,
        request: main_models.ListKyuubiServicesRequest,
    ) -> main_models.ListKyuubiServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_kyuubi_services_with_options_async(workspace_id, request, headers, runtime)

    def list_kyuubi_spark_applications_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        tmp_req: main_models.ListKyuubiSparkApplicationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListKyuubiSparkApplicationsResponse:
        tmp_req.validate()
        request = main_models.ListKyuubiSparkApplicationsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.end_time):
            request.end_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.end_time, 'endTime', 'json')
        if not DaraCore.is_null(tmp_req.order_by):
            request.order_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.order_by, 'orderBy', 'json')
        if not DaraCore.is_null(tmp_req.start_time):
            request.start_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.start_time, 'startTime', 'json')
        query = {}
        if not DaraCore.is_null(request.application_id):
            query['applicationId'] = request.application_id
        if not DaraCore.is_null(request.application_name):
            query['applicationName'] = request.application_name
        if not DaraCore.is_null(request.end_time_shrink):
            query['endTime'] = request.end_time_shrink
        if not DaraCore.is_null(request.latest_sql_statement_statuses):
            query['latestSqlStatementStatuses'] = request.latest_sql_statement_statuses
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.min_duration):
            query['minDuration'] = request.min_duration
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by_shrink):
            query['orderBy'] = request.order_by_shrink
        if not DaraCore.is_null(request.resource_queue_id):
            query['resourceQueueId'] = request.resource_queue_id
        if not DaraCore.is_null(request.sort):
            query['sort'] = request.sort
        if not DaraCore.is_null(request.start_time_shrink):
            query['startTime'] = request.start_time_shrink
        if not DaraCore.is_null(request.states):
            query['states'] = request.states
        if not DaraCore.is_null(request.user_name):
            query['userName'] = request.user_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKyuubiSparkApplications',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/applications',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKyuubiSparkApplicationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_kyuubi_spark_applications_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        tmp_req: main_models.ListKyuubiSparkApplicationsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListKyuubiSparkApplicationsResponse:
        tmp_req.validate()
        request = main_models.ListKyuubiSparkApplicationsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.end_time):
            request.end_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.end_time, 'endTime', 'json')
        if not DaraCore.is_null(tmp_req.order_by):
            request.order_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.order_by, 'orderBy', 'json')
        if not DaraCore.is_null(tmp_req.start_time):
            request.start_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.start_time, 'startTime', 'json')
        query = {}
        if not DaraCore.is_null(request.application_id):
            query['applicationId'] = request.application_id
        if not DaraCore.is_null(request.application_name):
            query['applicationName'] = request.application_name
        if not DaraCore.is_null(request.end_time_shrink):
            query['endTime'] = request.end_time_shrink
        if not DaraCore.is_null(request.latest_sql_statement_statuses):
            query['latestSqlStatementStatuses'] = request.latest_sql_statement_statuses
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.min_duration):
            query['minDuration'] = request.min_duration
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.order_by_shrink):
            query['orderBy'] = request.order_by_shrink
        if not DaraCore.is_null(request.resource_queue_id):
            query['resourceQueueId'] = request.resource_queue_id
        if not DaraCore.is_null(request.sort):
            query['sort'] = request.sort
        if not DaraCore.is_null(request.start_time_shrink):
            query['startTime'] = request.start_time_shrink
        if not DaraCore.is_null(request.states):
            query['states'] = request.states
        if not DaraCore.is_null(request.user_name):
            query['userName'] = request.user_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKyuubiSparkApplications',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/applications',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKyuubiSparkApplicationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_kyuubi_spark_applications(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.ListKyuubiSparkApplicationsRequest,
    ) -> main_models.ListKyuubiSparkApplicationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_kyuubi_spark_applications_with_options(workspace_id, kyuubi_service_id, request, headers, runtime)

    async def list_kyuubi_spark_applications_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.ListKyuubiSparkApplicationsRequest,
    ) -> main_models.ListKyuubiSparkApplicationsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_kyuubi_spark_applications_with_options_async(workspace_id, kyuubi_service_id, request, headers, runtime)

    def list_kyuubi_token_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.ListKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKyuubiTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_kyuubi_token_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.ListKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListKyuubiTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_kyuubi_token(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.ListKyuubiTokenRequest,
    ) -> main_models.ListKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_kyuubi_token_with_options(workspace_id, kyuubi_service_id, request, headers, runtime)

    async def list_kyuubi_token_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.ListKyuubiTokenRequest,
    ) -> main_models.ListKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_kyuubi_token_with_options_async(workspace_id, kyuubi_service_id, request, headers, runtime)

    def list_livy_compute_with_options(
        self,
        workspace_biz_id: str,
        request: main_models.ListLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.environment_id):
            query['environmentId'] = request.environment_id
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_livy_compute_with_options_async(
        self,
        workspace_biz_id: str,
        request: main_models.ListLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.environment_id):
            query['environmentId'] = request.environment_id
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_livy_compute(
        self,
        workspace_biz_id: str,
        request: main_models.ListLivyComputeRequest,
    ) -> main_models.ListLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_livy_compute_with_options(workspace_biz_id, request, headers, runtime)

    async def list_livy_compute_async(
        self,
        workspace_biz_id: str,
        request: main_models.ListLivyComputeRequest,
    ) -> main_models.ListLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_livy_compute_with_options_async(workspace_biz_id, request, headers, runtime)

    def list_livy_compute_sessions_with_options(
        self,
        workspace_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeSessionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyComputeSessionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyComputeSessions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/session',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyComputeSessionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_livy_compute_sessions_with_options_async(
        self,
        workspace_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeSessionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyComputeSessionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyComputeSessions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/session',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyComputeSessionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_livy_compute_sessions(
        self,
        workspace_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeSessionsRequest,
    ) -> main_models.ListLivyComputeSessionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_livy_compute_sessions_with_options(workspace_id, livy_compute_id, request, headers, runtime)

    async def list_livy_compute_sessions_async(
        self,
        workspace_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeSessionsRequest,
    ) -> main_models.ListLivyComputeSessionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_livy_compute_sessions_with_options_async(workspace_id, livy_compute_id, request, headers, runtime)

    def list_livy_compute_token_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyComputeTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_livy_compute_token_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLivyComputeTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_livy_compute_token(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeTokenRequest,
    ) -> main_models.ListLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_livy_compute_token_with_options(workspace_biz_id, livy_compute_id, request, headers, runtime)

    async def list_livy_compute_token_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.ListLivyComputeTokenRequest,
    ) -> main_models.ListLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_livy_compute_token_with_options_async(workspace_biz_id, livy_compute_id, request, headers, runtime)

    def list_log_contents_with_options(
        self,
        workspace_id: str,
        request: main_models.ListLogContentsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLogContentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_name):
            query['fileName'] = request.file_name
        if not DaraCore.is_null(request.length):
            query['length'] = request.length
        if not DaraCore.is_null(request.offset):
            query['offset'] = request.offset
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLogContents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/action/listLogContents',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLogContentsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_log_contents_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListLogContentsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListLogContentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_name):
            query['fileName'] = request.file_name
        if not DaraCore.is_null(request.length):
            query['length'] = request.length
        if not DaraCore.is_null(request.offset):
            query['offset'] = request.offset
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListLogContents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/action/listLogContents',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListLogContentsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_log_contents(
        self,
        workspace_id: str,
        request: main_models.ListLogContentsRequest,
    ) -> main_models.ListLogContentsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_log_contents_with_options(workspace_id, request, headers, runtime)

    async def list_log_contents_async(
        self,
        workspace_id: str,
        request: main_models.ListLogContentsRequest,
    ) -> main_models.ListLogContentsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_log_contents_with_options_async(workspace_id, request, headers, runtime)

    def list_members_with_options(
        self,
        workspace_id: str,
        request: main_models.ListMembersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMembers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/{DaraURL.percent_encode(workspace_id)}/members',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMembersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_members_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListMembersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListMembersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListMembers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/{DaraURL.percent_encode(workspace_id)}/members',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListMembersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_members(
        self,
        workspace_id: str,
        request: main_models.ListMembersRequest,
    ) -> main_models.ListMembersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_members_with_options(workspace_id, request, headers, runtime)

    async def list_members_async(
        self,
        workspace_id: str,
        request: main_models.ListMembersRequest,
    ) -> main_models.ListMembersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_members_with_options_async(workspace_id, request, headers, runtime)

    def list_network_services_with_options(
        self,
        workspace_id: str,
        request: main_models.ListNetworkServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListNetworkServicesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListNetworkServices',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/networkServices',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNetworkServicesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_network_services_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListNetworkServicesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListNetworkServicesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListNetworkServices',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/networkServices',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListNetworkServicesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_network_services(
        self,
        workspace_id: str,
        request: main_models.ListNetworkServicesRequest,
    ) -> main_models.ListNetworkServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_network_services_with_options(workspace_id, request, headers, runtime)

    async def list_network_services_async(
        self,
        workspace_id: str,
        request: main_models.ListNetworkServicesRequest,
    ) -> main_models.ListNetworkServicesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_network_services_with_options_async(workspace_id, request, headers, runtime)

    def list_queue_top_jobs_with_options(
        self,
        workspace_id: str,
        queue_name: str,
        request: main_models.ListQueueTopJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQueueTopJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.top_n):
            query['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQueueTopJobs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/queues/{DaraURL.percent_encode(queue_name)}/topJobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQueueTopJobsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_queue_top_jobs_with_options_async(
        self,
        workspace_id: str,
        queue_name: str,
        request: main_models.ListQueueTopJobsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQueueTopJobsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.top_n):
            query['topN'] = request.top_n
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQueueTopJobs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/queues/{DaraURL.percent_encode(queue_name)}/topJobs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQueueTopJobsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_queue_top_jobs(
        self,
        workspace_id: str,
        queue_name: str,
        request: main_models.ListQueueTopJobsRequest,
    ) -> main_models.ListQueueTopJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_queue_top_jobs_with_options(workspace_id, queue_name, request, headers, runtime)

    async def list_queue_top_jobs_async(
        self,
        workspace_id: str,
        queue_name: str,
        request: main_models.ListQueueTopJobsRequest,
    ) -> main_models.ListQueueTopJobsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_queue_top_jobs_with_options_async(workspace_id, queue_name, request, headers, runtime)

    def list_ray_cluster_with_options(
        self,
        workspace_id: str,
        request: main_models.ListRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRayClusterResponse:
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
            action = 'ListRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRayClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ray_cluster_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRayClusterResponse:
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
            action = 'ListRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRayClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ray_cluster(
        self,
        workspace_id: str,
        request: main_models.ListRayClusterRequest,
    ) -> main_models.ListRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_ray_cluster_with_options(workspace_id, request, headers, runtime)

    async def list_ray_cluster_async(
        self,
        workspace_id: str,
        request: main_models.ListRayClusterRequest,
    ) -> main_models.ListRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_ray_cluster_with_options_async(workspace_id, request, headers, runtime)

    def list_ray_job_with_options(
        self,
        workspace_id: str,
        tmp_req: main_models.ListRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRayJobResponse:
        tmp_req.validate()
        request = main_models.ListRayJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.submit_time):
            request.submit_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.submit_time, 'submitTime', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.submission_id):
            query['submissionId'] = request.submission_id
        if not DaraCore.is_null(request.submit_time_shrink):
            query['submitTime'] = request.submit_time_shrink
        if not DaraCore.is_null(request.task_biz_id):
            query['taskBizId'] = request.task_biz_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRayJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ray_job_with_options_async(
        self,
        workspace_id: str,
        tmp_req: main_models.ListRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRayJobResponse:
        tmp_req.validate()
        request = main_models.ListRayJobShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.submit_time):
            request.submit_time_shrink = Utils.array_to_string_with_specified_style(tmp_req.submit_time, 'submitTime', 'json')
        query = {}
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.page_num):
            query['pageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.submission_id):
            query['submissionId'] = request.submission_id
        if not DaraCore.is_null(request.submit_time_shrink):
            query['submitTime'] = request.submit_time_shrink
        if not DaraCore.is_null(request.task_biz_id):
            query['taskBizId'] = request.task_biz_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRayJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ray_job(
        self,
        workspace_id: str,
        request: main_models.ListRayJobRequest,
    ) -> main_models.ListRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_ray_job_with_options(workspace_id, request, headers, runtime)

    async def list_ray_job_async(
        self,
        workspace_id: str,
        request: main_models.ListRayJobRequest,
    ) -> main_models.ListRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_ray_job_with_options_async(workspace_id, request, headers, runtime)

    def list_ray_logs_with_options(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.ListRayLogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRayLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['bucketName'] = request.bucket_name
        if not DaraCore.is_null(request.delimiter):
            query['delimiter'] = request.delimiter
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_keys):
            query['maxKeys'] = request.max_keys
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRayLogs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/ray/{DaraURL.percent_encode(instance_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRayLogsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ray_logs_with_options_async(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.ListRayLogsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRayLogsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['bucketName'] = request.bucket_name
        if not DaraCore.is_null(request.delimiter):
            query['delimiter'] = request.delimiter
        if not DaraCore.is_null(request.marker):
            query['marker'] = request.marker
        if not DaraCore.is_null(request.max_keys):
            query['maxKeys'] = request.max_keys
        if not DaraCore.is_null(request.prefix):
            query['prefix'] = request.prefix
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRayLogs',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/ray/{DaraURL.percent_encode(instance_id)}/logs',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRayLogsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ray_logs(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.ListRayLogsRequest,
    ) -> main_models.ListRayLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_ray_logs_with_options(workspace_id, instance_id, request, headers, runtime)

    async def list_ray_logs_async(
        self,
        workspace_id: str,
        instance_id: str,
        request: main_models.ListRayLogsRequest,
    ) -> main_models.ListRayLogsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_ray_logs_with_options_async(workspace_id, instance_id, request, headers, runtime)

    def list_regions_with_options(
        self,
        request: main_models.ListRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRegions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/action/listRegions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_regions_with_options_async(
        self,
        request: main_models.ListRegionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListRegions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/action/listRegions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_regions(
        self,
        request: main_models.ListRegionsRequest,
    ) -> main_models.ListRegionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_regions_with_options(request, headers, runtime)

    async def list_regions_async(
        self,
        request: main_models.ListRegionsRequest,
    ) -> main_models.ListRegionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_regions_with_options_async(request, headers, runtime)

    def list_release_versions_with_options(
        self,
        request: main_models.ListReleaseVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListReleaseVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.release_type):
            query['releaseType'] = request.release_type
        if not DaraCore.is_null(request.release_version):
            query['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.release_version_status):
            query['releaseVersionStatus'] = request.release_version_status
        if not DaraCore.is_null(request.service_filter):
            query['serviceFilter'] = request.service_filter
        if not DaraCore.is_null(request.workspace_id):
            query['workspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListReleaseVersions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/releaseVersions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListReleaseVersionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_release_versions_with_options_async(
        self,
        request: main_models.ListReleaseVersionsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListReleaseVersionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.release_type):
            query['releaseType'] = request.release_type
        if not DaraCore.is_null(request.release_version):
            query['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.release_version_status):
            query['releaseVersionStatus'] = request.release_version_status
        if not DaraCore.is_null(request.service_filter):
            query['serviceFilter'] = request.service_filter
        if not DaraCore.is_null(request.workspace_id):
            query['workspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListReleaseVersions',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/releaseVersions',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListReleaseVersionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_release_versions(
        self,
        request: main_models.ListReleaseVersionsRequest,
    ) -> main_models.ListReleaseVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_release_versions_with_options(request, headers, runtime)

    async def list_release_versions_async(
        self,
        request: main_models.ListReleaseVersionsRequest,
    ) -> main_models.ListReleaseVersionsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_release_versions_with_options_async(request, headers, runtime)

    def list_secret_value_with_options(
        self,
        workspace_id: str,
        request: main_models.ListSecretValueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSecretValueResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListSecretValue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/secret',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSecretValueResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_secret_value_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListSecretValueRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSecretValueResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ListSecretValue',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/secret',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSecretValueResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_secret_value(
        self,
        workspace_id: str,
        request: main_models.ListSecretValueRequest,
    ) -> main_models.ListSecretValueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_secret_value_with_options(workspace_id, request, headers, runtime)

    async def list_secret_value_async(
        self,
        workspace_id: str,
        request: main_models.ListSecretValueRequest,
    ) -> main_models.ListSecretValueResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_secret_value_with_options_async(workspace_id, request, headers, runtime)

    def list_session_clusters_with_options(
        self,
        workspace_id: str,
        request: main_models.ListSessionClustersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSessionClustersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.kind):
            query['kind'] = request.kind
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.queue_name):
            query['queueName'] = request.queue_name
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.session_cluster_id):
            query['sessionClusterId'] = request.session_cluster_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSessionClusters',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSessionClustersResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_session_clusters_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListSessionClustersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSessionClustersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.kind):
            query['kind'] = request.kind
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.queue_name):
            query['queueName'] = request.queue_name
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.session_cluster_id):
            query['sessionClusterId'] = request.session_cluster_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSessionClusters',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSessionClustersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_session_clusters(
        self,
        workspace_id: str,
        request: main_models.ListSessionClustersRequest,
    ) -> main_models.ListSessionClustersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_session_clusters_with_options(workspace_id, request, headers, runtime)

    async def list_session_clusters_async(
        self,
        workspace_id: str,
        request: main_models.ListSessionClustersRequest,
    ) -> main_models.ListSessionClustersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_session_clusters_with_options_async(workspace_id, request, headers, runtime)

    def list_sql_statement_contents_with_options(
        self,
        workspace_id: str,
        request: main_models.ListSqlStatementContentsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSqlStatementContentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_name):
            query['fileName'] = request.file_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSqlStatementContents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/action/listSqlStatementContents',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSqlStatementContentsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_sql_statement_contents_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListSqlStatementContentsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSqlStatementContentsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_name):
            query['fileName'] = request.file_name
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSqlStatementContents',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/action/listSqlStatementContents',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSqlStatementContentsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_sql_statement_contents(
        self,
        workspace_id: str,
        request: main_models.ListSqlStatementContentsRequest,
    ) -> main_models.ListSqlStatementContentsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_sql_statement_contents_with_options(workspace_id, request, headers, runtime)

    async def list_sql_statement_contents_async(
        self,
        workspace_id: str,
        request: main_models.ListSqlStatementContentsRequest,
    ) -> main_models.ListSqlStatementContentsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_sql_statement_contents_with_options_async(workspace_id, request, headers, runtime)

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
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tags',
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
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tags',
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

    def list_template_with_options(
        self,
        workspace_biz_id: str,
        request: main_models.ListTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTemplate',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/template/listing',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_template_with_options_async(
        self,
        workspace_biz_id: str,
        request: main_models.ListTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTemplate',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/template/listing',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_template(
        self,
        workspace_biz_id: str,
        request: main_models.ListTemplateRequest,
    ) -> main_models.ListTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_template_with_options(workspace_biz_id, request, headers, runtime)

    async def list_template_async(
        self,
        workspace_biz_id: str,
        request: main_models.ListTemplateRequest,
    ) -> main_models.ListTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_template_with_options_async(workspace_biz_id, request, headers, runtime)

    def list_workspace_queues_with_options(
        self,
        workspace_id: str,
        request: main_models.ListWorkspaceQueuesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspaceQueuesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.environment):
            query['environment'] = request.environment
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaceQueues',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/queues',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspaceQueuesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_workspace_queues_with_options_async(
        self,
        workspace_id: str,
        request: main_models.ListWorkspaceQueuesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspaceQueuesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.environment):
            query['environment'] = request.environment
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaceQueues',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/queues',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspaceQueuesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_workspace_queues(
        self,
        workspace_id: str,
        request: main_models.ListWorkspaceQueuesRequest,
    ) -> main_models.ListWorkspaceQueuesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_workspace_queues_with_options(workspace_id, request, headers, runtime)

    async def list_workspace_queues_async(
        self,
        workspace_id: str,
        request: main_models.ListWorkspaceQueuesRequest,
    ) -> main_models.ListWorkspaceQueuesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_workspace_queues_with_options_async(workspace_id, request, headers, runtime)

    def list_workspaces_with_options(
        self,
        tmp_req: main_models.ListWorkspacesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspacesResponse:
        tmp_req.validate()
        request = main_models.ListWorkspacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.state):
            query['state'] = request.state
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWorkspacesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_workspaces_with_options_async(
        self,
        tmp_req: main_models.ListWorkspacesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWorkspacesResponse:
        tmp_req.validate()
        request = main_models.ListWorkspacesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tag):
            request.tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag, 'tag', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.state):
            query['state'] = request.state
        if not DaraCore.is_null(request.tag_shrink):
            query['tag'] = request.tag_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWorkspaces',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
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
        headers = {}
        return self.list_workspaces_with_options(request, headers, runtime)

    async def list_workspaces_async(
        self,
        request: main_models.ListWorkspacesRequest,
    ) -> main_models.ListWorkspacesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_workspaces_with_options_async(request, headers, runtime)

    def query_apm_grafana_data_with_options(
        self,
        tmp_req: main_models.QueryApmGrafanaDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryApmGrafanaDataResponse:
        tmp_req.validate()
        request = main_models.QueryApmGrafanaDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query_params):
            request.query_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.query_params, 'queryParams', 'json')
        query = {}
        if not DaraCore.is_null(request.component_name):
            query['componentName'] = request.component_name
        if not DaraCore.is_null(request.dashboard_id):
            query['dashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.end):
            query['end'] = request.end
        if not DaraCore.is_null(request.provider):
            query['provider'] = request.provider
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.query_params_shrink):
            query['queryParams'] = request.query_params_shrink
        if not DaraCore.is_null(request.query_url):
            query['queryUrl'] = request.query_url
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.start):
            query['start'] = request.start
        if not DaraCore.is_null(request.step):
            query['step'] = request.step
        if not DaraCore.is_null(request.time):
            query['time'] = request.time
        if not DaraCore.is_null(request.variables):
            query['variables'] = request.variables
        if not DaraCore.is_null(request.workspace_id):
            query['workspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryApmGrafanaData',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/apm/action/queryApmGrafanaData',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryApmGrafanaDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_apm_grafana_data_with_options_async(
        self,
        tmp_req: main_models.QueryApmGrafanaDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryApmGrafanaDataResponse:
        tmp_req.validate()
        request = main_models.QueryApmGrafanaDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.query_params):
            request.query_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.query_params, 'queryParams', 'json')
        query = {}
        if not DaraCore.is_null(request.component_name):
            query['componentName'] = request.component_name
        if not DaraCore.is_null(request.dashboard_id):
            query['dashboardId'] = request.dashboard_id
        if not DaraCore.is_null(request.end):
            query['end'] = request.end
        if not DaraCore.is_null(request.provider):
            query['provider'] = request.provider
        if not DaraCore.is_null(request.query):
            query['query'] = request.query
        if not DaraCore.is_null(request.query_params_shrink):
            query['queryParams'] = request.query_params_shrink
        if not DaraCore.is_null(request.query_url):
            query['queryUrl'] = request.query_url
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.start):
            query['start'] = request.start
        if not DaraCore.is_null(request.step):
            query['step'] = request.step
        if not DaraCore.is_null(request.time):
            query['time'] = request.time
        if not DaraCore.is_null(request.variables):
            query['variables'] = request.variables
        if not DaraCore.is_null(request.workspace_id):
            query['workspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryApmGrafanaData',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/apm/action/queryApmGrafanaData',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryApmGrafanaDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_apm_grafana_data(
        self,
        request: main_models.QueryApmGrafanaDataRequest,
    ) -> main_models.QueryApmGrafanaDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_apm_grafana_data_with_options(request, headers, runtime)

    async def query_apm_grafana_data_async(
        self,
        request: main_models.QueryApmGrafanaDataRequest,
    ) -> main_models.QueryApmGrafanaDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_apm_grafana_data_with_options_async(request, headers, runtime)

    def refresh_livy_compute_token_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.RefreshLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RefreshLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RefreshLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RefreshLivyComputeTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def refresh_livy_compute_token_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.RefreshLivyComputeTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RefreshLivyComputeTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RefreshLivyComputeToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RefreshLivyComputeTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def refresh_livy_compute_token(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.RefreshLivyComputeTokenRequest,
    ) -> main_models.RefreshLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.refresh_livy_compute_token_with_options(workspace_biz_id, livy_compute_id, token_id, request, headers, runtime)

    async def refresh_livy_compute_token_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        token_id: str,
        request: main_models.RefreshLivyComputeTokenRequest,
    ) -> main_models.RefreshLivyComputeTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.refresh_livy_compute_token_with_options_async(workspace_biz_id, livy_compute_id, token_id, request, headers, runtime)

    def remove_member_with_options(
        self,
        request: main_models.RemoveMemberRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_arn):
            query['memberArn'] = request.member_arn
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveMember',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/member',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveMemberResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_member_with_options_async(
        self,
        request: main_models.RemoveMemberRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RemoveMemberResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.member_arn):
            query['memberArn'] = request.member_arn
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveMember',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/member',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveMemberResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_member(
        self,
        request: main_models.RemoveMemberRequest,
    ) -> main_models.RemoveMemberResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.remove_member_with_options(request, headers, runtime)

    async def remove_member_async(
        self,
        request: main_models.RemoveMemberRequest,
    ) -> main_models.RemoveMemberResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.remove_member_with_options_async(request, headers, runtime)

    def revoke_role_from_users_with_options(
        self,
        request: main_models.RevokeRoleFromUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RevokeRoleFromUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.user_arns):
            body['userArns'] = request.user_arns
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RevokeRoleFromUsers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/roles/revoke',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RevokeRoleFromUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def revoke_role_from_users_with_options_async(
        self,
        request: main_models.RevokeRoleFromUsersRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.RevokeRoleFromUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.role_arn):
            body['roleArn'] = request.role_arn
        if not DaraCore.is_null(request.user_arns):
            body['userArns'] = request.user_arns
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'RevokeRoleFromUsers',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/auth/roles/revoke',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RevokeRoleFromUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def revoke_role_from_users(
        self,
        request: main_models.RevokeRoleFromUsersRequest,
    ) -> main_models.RevokeRoleFromUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.revoke_role_from_users_with_options(request, headers, runtime)

    async def revoke_role_from_users_async(
        self,
        request: main_models.RevokeRoleFromUsersRequest,
    ) -> main_models.RevokeRoleFromUsersResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.revoke_role_from_users_with_options_async(request, headers, runtime)

    def start_cache_cluster_with_options(
        self,
        cache_cluster_id: str,
        request: main_models.StartCacheClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartCacheClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartCacheCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cache/{DaraURL.percent_encode(cache_cluster_id)}/start',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartCacheClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_cache_cluster_with_options_async(
        self,
        cache_cluster_id: str,
        request: main_models.StartCacheClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartCacheClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartCacheCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cache/{DaraURL.percent_encode(cache_cluster_id)}/start',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartCacheClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_cache_cluster(
        self,
        cache_cluster_id: str,
        request: main_models.StartCacheClusterRequest,
    ) -> main_models.StartCacheClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_cache_cluster_with_options(cache_cluster_id, request, headers, runtime)

    async def start_cache_cluster_async(
        self,
        cache_cluster_id: str,
        request: main_models.StartCacheClusterRequest,
    ) -> main_models.StartCacheClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_cache_cluster_with_options_async(cache_cluster_id, request, headers, runtime)

    def start_job_run_with_options(
        self,
        workspace_id: str,
        request: main_models.StartJobRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartJobRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.code_type):
            body['codeType'] = request.code_type
        if not DaraCore.is_null(request.configuration_overrides):
            body['configurationOverrides'] = request.configuration_overrides
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.execution_timeout_seconds):
            body['executionTimeoutSeconds'] = request.execution_timeout_seconds
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.job_driver):
            body['jobDriver'] = request.job_driver
        if not DaraCore.is_null(request.job_id):
            body['jobId'] = request.job_id
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.resource_queue_id):
            body['resourceQueueId'] = request.resource_queue_id
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartJobRun',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartJobRunResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_job_run_with_options_async(
        self,
        workspace_id: str,
        request: main_models.StartJobRunRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartJobRunResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        if not DaraCore.is_null(request.code_type):
            body['codeType'] = request.code_type
        if not DaraCore.is_null(request.configuration_overrides):
            body['configurationOverrides'] = request.configuration_overrides
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.execution_timeout_seconds):
            body['executionTimeoutSeconds'] = request.execution_timeout_seconds
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.job_driver):
            body['jobDriver'] = request.job_driver
        if not DaraCore.is_null(request.job_id):
            body['jobId'] = request.job_id
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.resource_queue_id):
            body['resourceQueueId'] = request.resource_queue_id
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartJobRun',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/jobRuns',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartJobRunResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_job_run(
        self,
        workspace_id: str,
        request: main_models.StartJobRunRequest,
    ) -> main_models.StartJobRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_job_run_with_options(workspace_id, request, headers, runtime)

    async def start_job_run_async(
        self,
        workspace_id: str,
        request: main_models.StartJobRunRequest,
    ) -> main_models.StartJobRunResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_job_run_with_options_async(workspace_id, request, headers, runtime)

    def start_kyuubi_service_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StartKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartKyuubiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_kyuubi_service_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StartKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartKyuubiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_kyuubi_service(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.StartKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_kyuubi_service_with_options(workspace_id, kyuubi_service_id, headers, runtime)

    async def start_kyuubi_service_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.StartKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_kyuubi_service_with_options_async(workspace_id, kyuubi_service_id, headers, runtime)

    def start_livy_compute_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StartLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartLivyComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_livy_compute_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StartLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartLivyComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_livy_compute(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StartLivyComputeRequest,
    ) -> main_models.StartLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_livy_compute_with_options(workspace_biz_id, livy_compute_id, request, headers, runtime)

    async def start_livy_compute_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StartLivyComputeRequest,
    ) -> main_models.StartLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_livy_compute_with_options_async(workspace_biz_id, livy_compute_id, request, headers, runtime)

    def start_process_instance_with_options(
        self,
        biz_id: str,
        request: main_models.StartProcessInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartProcessInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action):
            query['action'] = request.action
        if not DaraCore.is_null(request.comments):
            query['comments'] = request.comments
        if not DaraCore.is_null(request.email):
            query['email'] = request.email
        if not DaraCore.is_null(request.expected_parallelism_number):
            query['expectedParallelismNumber'] = request.expected_parallelism_number
        if not DaraCore.is_null(request.interval):
            query['interval'] = request.interval
        if not DaraCore.is_null(request.is_prod):
            query['isProd'] = request.is_prod
        if not DaraCore.is_null(request.process_definition_code):
            query['processDefinitionCode'] = request.process_definition_code
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.run_mode):
            query['runMode'] = request.run_mode
        if not DaraCore.is_null(request.runtime_queue):
            query['runtimeQueue'] = request.runtime_queue
        if not DaraCore.is_null(request.version_hash_code):
            query['versionHashCode'] = request.version_hash_code
        if not DaraCore.is_null(request.version_number):
            query['versionNumber'] = request.version_number
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartProcessInstance',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/executors/start-process-instance',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartProcessInstanceResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_process_instance_with_options_async(
        self,
        biz_id: str,
        request: main_models.StartProcessInstanceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartProcessInstanceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.action):
            query['action'] = request.action
        if not DaraCore.is_null(request.comments):
            query['comments'] = request.comments
        if not DaraCore.is_null(request.email):
            query['email'] = request.email
        if not DaraCore.is_null(request.expected_parallelism_number):
            query['expectedParallelismNumber'] = request.expected_parallelism_number
        if not DaraCore.is_null(request.interval):
            query['interval'] = request.interval
        if not DaraCore.is_null(request.is_prod):
            query['isProd'] = request.is_prod
        if not DaraCore.is_null(request.process_definition_code):
            query['processDefinitionCode'] = request.process_definition_code
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.run_mode):
            query['runMode'] = request.run_mode
        if not DaraCore.is_null(request.runtime_queue):
            query['runtimeQueue'] = request.runtime_queue
        if not DaraCore.is_null(request.version_hash_code):
            query['versionHashCode'] = request.version_hash_code
        if not DaraCore.is_null(request.version_number):
            query['versionNumber'] = request.version_number
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StartProcessInstance',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/executors/start-process-instance',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartProcessInstanceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_process_instance(
        self,
        biz_id: str,
        request: main_models.StartProcessInstanceRequest,
    ) -> main_models.StartProcessInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_process_instance_with_options(biz_id, request, headers, runtime)

    async def start_process_instance_async(
        self,
        biz_id: str,
        request: main_models.StartProcessInstanceRequest,
    ) -> main_models.StartProcessInstanceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_process_instance_with_options_async(biz_id, request, headers, runtime)

    def start_ray_cluster_with_options(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StartRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartRayClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_ray_cluster_with_options_async(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StartRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.client_token):
            body['clientToken'] = request.client_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}/start',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartRayClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_ray_cluster(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StartRayClusterRequest,
    ) -> main_models.StartRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_ray_cluster_with_options(workspace_id, cluster_id, request, headers, runtime)

    async def start_ray_cluster_async(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StartRayClusterRequest,
    ) -> main_models.StartRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_ray_cluster_with_options_async(workspace_id, cluster_id, request, headers, runtime)

    def start_session_cluster_with_options(
        self,
        workspace_id: str,
        request: main_models.StartSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.session_cluster_id):
            body['sessionClusterId'] = request.session_cluster_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters/action/startSessionCluster',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartSessionClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def start_session_cluster_with_options_async(
        self,
        workspace_id: str,
        request: main_models.StartSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StartSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.session_cluster_id):
            body['sessionClusterId'] = request.session_cluster_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StartSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters/action/startSessionCluster',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StartSessionClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def start_session_cluster(
        self,
        workspace_id: str,
        request: main_models.StartSessionClusterRequest,
    ) -> main_models.StartSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.start_session_cluster_with_options(workspace_id, request, headers, runtime)

    async def start_session_cluster_async(
        self,
        workspace_id: str,
        request: main_models.StartSessionClusterRequest,
    ) -> main_models.StartSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.start_session_cluster_with_options_async(workspace_id, request, headers, runtime)

    def stop_cache_cluster_with_options(
        self,
        cache_cluster_id: str,
        request: main_models.StopCacheClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopCacheClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopCacheCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cache/{DaraURL.percent_encode(cache_cluster_id)}/stop',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopCacheClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_cache_cluster_with_options_async(
        self,
        cache_cluster_id: str,
        request: main_models.StopCacheClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopCacheClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopCacheCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/cache/{DaraURL.percent_encode(cache_cluster_id)}/stop',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopCacheClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_cache_cluster(
        self,
        cache_cluster_id: str,
        request: main_models.StopCacheClusterRequest,
    ) -> main_models.StopCacheClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.stop_cache_cluster_with_options(cache_cluster_id, request, headers, runtime)

    async def stop_cache_cluster_async(
        self,
        cache_cluster_id: str,
        request: main_models.StopCacheClusterRequest,
    ) -> main_models.StopCacheClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.stop_cache_cluster_with_options_async(cache_cluster_id, request, headers, runtime)

    def stop_kyuubi_service_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StopKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopKyuubiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_kyuubi_service_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopKyuubiServiceResponse:
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'StopKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopKyuubiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_kyuubi_service(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.StopKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.stop_kyuubi_service_with_options(workspace_id, kyuubi_service_id, headers, runtime)

    async def stop_kyuubi_service_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
    ) -> main_models.StopKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.stop_kyuubi_service_with_options_async(workspace_id, kyuubi_service_id, headers, runtime)

    def stop_livy_compute_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StopLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopLivyComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_livy_compute_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StopLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopLivyComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_livy_compute(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StopLivyComputeRequest,
    ) -> main_models.StopLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.stop_livy_compute_with_options(workspace_biz_id, livy_compute_id, request, headers, runtime)

    async def stop_livy_compute_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.StopLivyComputeRequest,
    ) -> main_models.StopLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.stop_livy_compute_with_options_async(workspace_biz_id, livy_compute_id, request, headers, runtime)

    def stop_ray_cluster_with_options(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StopRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopRayClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_ray_cluster_with_options_async(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StopRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.instance_id):
            body['instanceId'] = request.instance_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}/stop',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopRayClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_ray_cluster(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StopRayClusterRequest,
    ) -> main_models.StopRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.stop_ray_cluster_with_options(workspace_id, cluster_id, request, headers, runtime)

    async def stop_ray_cluster_async(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.StopRayClusterRequest,
    ) -> main_models.StopRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.stop_ray_cluster_with_options_async(workspace_id, cluster_id, request, headers, runtime)

    def stop_session_cluster_with_options(
        self,
        workspace_id: str,
        request: main_models.StopSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.session_cluster_id):
            body['sessionClusterId'] = request.session_cluster_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters/action/stopSessionCluster',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopSessionClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_session_cluster_with_options_async(
        self,
        workspace_id: str,
        request: main_models.StopSessionClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.StopSessionClusterResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.session_cluster_id):
            body['sessionClusterId'] = request.session_cluster_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'StopSessionCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/sessionClusters/action/stopSessionCluster',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopSessionClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_session_cluster(
        self,
        workspace_id: str,
        request: main_models.StopSessionClusterRequest,
    ) -> main_models.StopSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.stop_session_cluster_with_options(workspace_id, request, headers, runtime)

    async def stop_session_cluster_async(
        self,
        workspace_id: str,
        request: main_models.StopSessionClusterRequest,
    ) -> main_models.StopSessionClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.stop_session_cluster_with_options_async(workspace_id, request, headers, runtime)

    def submit_ray_job_with_options(
        self,
        workspace_id: str,
        request: main_models.SubmitRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SubmitRayJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.active_deadline_seconds):
            body['activeDeadlineSeconds'] = request.active_deadline_seconds
        if not DaraCore.is_null(request.cluster_id):
            body['clusterId'] = request.cluster_id
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.entrypoint):
            body['entrypoint'] = request.entrypoint
        if not DaraCore.is_null(request.entrypoint_memory):
            body['entrypointMemory'] = request.entrypoint_memory
        if not DaraCore.is_null(request.entrypoint_num_cpus):
            body['entrypointNumCpus'] = request.entrypoint_num_cpus
        if not DaraCore.is_null(request.entrypoint_num_gpus):
            body['entrypointNumGpus'] = request.entrypoint_num_gpus
        if not DaraCore.is_null(request.entrypoint_resources):
            body['entrypointResources'] = request.entrypoint_resources
        if not DaraCore.is_null(request.extra_param):
            body['extraParam'] = request.extra_param
        if not DaraCore.is_null(request.head_spec):
            body['headSpec'] = request.head_spec
        if not DaraCore.is_null(request.metadata_json):
            body['metadataJson'] = request.metadata_json
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_service_name):
            body['networkServiceName'] = request.network_service_name
        if not DaraCore.is_null(request.runtime_env_json):
            body['runtimeEnvJson'] = request.runtime_env_json
        if not DaraCore.is_null(request.shutdown_after_job_finishes):
            body['shutdownAfterJobFinishes'] = request.shutdown_after_job_finishes
        if not DaraCore.is_null(request.submission_mode):
            body['submissionMode'] = request.submission_mode
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.ttl_seconds_after_finished):
            body['ttlSecondsAfterFinished'] = request.ttl_seconds_after_finished
        if not DaraCore.is_null(request.volume_ids):
            body['volumeIds'] = request.volume_ids
        if not DaraCore.is_null(request.worker_spec):
            body['workerSpec'] = request.worker_spec
        if not DaraCore.is_null(request.working_dir):
            body['workingDir'] = request.working_dir
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitRayJobResponse(),
            self.call_api(params, req, runtime)
        )

    async def submit_ray_job_with_options_async(
        self,
        workspace_id: str,
        request: main_models.SubmitRayJobRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.SubmitRayJobResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.active_deadline_seconds):
            body['activeDeadlineSeconds'] = request.active_deadline_seconds
        if not DaraCore.is_null(request.cluster_id):
            body['clusterId'] = request.cluster_id
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.entrypoint):
            body['entrypoint'] = request.entrypoint
        if not DaraCore.is_null(request.entrypoint_memory):
            body['entrypointMemory'] = request.entrypoint_memory
        if not DaraCore.is_null(request.entrypoint_num_cpus):
            body['entrypointNumCpus'] = request.entrypoint_num_cpus
        if not DaraCore.is_null(request.entrypoint_num_gpus):
            body['entrypointNumGpus'] = request.entrypoint_num_gpus
        if not DaraCore.is_null(request.entrypoint_resources):
            body['entrypointResources'] = request.entrypoint_resources
        if not DaraCore.is_null(request.extra_param):
            body['extraParam'] = request.extra_param
        if not DaraCore.is_null(request.head_spec):
            body['headSpec'] = request.head_spec
        if not DaraCore.is_null(request.metadata_json):
            body['metadataJson'] = request.metadata_json
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_service_name):
            body['networkServiceName'] = request.network_service_name
        if not DaraCore.is_null(request.runtime_env_json):
            body['runtimeEnvJson'] = request.runtime_env_json
        if not DaraCore.is_null(request.shutdown_after_job_finishes):
            body['shutdownAfterJobFinishes'] = request.shutdown_after_job_finishes
        if not DaraCore.is_null(request.submission_mode):
            body['submissionMode'] = request.submission_mode
        if not DaraCore.is_null(request.tags):
            body['tags'] = request.tags
        if not DaraCore.is_null(request.ttl_seconds_after_finished):
            body['ttlSecondsAfterFinished'] = request.ttl_seconds_after_finished
        if not DaraCore.is_null(request.volume_ids):
            body['volumeIds'] = request.volume_ids
        if not DaraCore.is_null(request.worker_spec):
            body['workerSpec'] = request.worker_spec
        if not DaraCore.is_null(request.working_dir):
            body['workingDir'] = request.working_dir
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'SubmitRayJob',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayJob',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SubmitRayJobResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def submit_ray_job(
        self,
        workspace_id: str,
        request: main_models.SubmitRayJobRequest,
    ) -> main_models.SubmitRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.submit_ray_job_with_options(workspace_id, request, headers, runtime)

    async def submit_ray_job_async(
        self,
        workspace_id: str,
        request: main_models.SubmitRayJobRequest,
    ) -> main_models.SubmitRayJobResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.submit_ray_job_with_options_async(workspace_id, request, headers, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.region_id):
            body['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tags',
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
            body['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            body['resourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_type):
            body['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag):
            body['tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tags',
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

    def terminate_sql_statement_with_options(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.TerminateSqlStatementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TerminateSqlStatementResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TerminateSqlStatement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/statement/{DaraURL.percent_encode(statement_id)}/terminate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TerminateSqlStatementResponse(),
            self.call_api(params, req, runtime)
        )

    async def terminate_sql_statement_with_options_async(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.TerminateSqlStatementRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.TerminateSqlStatementResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TerminateSqlStatement',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_id)}/statement/{DaraURL.percent_encode(statement_id)}/terminate',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TerminateSqlStatementResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def terminate_sql_statement(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.TerminateSqlStatementRequest,
    ) -> main_models.TerminateSqlStatementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.terminate_sql_statement_with_options(workspace_id, statement_id, request, headers, runtime)

    async def terminate_sql_statement_async(
        self,
        workspace_id: str,
        statement_id: str,
        request: main_models.TerminateSqlStatementRequest,
    ) -> main_models.TerminateSqlStatementResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.terminate_sql_statement_with_options_async(workspace_id, statement_id, request, headers, runtime)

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
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag_key):
            request.tag_key_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_key, 'tagKey', 'json')
        query = {}
        if not DaraCore.is_null(request.all):
            query['all'] = request.all
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key_shrink):
            query['tagKey'] = request.tag_key_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tags',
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
            request.resource_id_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_id, 'resourceId', 'json')
        if not DaraCore.is_null(tmp_req.tag_key):
            request.tag_key_shrink = Utils.array_to_string_with_specified_style(tmp_req.tag_key, 'tagKey', 'json')
        query = {}
        if not DaraCore.is_null(request.all):
            query['all'] = request.all
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id_shrink):
            query['resourceId'] = request.resource_id_shrink
        if not DaraCore.is_null(request.resource_type):
            query['resourceType'] = request.resource_type
        if not DaraCore.is_null(request.tag_key_shrink):
            query['tagKey'] = request.tag_key_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/tags',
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

    def update_kyuubi_service_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.UpdateKyuubiServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateKyuubiServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.compute_instance):
            body['computeInstance'] = request.compute_instance
        if not DaraCore.is_null(request.expected_replica):
            body['expectedReplica'] = request.expected_replica
        if not DaraCore.is_null(request.kyuubi_configs):
            body['kyuubiConfigs'] = request.kyuubi_configs
        if not DaraCore.is_null(request.kyuubi_release_version):
            body['kyuubiReleaseVersion'] = request.kyuubi_release_version
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.public_endpoint_enabled):
            body['publicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.queue):
            body['queue'] = request.queue
        if not DaraCore.is_null(request.refresh):
            body['refresh'] = request.refresh
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.replica):
            body['replica'] = request.replica
        if not DaraCore.is_null(request.restart):
            body['restart'] = request.restart
        if not DaraCore.is_null(request.scale):
            body['scale'] = request.scale
        if not DaraCore.is_null(request.spark_configs):
            body['sparkConfigs'] = request.spark_configs
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateKyuubiServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_kyuubi_service_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.UpdateKyuubiServiceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateKyuubiServiceResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.compute_instance):
            body['computeInstance'] = request.compute_instance
        if not DaraCore.is_null(request.expected_replica):
            body['expectedReplica'] = request.expected_replica
        if not DaraCore.is_null(request.kyuubi_configs):
            body['kyuubiConfigs'] = request.kyuubi_configs
        if not DaraCore.is_null(request.kyuubi_release_version):
            body['kyuubiReleaseVersion'] = request.kyuubi_release_version
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.public_endpoint_enabled):
            body['publicEndpointEnabled'] = request.public_endpoint_enabled
        if not DaraCore.is_null(request.queue):
            body['queue'] = request.queue
        if not DaraCore.is_null(request.refresh):
            body['refresh'] = request.refresh
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        if not DaraCore.is_null(request.replica):
            body['replica'] = request.replica
        if not DaraCore.is_null(request.restart):
            body['restart'] = request.restart
        if not DaraCore.is_null(request.scale):
            body['scale'] = request.scale
        if not DaraCore.is_null(request.spark_configs):
            body['sparkConfigs'] = request.spark_configs
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateKyuubiService',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/kyuubi/{DaraURL.percent_encode(workspace_id)}/{DaraURL.percent_encode(kyuubi_service_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateKyuubiServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_kyuubi_service(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.UpdateKyuubiServiceRequest,
    ) -> main_models.UpdateKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_kyuubi_service_with_options(workspace_id, kyuubi_service_id, request, headers, runtime)

    async def update_kyuubi_service_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        request: main_models.UpdateKyuubiServiceRequest,
    ) -> main_models.UpdateKyuubiServiceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_kyuubi_service_with_options_async(workspace_id, kyuubi_service_id, request, headers, runtime)

    def update_kyuubi_token_with_options(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.UpdateKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.member_arns):
            body['memberArns'] = request.member_arns
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.spark_role):
            body['sparkRole'] = request.spark_role
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateKyuubiTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_kyuubi_token_with_options_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.UpdateKyuubiTokenRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateKyuubiTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auto_expire_configuration):
            body['autoExpireConfiguration'] = request.auto_expire_configuration
        if not DaraCore.is_null(request.member_arns):
            body['memberArns'] = request.member_arns
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.spark_role):
            body['sparkRole'] = request.spark_role
        if not DaraCore.is_null(request.token):
            body['token'] = request.token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateKyuubiToken',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/kyuubiService/{DaraURL.percent_encode(kyuubi_service_id)}/token/{DaraURL.percent_encode(token_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateKyuubiTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_kyuubi_token(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.UpdateKyuubiTokenRequest,
    ) -> main_models.UpdateKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_kyuubi_token_with_options(workspace_id, kyuubi_service_id, token_id, request, headers, runtime)

    async def update_kyuubi_token_async(
        self,
        workspace_id: str,
        kyuubi_service_id: str,
        token_id: str,
        request: main_models.UpdateKyuubiTokenRequest,
    ) -> main_models.UpdateKyuubiTokenResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_kyuubi_token_with_options_async(workspace_id, kyuubi_service_id, token_id, request, headers, runtime)

    def update_livy_compute_with_options(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.UpdateLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auth_type):
            body['authType'] = request.auth_type
        if not DaraCore.is_null(request.auto_start_configuration):
            body['autoStartConfiguration'] = request.auto_start_configuration
        if not DaraCore.is_null(request.auto_stop_configuration):
            body['autoStopConfiguration'] = request.auto_stop_configuration
        if not DaraCore.is_null(request.cpu_limit):
            body['cpuLimit'] = request.cpu_limit
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_public):
            body['enablePublic'] = request.enable_public
        if not DaraCore.is_null(request.environment_id):
            body['environmentId'] = request.environment_id
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.livy_release_version):
            body['livyReleaseVersion'] = request.livy_release_version
        if not DaraCore.is_null(request.livy_server_conf):
            body['livyServerConf'] = request.livy_server_conf
        if not DaraCore.is_null(request.livy_version):
            body['livyVersion'] = request.livy_version
        if not DaraCore.is_null(request.memory_limit):
            body['memoryLimit'] = request.memory_limit
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_name):
            body['networkName'] = request.network_name
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateLivyComputeResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_livy_compute_with_options_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.UpdateLivyComputeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateLivyComputeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.auth_type):
            body['authType'] = request.auth_type
        if not DaraCore.is_null(request.auto_start_configuration):
            body['autoStartConfiguration'] = request.auto_start_configuration
        if not DaraCore.is_null(request.auto_stop_configuration):
            body['autoStopConfiguration'] = request.auto_stop_configuration
        if not DaraCore.is_null(request.cpu_limit):
            body['cpuLimit'] = request.cpu_limit
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_public):
            body['enablePublic'] = request.enable_public
        if not DaraCore.is_null(request.environment_id):
            body['environmentId'] = request.environment_id
        if not DaraCore.is_null(request.fusion):
            body['fusion'] = request.fusion
        if not DaraCore.is_null(request.livy_release_version):
            body['livyReleaseVersion'] = request.livy_release_version
        if not DaraCore.is_null(request.livy_server_conf):
            body['livyServerConf'] = request.livy_server_conf
        if not DaraCore.is_null(request.livy_version):
            body['livyVersion'] = request.livy_version
        if not DaraCore.is_null(request.memory_limit):
            body['memoryLimit'] = request.memory_limit
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_name):
            body['networkName'] = request.network_name
        if not DaraCore.is_null(request.queue_name):
            body['queueName'] = request.queue_name
        if not DaraCore.is_null(request.release_version):
            body['releaseVersion'] = request.release_version
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateLivyCompute',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/interactive/v1/workspace/{DaraURL.percent_encode(workspace_biz_id)}/livycompute/{DaraURL.percent_encode(livy_compute_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateLivyComputeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_livy_compute(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.UpdateLivyComputeRequest,
    ) -> main_models.UpdateLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_livy_compute_with_options(workspace_biz_id, livy_compute_id, request, headers, runtime)

    async def update_livy_compute_async(
        self,
        workspace_biz_id: str,
        livy_compute_id: str,
        request: main_models.UpdateLivyComputeRequest,
    ) -> main_models.UpdateLivyComputeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_livy_compute_with_options_async(workspace_biz_id, livy_compute_id, request, headers, runtime)

    def update_process_definition_with_schedule_with_options(
        self,
        biz_id: str,
        code: str,
        tmp_req: main_models.UpdateProcessDefinitionWithScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProcessDefinitionWithScheduleResponse:
        tmp_req.validate()
        request = main_models.UpdateProcessDefinitionWithScheduleShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.global_params):
            request.global_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.global_params, 'globalParams', 'json')
        if not DaraCore.is_null(tmp_req.schedule):
            request.schedule_shrink = Utils.array_to_string_with_specified_style(tmp_req.schedule, 'schedule', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        if not DaraCore.is_null(tmp_req.task_definition_json):
            request.task_definition_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_definition_json, 'taskDefinitionJson', 'json')
        if not DaraCore.is_null(tmp_req.task_relation_json):
            request.task_relation_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_relation_json, 'taskRelationJson', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_email_address):
            query['alertEmailAddress'] = request.alert_email_address
        if not DaraCore.is_null(request.description):
            query['description'] = request.description
        if not DaraCore.is_null(request.execution_type):
            query['executionType'] = request.execution_type
        if not DaraCore.is_null(request.global_params_shrink):
            query['globalParams'] = request.global_params_shrink
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.publish):
            query['publish'] = request.publish
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.release_state):
            query['releaseState'] = request.release_state
        if not DaraCore.is_null(request.resource_queue):
            query['resourceQueue'] = request.resource_queue
        if not DaraCore.is_null(request.retry_times):
            query['retryTimes'] = request.retry_times
        if not DaraCore.is_null(request.run_as):
            query['runAs'] = request.run_as
        if not DaraCore.is_null(request.schedule_shrink):
            query['schedule'] = request.schedule_shrink
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.task_definition_json_shrink):
            query['taskDefinitionJson'] = request.task_definition_json_shrink
        if not DaraCore.is_null(request.task_parallelism):
            query['taskParallelism'] = request.task_parallelism
        if not DaraCore.is_null(request.task_relation_json_shrink):
            query['taskRelationJson'] = request.task_relation_json_shrink
        if not DaraCore.is_null(request.timeout):
            query['timeout'] = request.timeout
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProcessDefinitionWithSchedule',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/process-definition/{DaraURL.percent_encode(code)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProcessDefinitionWithScheduleResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_process_definition_with_schedule_with_options_async(
        self,
        biz_id: str,
        code: str,
        tmp_req: main_models.UpdateProcessDefinitionWithScheduleRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateProcessDefinitionWithScheduleResponse:
        tmp_req.validate()
        request = main_models.UpdateProcessDefinitionWithScheduleShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.global_params):
            request.global_params_shrink = Utils.array_to_string_with_specified_style(tmp_req.global_params, 'globalParams', 'json')
        if not DaraCore.is_null(tmp_req.schedule):
            request.schedule_shrink = Utils.array_to_string_with_specified_style(tmp_req.schedule, 'schedule', 'json')
        if not DaraCore.is_null(tmp_req.tags):
            request.tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.tags, 'tags', 'json')
        if not DaraCore.is_null(tmp_req.task_definition_json):
            request.task_definition_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_definition_json, 'taskDefinitionJson', 'json')
        if not DaraCore.is_null(tmp_req.task_relation_json):
            request.task_relation_json_shrink = Utils.array_to_string_with_specified_style(tmp_req.task_relation_json, 'taskRelationJson', 'json')
        query = {}
        if not DaraCore.is_null(request.alert_email_address):
            query['alertEmailAddress'] = request.alert_email_address
        if not DaraCore.is_null(request.description):
            query['description'] = request.description
        if not DaraCore.is_null(request.execution_type):
            query['executionType'] = request.execution_type
        if not DaraCore.is_null(request.global_params_shrink):
            query['globalParams'] = request.global_params_shrink
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.product_namespace):
            query['productNamespace'] = request.product_namespace
        if not DaraCore.is_null(request.publish):
            query['publish'] = request.publish
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        if not DaraCore.is_null(request.release_state):
            query['releaseState'] = request.release_state
        if not DaraCore.is_null(request.resource_queue):
            query['resourceQueue'] = request.resource_queue
        if not DaraCore.is_null(request.retry_times):
            query['retryTimes'] = request.retry_times
        if not DaraCore.is_null(request.run_as):
            query['runAs'] = request.run_as
        if not DaraCore.is_null(request.schedule_shrink):
            query['schedule'] = request.schedule_shrink
        if not DaraCore.is_null(request.tags_shrink):
            query['tags'] = request.tags_shrink
        if not DaraCore.is_null(request.task_definition_json_shrink):
            query['taskDefinitionJson'] = request.task_definition_json_shrink
        if not DaraCore.is_null(request.task_parallelism):
            query['taskParallelism'] = request.task_parallelism
        if not DaraCore.is_null(request.task_relation_json_shrink):
            query['taskRelationJson'] = request.task_relation_json_shrink
        if not DaraCore.is_null(request.timeout):
            query['timeout'] = request.timeout
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateProcessDefinitionWithSchedule',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/dolphinscheduler/projects/{DaraURL.percent_encode(biz_id)}/process-definition/{DaraURL.percent_encode(code)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateProcessDefinitionWithScheduleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_process_definition_with_schedule(
        self,
        biz_id: str,
        code: str,
        request: main_models.UpdateProcessDefinitionWithScheduleRequest,
    ) -> main_models.UpdateProcessDefinitionWithScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_process_definition_with_schedule_with_options(biz_id, code, request, headers, runtime)

    async def update_process_definition_with_schedule_async(
        self,
        biz_id: str,
        code: str,
        request: main_models.UpdateProcessDefinitionWithScheduleRequest,
    ) -> main_models.UpdateProcessDefinitionWithScheduleResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_process_definition_with_schedule_with_options_async(biz_id, code, request, headers, runtime)

    def update_ray_cluster_with_options(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.UpdateRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_metrics_upload):
            body['enableMetricsUpload'] = request.enable_metrics_upload
        if not DaraCore.is_null(request.extra_param):
            body['extraParam'] = request.extra_param
        if not DaraCore.is_null(request.head_spec):
            body['headSpec'] = request.head_spec
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_service_name):
            body['networkServiceName'] = request.network_service_name
        if not DaraCore.is_null(request.sls_log_store):
            body['slsLogStore'] = request.sls_log_store
        if not DaraCore.is_null(request.sls_project):
            body['slsProject'] = request.sls_project
        if not DaraCore.is_null(request.volume_ids):
            body['volumeIds'] = request.volume_ids
        if not DaraCore.is_null(request.worker_spec):
            body['workerSpec'] = request.worker_spec
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateRayClusterResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_ray_cluster_with_options_async(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.UpdateRayClusterRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateRayClusterResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.description):
            body['description'] = request.description
        if not DaraCore.is_null(request.display_release_version):
            body['displayReleaseVersion'] = request.display_release_version
        if not DaraCore.is_null(request.enable_metrics_upload):
            body['enableMetricsUpload'] = request.enable_metrics_upload
        if not DaraCore.is_null(request.extra_param):
            body['extraParam'] = request.extra_param
        if not DaraCore.is_null(request.head_spec):
            body['headSpec'] = request.head_spec
        if not DaraCore.is_null(request.name):
            body['name'] = request.name
        if not DaraCore.is_null(request.network_service_name):
            body['networkServiceName'] = request.network_service_name
        if not DaraCore.is_null(request.sls_log_store):
            body['slsLogStore'] = request.sls_log_store
        if not DaraCore.is_null(request.sls_project):
            body['slsProject'] = request.sls_project
        if not DaraCore.is_null(request.volume_ids):
            body['volumeIds'] = request.volume_ids
        if not DaraCore.is_null(request.worker_spec):
            body['workerSpec'] = request.worker_spec
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateRayCluster',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/{DaraURL.percent_encode(workspace_id)}/rayCluster/{DaraURL.percent_encode(cluster_id)}',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateRayClusterResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_ray_cluster(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.UpdateRayClusterRequest,
    ) -> main_models.UpdateRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_ray_cluster_with_options(workspace_id, cluster_id, request, headers, runtime)

    async def update_ray_cluster_async(
        self,
        workspace_id: str,
        cluster_id: str,
        request: main_models.UpdateRayClusterRequest,
    ) -> main_models.UpdateRayClusterResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_ray_cluster_with_options_async(workspace_id, cluster_id, request, headers, runtime)

    def update_workspace_with_options(
        self,
        request: main_models.UpdateWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.cu):
            body['cu'] = request.cu
        if not DaraCore.is_null(request.gpu):
            body['gpu'] = request.gpu
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.gpu_subscription):
            body['gpuSubscription'] = request.gpu_subscription
        if not DaraCore.is_null(request.ip_white_list):
            body['ipWhiteList'] = request.ip_white_list
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.subscription):
            body['subscription'] = request.subscription
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_name):
            body['workspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/update',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWorkspaceResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_workspace_with_options_async(
        self,
        request: main_models.UpdateWorkspaceRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWorkspaceResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['regionId'] = request.region_id
        body = {}
        if not DaraCore.is_null(request.cu):
            body['cu'] = request.cu
        if not DaraCore.is_null(request.gpu):
            body['gpu'] = request.gpu
        if not DaraCore.is_null(request.gpu_spec):
            body['gpuSpec'] = request.gpu_spec
        if not DaraCore.is_null(request.gpu_subscription):
            body['gpuSubscription'] = request.gpu_subscription
        if not DaraCore.is_null(request.ip_white_list):
            body['ipWhiteList'] = request.ip_white_list
        if not DaraCore.is_null(request.resource_group_id):
            body['resourceGroupId'] = request.resource_group_id
        if not DaraCore.is_null(request.subscription):
            body['subscription'] = request.subscription
        if not DaraCore.is_null(request.workspace_id):
            body['workspaceId'] = request.workspace_id
        if not DaraCore.is_null(request.workspace_name):
            body['workspaceName'] = request.workspace_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWorkspace',
            version = '2023-08-08',
            protocol = 'HTTPS',
            pathname = f'/api/v1/workspaces/update',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWorkspaceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_workspace(
        self,
        request: main_models.UpdateWorkspaceRequest,
    ) -> main_models.UpdateWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_workspace_with_options(request, headers, runtime)

    async def update_workspace_async(
        self,
        request: main_models.UpdateWorkspaceRequest,
    ) -> main_models.UpdateWorkspaceResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_workspace_with_options_async(request, headers, runtime)
