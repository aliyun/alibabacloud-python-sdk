# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import builtins as _builtins
import importlib as _importlib

from typing import Dict

from alibabacloud_aisc20260101 import models as main_models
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
        self._product_id = 'AISC'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'cn-zhangjiakou': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-wulanchabu': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-qingdao': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-nanjing': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-huhehaote': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-hangzhou': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-guangzhou': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-beijing': 'aisc.cn-shanghai.aliyuncs.com',
            'ap-southeast-7': 'aisc.ap-southeast-1.aliyuncs.com',
            'ap-southeast-6': 'aisc.ap-southeast-1.aliyuncs.com',
            'ap-southeast-5': 'aisc.ap-southeast-1.aliyuncs.com',
            'ap-northeast-2': 'aisc.ap-southeast-1.aliyuncs.com',
            'ap-northeast-1': 'aisc.ap-southeast-1.aliyuncs.com',
            'eu-central-1': 'aisc.ap-southeast-1.aliyuncs.com',
            'eu-west-1': 'aisc.ap-southeast-1.aliyuncs.com',
            'us-east-1': 'aisc.ap-southeast-1.aliyuncs.com',
            'us-west-1': 'aisc.ap-southeast-1.aliyuncs.com',
            'me-east-1': 'aisc.ap-southeast-1.aliyuncs.com',
            'cn-beijing-finance-1': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-hangzhou-finance': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-heyuan-acdr-1': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-shanghai-finance-1': 'aisc.cn-shanghai.aliyuncs.com',
            'cn-shenzhen-finance-1': 'aisc.cn-shanghai.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('aisc', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)
        if _builtins.getattr(self, '_attribute_map', None) is not None:
            if self._attribute_map.key is None:
                self._attribute_map.key = {}
            self._attribute_map.key['productVersion'] = _get_product_version("alibabacloud_aisc20260101")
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

    def create_attack_target_with_options(
        self,
        request: main_models.CreateAttackTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAttackTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.connection_config):
            query['ConnectionConfig'] = request.connection_config
        if not DaraCore.is_null(request.connection_method):
            query['ConnectionMethod'] = request.connection_method
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.endpoint):
            query['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.model_name):
            query['ModelName'] = request.model_name
        if not DaraCore.is_null(request.provider):
            query['Provider'] = request.provider
        if not DaraCore.is_null(request.target_name):
            query['TargetName'] = request.target_name
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAttackTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAttackTargetResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_attack_target_with_options_async(
        self,
        request: main_models.CreateAttackTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateAttackTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.connection_config):
            query['ConnectionConfig'] = request.connection_config
        if not DaraCore.is_null(request.connection_method):
            query['ConnectionMethod'] = request.connection_method
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.endpoint):
            query['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.model_name):
            query['ModelName'] = request.model_name
        if not DaraCore.is_null(request.provider):
            query['Provider'] = request.provider
        if not DaraCore.is_null(request.target_name):
            query['TargetName'] = request.target_name
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateAttackTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateAttackTargetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_attack_target(
        self,
        request: main_models.CreateAttackTargetRequest,
    ) -> main_models.CreateAttackTargetResponse:
        runtime = RuntimeOptions()
        return self.create_attack_target_with_options(request, runtime)

    async def create_attack_target_async(
        self,
        request: main_models.CreateAttackTargetRequest,
    ) -> main_models.CreateAttackTargetResponse:
        runtime = RuntimeOptions()
        return await self.create_attack_target_with_options_async(request, runtime)

    def create_skill_file_check_with_options(
        self,
        request: main_models.CreateSkillFileCheckRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSkillFileCheckResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.files):
            query['Files'] = request.files
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSkillFileCheck',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSkillFileCheckResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_skill_file_check_with_options_async(
        self,
        request: main_models.CreateSkillFileCheckRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSkillFileCheckResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.files):
            query['Files'] = request.files
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSkillFileCheck',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSkillFileCheckResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_skill_file_check(
        self,
        request: main_models.CreateSkillFileCheckRequest,
    ) -> main_models.CreateSkillFileCheckResponse:
        runtime = RuntimeOptions()
        return self.create_skill_file_check_with_options(request, runtime)

    async def create_skill_file_check_async(
        self,
        request: main_models.CreateSkillFileCheckRequest,
    ) -> main_models.CreateSkillFileCheckResponse:
        runtime = RuntimeOptions()
        return await self.create_skill_file_check_with_options_async(request, runtime)

    def create_target_scan_task_with_options(
        self,
        request: main_models.CreateTargetScanTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateTargetScanTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.sample_level):
            query['SampleLevel'] = request.sample_level
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateTargetScanTask',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTargetScanTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_target_scan_task_with_options_async(
        self,
        request: main_models.CreateTargetScanTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateTargetScanTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.sample_level):
            query['SampleLevel'] = request.sample_level
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateTargetScanTask',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTargetScanTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_target_scan_task(
        self,
        request: main_models.CreateTargetScanTaskRequest,
    ) -> main_models.CreateTargetScanTaskResponse:
        runtime = RuntimeOptions()
        return self.create_target_scan_task_with_options(request, runtime)

    async def create_target_scan_task_async(
        self,
        request: main_models.CreateTargetScanTaskRequest,
    ) -> main_models.CreateTargetScanTaskResponse:
        runtime = RuntimeOptions()
        return await self.create_target_scan_task_with_options_async(request, runtime)

    def delete_attack_target_with_options(
        self,
        request: main_models.DeleteAttackTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAttackTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAttackTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAttackTargetResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_attack_target_with_options_async(
        self,
        request: main_models.DeleteAttackTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteAttackTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteAttackTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteAttackTargetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_attack_target(
        self,
        request: main_models.DeleteAttackTargetRequest,
    ) -> main_models.DeleteAttackTargetResponse:
        runtime = RuntimeOptions()
        return self.delete_attack_target_with_options(request, runtime)

    async def delete_attack_target_async(
        self,
        request: main_models.DeleteAttackTargetRequest,
    ) -> main_models.DeleteAttackTargetResponse:
        runtime = RuntimeOptions()
        return await self.delete_attack_target_with_options_async(request, runtime)

    def delete_scanner_task_with_options(
        self,
        request: main_models.DeleteScannerTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteScannerTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteScannerTask',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteScannerTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_scanner_task_with_options_async(
        self,
        request: main_models.DeleteScannerTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteScannerTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteScannerTask',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteScannerTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_scanner_task(
        self,
        request: main_models.DeleteScannerTaskRequest,
    ) -> main_models.DeleteScannerTaskResponse:
        runtime = RuntimeOptions()
        return self.delete_scanner_task_with_options(request, runtime)

    async def delete_scanner_task_async(
        self,
        request: main_models.DeleteScannerTaskRequest,
    ) -> main_models.DeleteScannerTaskResponse:
        runtime = RuntimeOptions()
        return await self.delete_scanner_task_with_options_async(request, runtime)

    def generate_relay_poller_script_with_options(
        self,
        request: main_models.GenerateRelayPollerScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateRelayPollerScriptResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateRelayPollerScript',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateRelayPollerScriptResponse(),
            self.call_api(params, req, runtime)
        )

    async def generate_relay_poller_script_with_options_async(
        self,
        request: main_models.GenerateRelayPollerScriptRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GenerateRelayPollerScriptResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GenerateRelayPollerScript',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GenerateRelayPollerScriptResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def generate_relay_poller_script(
        self,
        request: main_models.GenerateRelayPollerScriptRequest,
    ) -> main_models.GenerateRelayPollerScriptResponse:
        runtime = RuntimeOptions()
        return self.generate_relay_poller_script_with_options(request, runtime)

    async def generate_relay_poller_script_async(
        self,
        request: main_models.GenerateRelayPollerScriptRequest,
    ) -> main_models.GenerateRelayPollerScriptResponse:
        runtime = RuntimeOptions()
        return await self.generate_relay_poller_script_with_options_async(request, runtime)

    def get_attack_target_with_options(
        self,
        request: main_models.GetAttackTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAttackTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAttackTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAttackTargetResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_attack_target_with_options_async(
        self,
        request: main_models.GetAttackTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAttackTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAttackTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAttackTargetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_attack_target(
        self,
        request: main_models.GetAttackTargetRequest,
    ) -> main_models.GetAttackTargetResponse:
        runtime = RuntimeOptions()
        return self.get_attack_target_with_options(request, runtime)

    async def get_attack_target_async(
        self,
        request: main_models.GetAttackTargetRequest,
    ) -> main_models.GetAttackTargetResponse:
        runtime = RuntimeOptions()
        return await self.get_attack_target_with_options_async(request, runtime)

    def get_scanner_task_hit_data_url_with_options(
        self,
        request: main_models.GetScannerTaskHitDataUrlRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScannerTaskHitDataUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScannerTaskHitDataUrl',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScannerTaskHitDataUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_scanner_task_hit_data_url_with_options_async(
        self,
        request: main_models.GetScannerTaskHitDataUrlRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScannerTaskHitDataUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScannerTaskHitDataUrl',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScannerTaskHitDataUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_scanner_task_hit_data_url(
        self,
        request: main_models.GetScannerTaskHitDataUrlRequest,
    ) -> main_models.GetScannerTaskHitDataUrlResponse:
        runtime = RuntimeOptions()
        return self.get_scanner_task_hit_data_url_with_options(request, runtime)

    async def get_scanner_task_hit_data_url_async(
        self,
        request: main_models.GetScannerTaskHitDataUrlRequest,
    ) -> main_models.GetScannerTaskHitDataUrlResponse:
        runtime = RuntimeOptions()
        return await self.get_scanner_task_hit_data_url_with_options_async(request, runtime)

    def get_scanner_task_result_html_url_with_options(
        self,
        request: main_models.GetScannerTaskResultHtmlUrlRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScannerTaskResultHtmlUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScannerTaskResultHtmlUrl',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScannerTaskResultHtmlUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_scanner_task_result_html_url_with_options_async(
        self,
        request: main_models.GetScannerTaskResultHtmlUrlRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetScannerTaskResultHtmlUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetScannerTaskResultHtmlUrl',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetScannerTaskResultHtmlUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_scanner_task_result_html_url(
        self,
        request: main_models.GetScannerTaskResultHtmlUrlRequest,
    ) -> main_models.GetScannerTaskResultHtmlUrlResponse:
        runtime = RuntimeOptions()
        return self.get_scanner_task_result_html_url_with_options(request, runtime)

    async def get_scanner_task_result_html_url_async(
        self,
        request: main_models.GetScannerTaskResultHtmlUrlRequest,
    ) -> main_models.GetScannerTaskResultHtmlUrlResponse:
        runtime = RuntimeOptions()
        return await self.get_scanner_task_result_html_url_with_options_async(request, runtime)

    def list_aiagent_event_with_options(
        self,
        request: main_models.ListAIAgentEventRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAIAgentEventResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.asset_name):
            query['AssetName'] = request.asset_name
        if not DaraCore.is_null(request.asset_type):
            query['AssetType'] = request.asset_type
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.infra_instance_id):
            query['InfraInstanceId'] = request.infra_instance_id
        if not DaraCore.is_null(request.infra_name):
            query['InfraName'] = request.infra_name
        if not DaraCore.is_null(request.infra_region_id):
            query['InfraRegionId'] = request.infra_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.order):
            query['Order'] = request.order
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_directory_account_id):
            query['ResourceDirectoryAccountId'] = request.resource_directory_account_id
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.risk_name):
            query['RiskName'] = request.risk_name
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.status_list):
            query['StatusList'] = request.status_list
        if not DaraCore.is_null(request.vendor):
            query['Vendor'] = request.vendor
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAIAgentEvent',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAIAgentEventResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_aiagent_event_with_options_async(
        self,
        request: main_models.ListAIAgentEventRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAIAgentEventResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_id):
            query['AppId'] = request.app_id
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.asset_name):
            query['AssetName'] = request.asset_name
        if not DaraCore.is_null(request.asset_type):
            query['AssetType'] = request.asset_type
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.infra_instance_id):
            query['InfraInstanceId'] = request.infra_instance_id
        if not DaraCore.is_null(request.infra_name):
            query['InfraName'] = request.infra_name
        if not DaraCore.is_null(request.infra_region_id):
            query['InfraRegionId'] = request.infra_region_id
        if not DaraCore.is_null(request.lang):
            query['Lang'] = request.lang
        if not DaraCore.is_null(request.order):
            query['Order'] = request.order
        if not DaraCore.is_null(request.order_by):
            query['OrderBy'] = request.order_by
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_directory_account_id):
            query['ResourceDirectoryAccountId'] = request.resource_directory_account_id
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.risk_name):
            query['RiskName'] = request.risk_name
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        if not DaraCore.is_null(request.status_list):
            query['StatusList'] = request.status_list
        if not DaraCore.is_null(request.vendor):
            query['Vendor'] = request.vendor
        if not DaraCore.is_null(request.workspace_id):
            query['WorkspaceId'] = request.workspace_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAIAgentEvent',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAIAgentEventResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_aiagent_event(
        self,
        request: main_models.ListAIAgentEventRequest,
    ) -> main_models.ListAIAgentEventResponse:
        runtime = RuntimeOptions()
        return self.list_aiagent_event_with_options(request, runtime)

    async def list_aiagent_event_async(
        self,
        request: main_models.ListAIAgentEventRequest,
    ) -> main_models.ListAIAgentEventResponse:
        runtime = RuntimeOptions()
        return await self.list_aiagent_event_with_options_async(request, runtime)

    def list_attack_targets_with_options(
        self,
        request: main_models.ListAttackTargetsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAttackTargetsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.first_scan_time_end):
            query['FirstScanTimeEnd'] = request.first_scan_time_end
        if not DaraCore.is_null(request.first_scan_time_start):
            query['FirstScanTimeStart'] = request.first_scan_time_start
        if not DaraCore.is_null(request.last_scan_status):
            query['LastScanStatus'] = request.last_scan_status
        if not DaraCore.is_null(request.last_scan_time_end):
            query['LastScanTimeEnd'] = request.last_scan_time_end
        if not DaraCore.is_null(request.last_scan_time_start):
            query['LastScanTimeStart'] = request.last_scan_time_start
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider):
            query['Provider'] = request.provider
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.sort_field):
            query['SortField'] = request.sort_field
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.target_name):
            query['TargetName'] = request.target_name
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAttackTargets',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAttackTargetsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_attack_targets_with_options_async(
        self,
        request: main_models.ListAttackTargetsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAttackTargetsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.first_scan_time_end):
            query['FirstScanTimeEnd'] = request.first_scan_time_end
        if not DaraCore.is_null(request.first_scan_time_start):
            query['FirstScanTimeStart'] = request.first_scan_time_start
        if not DaraCore.is_null(request.last_scan_status):
            query['LastScanStatus'] = request.last_scan_status
        if not DaraCore.is_null(request.last_scan_time_end):
            query['LastScanTimeEnd'] = request.last_scan_time_end
        if not DaraCore.is_null(request.last_scan_time_start):
            query['LastScanTimeStart'] = request.last_scan_time_start
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.provider):
            query['Provider'] = request.provider
        if not DaraCore.is_null(request.risk_level):
            query['RiskLevel'] = request.risk_level
        if not DaraCore.is_null(request.sort_field):
            query['SortField'] = request.sort_field
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        if not DaraCore.is_null(request.target_name):
            query['TargetName'] = request.target_name
        if not DaraCore.is_null(request.target_type):
            query['TargetType'] = request.target_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAttackTargets',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAttackTargetsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_attack_targets(
        self,
        request: main_models.ListAttackTargetsRequest,
    ) -> main_models.ListAttackTargetsResponse:
        runtime = RuntimeOptions()
        return self.list_attack_targets_with_options(request, runtime)

    async def list_attack_targets_async(
        self,
        request: main_models.ListAttackTargetsRequest,
    ) -> main_models.ListAttackTargetsResponse:
        runtime = RuntimeOptions()
        return await self.list_attack_targets_with_options_async(request, runtime)

    def list_scan_tasks_by_target_with_options(
        self,
        request: main_models.ListScanTasksByTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScanTasksByTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sample_level):
            query['SampleLevel'] = request.sample_level
        if not DaraCore.is_null(request.scan_type):
            query['ScanType'] = request.scan_type
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.task_status):
            query['TaskStatus'] = request.task_status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListScanTasksByTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScanTasksByTargetResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_scan_tasks_by_target_with_options_async(
        self,
        request: main_models.ListScanTasksByTargetRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListScanTasksByTargetResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sample_level):
            query['SampleLevel'] = request.sample_level
        if not DaraCore.is_null(request.scan_type):
            query['ScanType'] = request.scan_type
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.task_status):
            query['TaskStatus'] = request.task_status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListScanTasksByTarget',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListScanTasksByTargetResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_scan_tasks_by_target(
        self,
        request: main_models.ListScanTasksByTargetRequest,
    ) -> main_models.ListScanTasksByTargetResponse:
        runtime = RuntimeOptions()
        return self.list_scan_tasks_by_target_with_options(request, runtime)

    async def list_scan_tasks_by_target_async(
        self,
        request: main_models.ListScanTasksByTargetRequest,
    ) -> main_models.ListScanTasksByTargetResponse:
        runtime = RuntimeOptions()
        return await self.list_scan_tasks_by_target_with_options_async(request, runtime)

    def list_sub_tasks_with_options(
        self,
        request: main_models.ListSubTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSubTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.only_running):
            query['OnlyRunning'] = request.only_running
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_directory_account_id):
            query['ResourceDirectoryAccountId'] = request.resource_directory_account_id
        if not DaraCore.is_null(request.root_task_id):
            query['RootTaskId'] = request.root_task_id
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSubTasks',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSubTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_sub_tasks_with_options_async(
        self,
        request: main_models.ListSubTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListSubTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.current_page):
            query['CurrentPage'] = request.current_page
        if not DaraCore.is_null(request.only_running):
            query['OnlyRunning'] = request.only_running
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_directory_account_id):
            query['ResourceDirectoryAccountId'] = request.resource_directory_account_id
        if not DaraCore.is_null(request.root_task_id):
            query['RootTaskId'] = request.root_task_id
        if not DaraCore.is_null(request.task_type):
            query['TaskType'] = request.task_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSubTasks',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSubTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_sub_tasks(
        self,
        request: main_models.ListSubTasksRequest,
    ) -> main_models.ListSubTasksResponse:
        runtime = RuntimeOptions()
        return self.list_sub_tasks_with_options(request, runtime)

    async def list_sub_tasks_async(
        self,
        request: main_models.ListSubTasksRequest,
    ) -> main_models.ListSubTasksResponse:
        runtime = RuntimeOptions()
        return await self.list_sub_tasks_with_options_async(request, runtime)

    def stop_scanner_task_with_options(
        self,
        request: main_models.StopScannerTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopScannerTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopScannerTask',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopScannerTaskResponse(),
            self.call_api(params, req, runtime)
        )

    async def stop_scanner_task_with_options_async(
        self,
        request: main_models.StopScannerTaskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.StopScannerTaskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.scanner_task_id):
            query['ScannerTaskId'] = request.scanner_task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'StopScannerTask',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.StopScannerTaskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def stop_scanner_task(
        self,
        request: main_models.StopScannerTaskRequest,
    ) -> main_models.StopScannerTaskResponse:
        runtime = RuntimeOptions()
        return self.stop_scanner_task_with_options(request, runtime)

    async def stop_scanner_task_async(
        self,
        request: main_models.StopScannerTaskRequest,
    ) -> main_models.StopScannerTaskResponse:
        runtime = RuntimeOptions()
        return await self.stop_scanner_task_with_options_async(request, runtime)

    def test_connectivity_with_options(
        self,
        request: main_models.TestConnectivityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestConnectivityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.check_id):
            query['CheckId'] = request.check_id
        if not DaraCore.is_null(request.connection_config):
            query['ConnectionConfig'] = request.connection_config
        if not DaraCore.is_null(request.connection_method):
            query['ConnectionMethod'] = request.connection_method
        if not DaraCore.is_null(request.endpoint):
            query['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.model_name):
            query['ModelName'] = request.model_name
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestConnectivity',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestConnectivityResponse(),
            self.call_api(params, req, runtime)
        )

    async def test_connectivity_with_options_async(
        self,
        request: main_models.TestConnectivityRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TestConnectivityResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key):
            query['ApiKey'] = request.api_key
        if not DaraCore.is_null(request.check_id):
            query['CheckId'] = request.check_id
        if not DaraCore.is_null(request.connection_config):
            query['ConnectionConfig'] = request.connection_config
        if not DaraCore.is_null(request.connection_method):
            query['ConnectionMethod'] = request.connection_method
        if not DaraCore.is_null(request.endpoint):
            query['Endpoint'] = request.endpoint
        if not DaraCore.is_null(request.model_name):
            query['ModelName'] = request.model_name
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TestConnectivity',
            version = '2026-01-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TestConnectivityResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def test_connectivity(
        self,
        request: main_models.TestConnectivityRequest,
    ) -> main_models.TestConnectivityResponse:
        runtime = RuntimeOptions()
        return self.test_connectivity_with_options(request, runtime)

    async def test_connectivity_async(
        self,
        request: main_models.TestConnectivityRequest,
    ) -> main_models.TestConnectivityResponse:
        runtime = RuntimeOptions()
        return await self.test_connectivity_with_options_async(request, runtime)
