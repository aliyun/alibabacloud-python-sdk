# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from alibabacloud_workorder20181012 import models as main_models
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
        self._product_id = 'Workorder'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'central'
        self._endpoint_map = {
            'ap-northeast-1': 'workorder.ap-northeast-1.aliyuncs.com',
            'ap-southeast-1': 'workorder.ap-southeast-1.aliyuncs.com',
            'ap-northeast-2': 'pai-dlc.ap-northeast-2.aliyuncs.com',
            'ap-southeast-6': 'r-kvstore.ap-southeast-6.aliyuncs.com',
            'ap-southeast-7': 'clickhouse.aliyuncs.com',
            'ap-southeast-8': 'mongodb.ap-southeast-8.aliyuncs.com',
            'cn-fuzhou': 'cs.cn-fuzhou.aliyuncs.com',
            'cn-guangzhou': 'imm.cn-guangzhou.aliyuncs.com',
            'cn-heyuan': 'vpc.cn-heyuan.aliyuncs.com',
            'cn-nanjing': 'nlb.cn-nanjing.aliyuncs.com',
            'cn-wuhan-lr': 'dts.cn-wuhan-lr.aliyuncs.com',
            'cn-wulanchabu': 'paillmtrace.cn-wulanchabu.aliyuncs.com',
            'cn-zhengzhou-jva': 'mse.cn-zhengzhou-jva.aliyuncs.com',
            'cn-zhongwei': 'eflo-controller.cn-zhongwei.aliyuncs.com',
            'mq-internet-access': 'ons-share.aliyuncs.com',
            'us-southeast-1': 'oos.us-southeast-1.aliyuncs.com',
            'sa-east-1': 'acc.sa-east-1.aliyuncs.com',
            'na-south-1': 'mongodb.na-south-1.aliyuncs.com',
            'eu-west-3': 'kms.eu-west-3.aliyuncs.com',
            'eu-west-2': 'nas.eu-west-2.aliyuncs.com',
            'public': 'acm.public.aliyuncs.com',
            'me-central-1': 'mse.me-central-1.aliyuncs.com',
            'cn-wulanchabu-gic-1': 'cs.cn-wulanchabu-gic-1.aliyuncs.com',
            'cn-heyuan-acdr-1': 'ros.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('workorder', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def get_attach_temp_urlwith_options(
        self,
        request: main_models.GetAttachTempURLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAttachTempURLResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.attach_id):
            query['AttachId'] = request.attach_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAttachTempURL',
            version = '2018-10-12',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAttachTempURLResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_attach_temp_urlwith_options_async(
        self,
        request: main_models.GetAttachTempURLRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAttachTempURLResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.attach_id):
            query['AttachId'] = request.attach_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAttachTempURL',
            version = '2018-10-12',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAttachTempURLResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_attach_temp_url(
        self,
        request: main_models.GetAttachTempURLRequest,
    ) -> main_models.GetAttachTempURLResponse:
        runtime = RuntimeOptions()
        return self.get_attach_temp_urlwith_options(request, runtime)

    async def get_attach_temp_url_async(
        self,
        request: main_models.GetAttachTempURLRequest,
    ) -> main_models.GetAttachTempURLResponse:
        runtime = RuntimeOptions()
        return await self.get_attach_temp_urlwith_options_async(request, runtime)
