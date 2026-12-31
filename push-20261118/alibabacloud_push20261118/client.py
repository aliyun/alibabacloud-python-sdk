# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

import builtins as _builtins
import importlib as _importlib

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_push20261118 import models as main_models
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
        self._product_id = 'Push'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'ap-northeast-1': 'cloudpush.aliyuncs.com',
            'ap-northeast-2-pop': 'cloudpush.aliyuncs.com',
            'ap-south-1': 'cloudpush.aliyuncs.com',
            'ap-southeast-1': 'cloudpush.aliyuncs.com',
            'ap-southeast-2': 'cloudpush.aliyuncs.com',
            'ap-southeast-3': 'cloudpush.aliyuncs.com',
            'ap-southeast-5': 'cloudpush.aliyuncs.com',
            'cn-beijing': 'cloudpush.aliyuncs.com',
            'cn-beijing-finance-1': 'cloudpush.aliyuncs.com',
            'cn-beijing-finance-pop': 'cloudpush.aliyuncs.com',
            'cn-beijing-gov-1': 'cloudpush.aliyuncs.com',
            'cn-beijing-nu16-b01': 'cloudpush.aliyuncs.com',
            'cn-chengdu': 'cloudpush.aliyuncs.com',
            'cn-edge-1': 'cloudpush.aliyuncs.com',
            'cn-fujian': 'cloudpush.aliyuncs.com',
            'cn-haidian-cm12-c01': 'cloudpush.aliyuncs.com',
            'cn-hangzhou': 'cloudpush.aliyuncs.com',
            'cn-hangzhou-bj-b01': 'cloudpush.aliyuncs.com',
            'cn-hangzhou-finance': 'cloudpush.aliyuncs.com',
            'cn-hangzhou-internal-prod-1': 'cloudpush.aliyuncs.com',
            'cn-hangzhou-internal-test-1': 'cloudpush.aliyuncs.com',
            'cn-hangzhou-internal-test-2': 'cloudpush.aliyuncs.com',
            'cn-hangzhou-internal-test-3': 'cloudpush.aliyuncs.com',
            'cn-hangzhou-test-306': 'cloudpush.aliyuncs.com',
            'cn-hongkong': 'cloudpush.aliyuncs.com',
            'cn-hongkong-finance-pop': 'cloudpush.aliyuncs.com',
            'cn-huhehaote': 'cloudpush.aliyuncs.com',
            'cn-north-2-gov-1': 'cloudpush.aliyuncs.com',
            'cn-qingdao': 'cloudpush.aliyuncs.com',
            'cn-qingdao-nebula': 'cloudpush.aliyuncs.com',
            'cn-shanghai': 'cloudpush.aliyuncs.com',
            'cn-shanghai-et15-b01': 'cloudpush.aliyuncs.com',
            'cn-shanghai-et2-b01': 'cloudpush.aliyuncs.com',
            'cn-shanghai-finance-1': 'cloudpush.aliyuncs.com',
            'cn-shanghai-inner': 'cloudpush.aliyuncs.com',
            'cn-shanghai-internal-test-1': 'cloudpush.aliyuncs.com',
            'cn-shenzhen': 'cloudpush.aliyuncs.com',
            'cn-shenzhen-finance-1': 'cloudpush.aliyuncs.com',
            'cn-shenzhen-inner': 'cloudpush.aliyuncs.com',
            'cn-shenzhen-st4-d01': 'cloudpush.aliyuncs.com',
            'cn-shenzhen-su18-b01': 'cloudpush.aliyuncs.com',
            'cn-wuhan': 'cloudpush.aliyuncs.com',
            'cn-yushanfang': 'cloudpush.aliyuncs.com',
            'cn-zhangbei-na61-b01': 'cloudpush.aliyuncs.com',
            'cn-zhangjiakou': 'cloudpush.aliyuncs.com',
            'cn-zhangjiakou-na62-a01': 'cloudpush.aliyuncs.com',
            'cn-zhengzhou-nebula-1': 'cloudpush.aliyuncs.com',
            'eu-central-1': 'cloudpush.aliyuncs.com',
            'eu-west-1': 'cloudpush.aliyuncs.com',
            'eu-west-1-oxs': 'cloudpush.aliyuncs.com',
            'me-east-1': 'cloudpush.aliyuncs.com',
            'rus-west-1-pop': 'cloudpush.aliyuncs.com',
            'us-east-1': 'cloudpush.aliyuncs.com',
            'us-west-1': 'cloudpush.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('push', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)
        if _builtins.getattr(self, '_attribute_map', None) is not None:
            if self._attribute_map.key is None:
                self._attribute_map.key = {}
            self._attribute_map.key['productVersion'] = _get_product_version("alibabacloud_push20261118")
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

    def bind_tag_with_options(
        self,
        request: main_models.BindTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BindTagResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.client_key):
            query['ClientKey'] = request.client_key
        if not DaraCore.is_null(request.key_type):
            query['KeyType'] = request.key_type
        if not DaraCore.is_null(request.tag_name):
            query['TagName'] = request.tag_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BindTag',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BindTagResponse(),
            self.call_api(params, req, runtime)
        )

    async def bind_tag_with_options_async(
        self,
        request: main_models.BindTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BindTagResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.client_key):
            query['ClientKey'] = request.client_key
        if not DaraCore.is_null(request.key_type):
            query['KeyType'] = request.key_type
        if not DaraCore.is_null(request.tag_name):
            query['TagName'] = request.tag_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BindTag',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BindTagResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def bind_tag(
        self,
        request: main_models.BindTagRequest,
    ) -> main_models.BindTagResponse:
        runtime = RuntimeOptions()
        return self.bind_tag_with_options(request, runtime)

    async def bind_tag_async(
        self,
        request: main_models.BindTagRequest,
    ) -> main_models.BindTagResponse:
        runtime = RuntimeOptions()
        return await self.bind_tag_with_options_async(request, runtime)

    def cancel_push_with_options(
        self,
        request: main_models.CancelPushRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelPushResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelPush',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelPushResponse(),
            self.call_api(params, req, runtime)
        )

    async def cancel_push_with_options_async(
        self,
        request: main_models.CancelPushRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CancelPushResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CancelPush',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CancelPushResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def cancel_push(
        self,
        request: main_models.CancelPushRequest,
    ) -> main_models.CancelPushResponse:
        runtime = RuntimeOptions()
        return self.cancel_push_with_options(request, runtime)

    async def cancel_push_async(
        self,
        request: main_models.CancelPushRequest,
    ) -> main_models.CancelPushResponse:
        runtime = RuntimeOptions()
        return await self.cancel_push_with_options_async(request, runtime)

    def check_certificate_with_options(
        self,
        request: main_models.CheckCertificateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckCertificateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckCertificate',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckCertificateResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_certificate_with_options_async(
        self,
        request: main_models.CheckCertificateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckCertificateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckCertificate',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckCertificateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_certificate(
        self,
        request: main_models.CheckCertificateRequest,
    ) -> main_models.CheckCertificateResponse:
        runtime = RuntimeOptions()
        return self.check_certificate_with_options(request, runtime)

    async def check_certificate_async(
        self,
        request: main_models.CheckCertificateRequest,
    ) -> main_models.CheckCertificateResponse:
        runtime = RuntimeOptions()
        return await self.check_certificate_with_options_async(request, runtime)

    def check_devices_with_options(
        self,
        request: main_models.CheckDevicesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckDevicesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.device_ids):
            query['DeviceIds'] = request.device_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckDevices',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckDevicesResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_devices_with_options_async(
        self,
        request: main_models.CheckDevicesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckDevicesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.device_ids):
            query['DeviceIds'] = request.device_ids
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckDevices',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckDevicesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_devices(
        self,
        request: main_models.CheckDevicesRequest,
    ) -> main_models.CheckDevicesResponse:
        runtime = RuntimeOptions()
        return self.check_devices_with_options(request, runtime)

    async def check_devices_async(
        self,
        request: main_models.CheckDevicesRequest,
    ) -> main_models.CheckDevicesResponse:
        runtime = RuntimeOptions()
        return await self.check_devices_with_options_async(request, runtime)

    def list_tags_with_options(
        self,
        request: main_models.ListTagsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTags',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tags_with_options_async(
        self,
        request: main_models.ListTagsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTags',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tags(
        self,
        request: main_models.ListTagsRequest,
    ) -> main_models.ListTagsResponse:
        runtime = RuntimeOptions()
        return self.list_tags_with_options(request, runtime)

    async def list_tags_async(
        self,
        request: main_models.ListTagsRequest,
    ) -> main_models.ListTagsResponse:
        runtime = RuntimeOptions()
        return await self.list_tags_with_options_async(request, runtime)

    def mass_push_v2with_options(
        self,
        tmp_req: main_models.MassPushV2Request,
        runtime: RuntimeOptions,
    ) -> main_models.MassPushV2Response:
        tmp_req.validate()
        request = main_models.MassPushV2ShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.push_tasks):
            request.push_tasks_shrink = Utils.array_to_string_with_specified_style(tmp_req.push_tasks, 'PushTasks', 'json')
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.idempotent_token):
            query['IdempotentToken'] = request.idempotent_token
        if not DaraCore.is_null(request.push_tasks_shrink):
            query['PushTasks'] = request.push_tasks_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MassPushV2',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MassPushV2Response(),
            self.call_api(params, req, runtime)
        )

    async def mass_push_v2with_options_async(
        self,
        tmp_req: main_models.MassPushV2Request,
        runtime: RuntimeOptions,
    ) -> main_models.MassPushV2Response:
        tmp_req.validate()
        request = main_models.MassPushV2ShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.push_tasks):
            request.push_tasks_shrink = Utils.array_to_string_with_specified_style(tmp_req.push_tasks, 'PushTasks', 'json')
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.idempotent_token):
            query['IdempotentToken'] = request.idempotent_token
        if not DaraCore.is_null(request.push_tasks_shrink):
            query['PushTasks'] = request.push_tasks_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'MassPushV2',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.MassPushV2Response(),
            await self.call_api_async(params, req, runtime)
        )

    def mass_push_v2(
        self,
        request: main_models.MassPushV2Request,
    ) -> main_models.MassPushV2Response:
        runtime = RuntimeOptions()
        return self.mass_push_v2with_options(request, runtime)

    async def mass_push_v2_async(
        self,
        request: main_models.MassPushV2Request,
    ) -> main_models.MassPushV2Response:
        runtime = RuntimeOptions()
        return await self.mass_push_v2with_options_async(request, runtime)

    def push_v2with_options(
        self,
        tmp_req: main_models.PushV2Request,
        runtime: RuntimeOptions,
    ) -> main_models.PushV2Response:
        tmp_req.validate()
        request = main_models.PushV2ShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.push_task):
            request.push_task_shrink = Utils.array_to_string_with_specified_style(tmp_req.push_task, 'PushTask', 'json')
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.idempotent_token):
            query['IdempotentToken'] = request.idempotent_token
        if not DaraCore.is_null(request.push_task_shrink):
            query['PushTask'] = request.push_task_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PushV2',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PushV2Response(),
            self.call_api(params, req, runtime)
        )

    async def push_v2with_options_async(
        self,
        tmp_req: main_models.PushV2Request,
        runtime: RuntimeOptions,
    ) -> main_models.PushV2Response:
        tmp_req.validate()
        request = main_models.PushV2ShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.push_task):
            request.push_task_shrink = Utils.array_to_string_with_specified_style(tmp_req.push_task, 'PushTask', 'json')
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.idempotent_token):
            query['IdempotentToken'] = request.idempotent_token
        if not DaraCore.is_null(request.push_task_shrink):
            query['PushTask'] = request.push_task_shrink
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'PushV2',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PushV2Response(),
            await self.call_api_async(params, req, runtime)
        )

    def push_v2(
        self,
        request: main_models.PushV2Request,
    ) -> main_models.PushV2Response:
        runtime = RuntimeOptions()
        return self.push_v2with_options(request, runtime)

    async def push_v2_async(
        self,
        request: main_models.PushV2Request,
    ) -> main_models.PushV2Response:
        runtime = RuntimeOptions()
        return await self.push_v2with_options_async(request, runtime)

    def query_device_info_with_options(
        self,
        request: main_models.QueryDeviceInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDeviceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDeviceInfo',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDeviceInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_device_info_with_options_async(
        self,
        request: main_models.QueryDeviceInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDeviceInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.device_id):
            query['DeviceId'] = request.device_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDeviceInfo',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDeviceInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_device_info(
        self,
        request: main_models.QueryDeviceInfoRequest,
    ) -> main_models.QueryDeviceInfoResponse:
        runtime = RuntimeOptions()
        return self.query_device_info_with_options(request, runtime)

    async def query_device_info_async(
        self,
        request: main_models.QueryDeviceInfoRequest,
    ) -> main_models.QueryDeviceInfoResponse:
        runtime = RuntimeOptions()
        return await self.query_device_info_with_options_async(request, runtime)

    def query_device_stat_with_options(
        self,
        request: main_models.QueryDeviceStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDeviceStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.device_type):
            query['DeviceType'] = request.device_type
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.query_type):
            query['QueryType'] = request.query_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDeviceStat',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDeviceStatResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_device_stat_with_options_async(
        self,
        request: main_models.QueryDeviceStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDeviceStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.device_type):
            query['DeviceType'] = request.device_type
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.query_type):
            query['QueryType'] = request.query_type
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDeviceStat',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDeviceStatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_device_stat(
        self,
        request: main_models.QueryDeviceStatRequest,
    ) -> main_models.QueryDeviceStatResponse:
        runtime = RuntimeOptions()
        return self.query_device_stat_with_options(request, runtime)

    async def query_device_stat_async(
        self,
        request: main_models.QueryDeviceStatRequest,
    ) -> main_models.QueryDeviceStatResponse:
        runtime = RuntimeOptions()
        return await self.query_device_stat_with_options_async(request, runtime)

    def query_devices_by_account_with_options(
        self,
        request: main_models.QueryDevicesByAccountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDevicesByAccountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDevicesByAccount',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDevicesByAccountResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_devices_by_account_with_options_async(
        self,
        request: main_models.QueryDevicesByAccountRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryDevicesByAccountResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.account):
            query['Account'] = request.account
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryDevicesByAccount',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDevicesByAccountResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_devices_by_account(
        self,
        request: main_models.QueryDevicesByAccountRequest,
    ) -> main_models.QueryDevicesByAccountResponse:
        runtime = RuntimeOptions()
        return self.query_devices_by_account_with_options(request, runtime)

    async def query_devices_by_account_async(
        self,
        request: main_models.QueryDevicesByAccountRequest,
    ) -> main_models.QueryDevicesByAccountResponse:
        runtime = RuntimeOptions()
        return await self.query_devices_by_account_with_options_async(request, runtime)

    def query_push_records_with_options(
        self,
        request: main_models.QueryPushRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryPushRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.push_type):
            query['PushType'] = request.push_type
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.target):
            query['Target'] = request.target
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryPushRecords',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryPushRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_push_records_with_options_async(
        self,
        request: main_models.QueryPushRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryPushRecordsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.max_results):
            query['MaxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.page):
            query['Page'] = request.page
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.push_type):
            query['PushType'] = request.push_type
        if not DaraCore.is_null(request.source):
            query['Source'] = request.source
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        if not DaraCore.is_null(request.target):
            query['Target'] = request.target
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryPushRecords',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryPushRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_push_records(
        self,
        request: main_models.QueryPushRecordsRequest,
    ) -> main_models.QueryPushRecordsResponse:
        runtime = RuntimeOptions()
        return self.query_push_records_with_options(request, runtime)

    async def query_push_records_async(
        self,
        request: main_models.QueryPushRecordsRequest,
    ) -> main_models.QueryPushRecordsResponse:
        runtime = RuntimeOptions()
        return await self.query_push_records_with_options_async(request, runtime)

    def query_push_stat_by_app_with_options(
        self,
        request: main_models.QueryPushStatByAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryPushStatByAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['Granularity'] = request.granularity
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryPushStatByApp',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryPushStatByAppResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_push_stat_by_app_with_options_async(
        self,
        request: main_models.QueryPushStatByAppRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryPushStatByAppResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['Granularity'] = request.granularity
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryPushStatByApp',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryPushStatByAppResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_push_stat_by_app(
        self,
        request: main_models.QueryPushStatByAppRequest,
    ) -> main_models.QueryPushStatByAppResponse:
        runtime = RuntimeOptions()
        return self.query_push_stat_by_app_with_options(request, runtime)

    async def query_push_stat_by_app_async(
        self,
        request: main_models.QueryPushStatByAppRequest,
    ) -> main_models.QueryPushStatByAppResponse:
        runtime = RuntimeOptions()
        return await self.query_push_stat_by_app_with_options_async(request, runtime)

    def query_push_stat_by_msg_with_options(
        self,
        request: main_models.QueryPushStatByMsgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryPushStatByMsgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryPushStatByMsg',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryPushStatByMsgResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_push_stat_by_msg_with_options_async(
        self,
        request: main_models.QueryPushStatByMsgRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryPushStatByMsgResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryPushStatByMsg',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryPushStatByMsgResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_push_stat_by_msg(
        self,
        request: main_models.QueryPushStatByMsgRequest,
    ) -> main_models.QueryPushStatByMsgResponse:
        runtime = RuntimeOptions()
        return self.query_push_stat_by_msg_with_options(request, runtime)

    async def query_push_stat_by_msg_async(
        self,
        request: main_models.QueryPushStatByMsgRequest,
    ) -> main_models.QueryPushStatByMsgResponse:
        runtime = RuntimeOptions()
        return await self.query_push_stat_by_msg_with_options_async(request, runtime)

    def query_tags_with_options(
        self,
        request: main_models.QueryTagsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryTagsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.client_key):
            query['ClientKey'] = request.client_key
        if not DaraCore.is_null(request.key_type):
            query['KeyType'] = request.key_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryTags',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryTagsResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_tags_with_options_async(
        self,
        request: main_models.QueryTagsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryTagsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.client_key):
            query['ClientKey'] = request.client_key
        if not DaraCore.is_null(request.key_type):
            query['KeyType'] = request.key_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryTags',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryTagsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_tags(
        self,
        request: main_models.QueryTagsRequest,
    ) -> main_models.QueryTagsResponse:
        runtime = RuntimeOptions()
        return self.query_tags_with_options(request, runtime)

    async def query_tags_async(
        self,
        request: main_models.QueryTagsRequest,
    ) -> main_models.QueryTagsResponse:
        runtime = RuntimeOptions()
        return await self.query_tags_with_options_async(request, runtime)

    def query_unique_device_stat_with_options(
        self,
        request: main_models.QueryUniqueDeviceStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUniqueDeviceStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['Granularity'] = request.granularity
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryUniqueDeviceStat',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUniqueDeviceStatResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_unique_device_stat_with_options_async(
        self,
        request: main_models.QueryUniqueDeviceStatRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryUniqueDeviceStatResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.end_time):
            query['EndTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['Granularity'] = request.granularity
        if not DaraCore.is_null(request.start_time):
            query['StartTime'] = request.start_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryUniqueDeviceStat',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryUniqueDeviceStatResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_unique_device_stat(
        self,
        request: main_models.QueryUniqueDeviceStatRequest,
    ) -> main_models.QueryUniqueDeviceStatResponse:
        runtime = RuntimeOptions()
        return self.query_unique_device_stat_with_options(request, runtime)

    async def query_unique_device_stat_async(
        self,
        request: main_models.QueryUniqueDeviceStatRequest,
    ) -> main_models.QueryUniqueDeviceStatResponse:
        runtime = RuntimeOptions()
        return await self.query_unique_device_stat_with_options_async(request, runtime)

    def remove_tag_with_options(
        self,
        request: main_models.RemoveTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveTagResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.tag_name):
            query['TagName'] = request.tag_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveTag',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveTagResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_tag_with_options_async(
        self,
        request: main_models.RemoveTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveTagResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.tag_name):
            query['TagName'] = request.tag_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveTag',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveTagResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_tag(
        self,
        request: main_models.RemoveTagRequest,
    ) -> main_models.RemoveTagResponse:
        runtime = RuntimeOptions()
        return self.remove_tag_with_options(request, runtime)

    async def remove_tag_async(
        self,
        request: main_models.RemoveTagRequest,
    ) -> main_models.RemoveTagResponse:
        runtime = RuntimeOptions()
        return await self.remove_tag_with_options_async(request, runtime)

    def unbind_tag_with_options(
        self,
        request: main_models.UnbindTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnbindTagResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.client_key):
            query['ClientKey'] = request.client_key
        if not DaraCore.is_null(request.key_type):
            query['KeyType'] = request.key_type
        if not DaraCore.is_null(request.tag_name):
            query['TagName'] = request.tag_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UnbindTag',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindTagResponse(),
            self.call_api(params, req, runtime)
        )

    async def unbind_tag_with_options_async(
        self,
        request: main_models.UnbindTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UnbindTagResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_key):
            query['AppKey'] = request.app_key
        if not DaraCore.is_null(request.client_key):
            query['ClientKey'] = request.client_key
        if not DaraCore.is_null(request.key_type):
            query['KeyType'] = request.key_type
        if not DaraCore.is_null(request.tag_name):
            query['TagName'] = request.tag_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UnbindTag',
            version = '2026-11-18',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UnbindTagResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def unbind_tag(
        self,
        request: main_models.UnbindTagRequest,
    ) -> main_models.UnbindTagResponse:
        runtime = RuntimeOptions()
        return self.unbind_tag_with_options(request, runtime)

    async def unbind_tag_async(
        self,
        request: main_models.UnbindTagRequest,
    ) -> main_models.UnbindTagResponse:
        runtime = RuntimeOptions()
        return await self.unbind_tag_with_options_async(request, runtime)
