# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_dysmsapi20180501 import models as main_models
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
        self._product_id = 'Dysmsapi'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'central'
        self._endpoint_map = {
            'ap-southeast-1': 'dysmsapi.ap-southeast-1.aliyuncs.com',
            'ap-southeast-5': 'dysmsapi.ap-southeast-5.aliyuncs.com',
            'cn-beijing': 'dysmsapi-proxy.cn-beijing.aliyuncs.com',
            'cn-hongkong': 'dysmsapi-xman.cn-hongkong.aliyuncs.com',
            'eu-central-1': 'dysmsapi.eu-central-1.aliyuncs.com',
            'us-east-1': 'dysmsapi.us-east-1.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('dysmsapi', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def batch_send_message_to_globe_with_options(
        self,
        request: main_models.BatchSendMessageToGlobeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchSendMessageToGlobeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_id):
            query['ChannelId'] = request.channel_id
        if not DaraCore.is_null(request.from_):
            query['From'] = request.from_
        if not DaraCore.is_null(request.message):
            query['Message'] = request.message
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.validity_period):
            query['ValidityPeriod'] = request.validity_period
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchSendMessageToGlobe',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchSendMessageToGlobeResponse(),
            self.call_api(params, req, runtime)
        )

    async def batch_send_message_to_globe_with_options_async(
        self,
        request: main_models.BatchSendMessageToGlobeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.BatchSendMessageToGlobeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_id):
            query['ChannelId'] = request.channel_id
        if not DaraCore.is_null(request.from_):
            query['From'] = request.from_
        if not DaraCore.is_null(request.message):
            query['Message'] = request.message
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.validity_period):
            query['ValidityPeriod'] = request.validity_period
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'BatchSendMessageToGlobe',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.BatchSendMessageToGlobeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def batch_send_message_to_globe(
        self,
        request: main_models.BatchSendMessageToGlobeRequest,
    ) -> main_models.BatchSendMessageToGlobeResponse:
        runtime = RuntimeOptions()
        return self.batch_send_message_to_globe_with_options(request, runtime)

    async def batch_send_message_to_globe_async(
        self,
        request: main_models.BatchSendMessageToGlobeRequest,
    ) -> main_models.BatchSendMessageToGlobeResponse:
        runtime = RuntimeOptions()
        return await self.batch_send_message_to_globe_with_options_async(request, runtime)

    def conversion_data_with_options(
        self,
        request: main_models.ConversionDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConversionDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.conversion_rate):
            body['ConversionRate'] = request.conversion_rate
        if not DaraCore.is_null(request.report_time):
            body['ReportTime'] = request.report_time
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConversionData',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConversionDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def conversion_data_with_options_async(
        self,
        request: main_models.ConversionDataRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ConversionDataResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.conversion_rate):
            body['ConversionRate'] = request.conversion_rate
        if not DaraCore.is_null(request.report_time):
            body['ReportTime'] = request.report_time
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ConversionData',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ConversionDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def conversion_data(
        self,
        request: main_models.ConversionDataRequest,
    ) -> main_models.ConversionDataResponse:
        runtime = RuntimeOptions()
        return self.conversion_data_with_options(request, runtime)

    async def conversion_data_async(
        self,
        request: main_models.ConversionDataRequest,
    ) -> main_models.ConversionDataResponse:
        runtime = RuntimeOptions()
        return await self.conversion_data_with_options_async(request, runtime)

    def query_message_with_options(
        self,
        request: main_models.QueryMessageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryMessageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryMessage',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryMessageResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_message_with_options_async(
        self,
        request: main_models.QueryMessageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryMessageResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryMessage',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryMessageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_message(
        self,
        request: main_models.QueryMessageRequest,
    ) -> main_models.QueryMessageResponse:
        runtime = RuntimeOptions()
        return self.query_message_with_options(request, runtime)

    async def query_message_async(
        self,
        request: main_models.QueryMessageRequest,
    ) -> main_models.QueryMessageResponse:
        runtime = RuntimeOptions()
        return await self.query_message_with_options_async(request, runtime)

    def send_message_to_globe_with_options(
        self,
        request: main_models.SendMessageToGlobeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendMessageToGlobeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_id):
            query['ChannelId'] = request.channel_id
        if not DaraCore.is_null(request.from_):
            query['From'] = request.from_
        if not DaraCore.is_null(request.message):
            query['Message'] = request.message
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.validity_period):
            query['ValidityPeriod'] = request.validity_period
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendMessageToGlobe',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendMessageToGlobeResponse(),
            self.call_api(params, req, runtime)
        )

    async def send_message_to_globe_with_options_async(
        self,
        request: main_models.SendMessageToGlobeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendMessageToGlobeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_id):
            query['ChannelId'] = request.channel_id
        if not DaraCore.is_null(request.from_):
            query['From'] = request.from_
        if not DaraCore.is_null(request.message):
            query['Message'] = request.message
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.validity_period):
            query['ValidityPeriod'] = request.validity_period
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendMessageToGlobe',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendMessageToGlobeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def send_message_to_globe(
        self,
        request: main_models.SendMessageToGlobeRequest,
    ) -> main_models.SendMessageToGlobeResponse:
        runtime = RuntimeOptions()
        return self.send_message_to_globe_with_options(request, runtime)

    async def send_message_to_globe_async(
        self,
        request: main_models.SendMessageToGlobeRequest,
    ) -> main_models.SendMessageToGlobeResponse:
        runtime = RuntimeOptions()
        return await self.send_message_to_globe_with_options_async(request, runtime)

    def send_message_with_template_with_options(
        self,
        request: main_models.SendMessageWithTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendMessageWithTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_id):
            query['ChannelId'] = request.channel_id
        if not DaraCore.is_null(request.from_):
            query['From'] = request.from_
        if not DaraCore.is_null(request.sms_up_extend_code):
            query['SmsUpExtendCode'] = request.sms_up_extend_code
        if not DaraCore.is_null(request.template_code):
            query['TemplateCode'] = request.template_code
        if not DaraCore.is_null(request.template_param):
            query['TemplateParam'] = request.template_param
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        if not DaraCore.is_null(request.validity_period):
            query['ValidityPeriod'] = request.validity_period
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendMessageWithTemplate',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendMessageWithTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def send_message_with_template_with_options_async(
        self,
        request: main_models.SendMessageWithTemplateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendMessageWithTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.channel_id):
            query['ChannelId'] = request.channel_id
        if not DaraCore.is_null(request.from_):
            query['From'] = request.from_
        if not DaraCore.is_null(request.sms_up_extend_code):
            query['SmsUpExtendCode'] = request.sms_up_extend_code
        if not DaraCore.is_null(request.template_code):
            query['TemplateCode'] = request.template_code
        if not DaraCore.is_null(request.template_param):
            query['TemplateParam'] = request.template_param
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        if not DaraCore.is_null(request.validity_period):
            query['ValidityPeriod'] = request.validity_period
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendMessageWithTemplate',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendMessageWithTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def send_message_with_template(
        self,
        request: main_models.SendMessageWithTemplateRequest,
    ) -> main_models.SendMessageWithTemplateResponse:
        runtime = RuntimeOptions()
        return self.send_message_with_template_with_options(request, runtime)

    async def send_message_with_template_async(
        self,
        request: main_models.SendMessageWithTemplateRequest,
    ) -> main_models.SendMessageWithTemplateResponse:
        runtime = RuntimeOptions()
        return await self.send_message_with_template_with_options_async(request, runtime)

    def send_rcs_message_with_options(
        self,
        tmp_req: main_models.SendRcsMessageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendRcsMessageResponse:
        tmp_req.validate()
        request = main_models.SendRcsMessageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.content):
            request.content_shrink = Utils.array_to_string_with_specified_style(tmp_req.content, 'Content', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.content_shrink):
            query['Content'] = request.content_shrink
        if not DaraCore.is_null(request.extra):
            query['Extra'] = request.extra
        if not DaraCore.is_null(request.recipient):
            query['Recipient'] = request.recipient
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendRcsMessage',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendRcsMessageResponse(),
            self.call_api(params, req, runtime)
        )

    async def send_rcs_message_with_options_async(
        self,
        tmp_req: main_models.SendRcsMessageRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendRcsMessageResponse:
        tmp_req.validate()
        request = main_models.SendRcsMessageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.content):
            request.content_shrink = Utils.array_to_string_with_specified_style(tmp_req.content, 'Content', 'json')
        query = {}
        if not DaraCore.is_null(request.agent_id):
            query['AgentId'] = request.agent_id
        if not DaraCore.is_null(request.content_shrink):
            query['Content'] = request.content_shrink
        if not DaraCore.is_null(request.extra):
            query['Extra'] = request.extra
        if not DaraCore.is_null(request.recipient):
            query['Recipient'] = request.recipient
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendRcsMessage',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendRcsMessageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def send_rcs_message(
        self,
        request: main_models.SendRcsMessageRequest,
    ) -> main_models.SendRcsMessageResponse:
        runtime = RuntimeOptions()
        return self.send_rcs_message_with_options(request, runtime)

    async def send_rcs_message_async(
        self,
        request: main_models.SendRcsMessageRequest,
    ) -> main_models.SendRcsMessageResponse:
        runtime = RuntimeOptions()
        return await self.send_rcs_message_with_options_async(request, runtime)

    def sms_conversion_with_options(
        self,
        request: main_models.SmsConversionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SmsConversionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.conversion_time):
            query['ConversionTime'] = request.conversion_time
        if not DaraCore.is_null(request.delivered):
            query['Delivered'] = request.delivered
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SmsConversion',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SmsConversionResponse(),
            self.call_api(params, req, runtime)
        )

    async def sms_conversion_with_options_async(
        self,
        request: main_models.SmsConversionRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SmsConversionResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.conversion_time):
            query['ConversionTime'] = request.conversion_time
        if not DaraCore.is_null(request.delivered):
            query['Delivered'] = request.delivered
        if not DaraCore.is_null(request.message_id):
            query['MessageId'] = request.message_id
        if not DaraCore.is_null(request.to):
            query['To'] = request.to
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SmsConversion',
            version = '2018-05-01',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SmsConversionResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def sms_conversion(
        self,
        request: main_models.SmsConversionRequest,
    ) -> main_models.SmsConversionResponse:
        runtime = RuntimeOptions()
        return self.sms_conversion_with_options(request, runtime)

    async def sms_conversion_async(
        self,
        request: main_models.SmsConversionRequest,
    ) -> main_models.SmsConversionResponse:
        runtime = RuntimeOptions()
        return await self.sms_conversion_with_options_async(request, runtime)
