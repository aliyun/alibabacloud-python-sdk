# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from alibabacloud_workorder20210510 import models as main_models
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

    def close_ticket_with_options(
        self,
        request: main_models.CloseTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CloseTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.ticket_id):
            body['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CloseTicket',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloseTicketResponse(),
            self.call_api(params, req, runtime)
        )

    async def close_ticket_with_options_async(
        self,
        request: main_models.CloseTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CloseTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.ticket_id):
            body['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CloseTicket',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CloseTicketResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def close_ticket(
        self,
        request: main_models.CloseTicketRequest,
    ) -> main_models.CloseTicketResponse:
        runtime = RuntimeOptions()
        return self.close_ticket_with_options(request, runtime)

    async def close_ticket_async(
        self,
        request: main_models.CloseTicketRequest,
    ) -> main_models.CloseTicketResponse:
        runtime = RuntimeOptions()
        return await self.close_ticket_with_options_async(request, runtime)

    def create_ticket_with_options(
        self,
        request: main_models.CreateTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.category_id):
            body['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.severity):
            body['Severity'] = request.severity
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTicket',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTicketResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_ticket_with_options_async(
        self,
        request: main_models.CreateTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.category_id):
            body['CategoryId'] = request.category_id
        if not DaraCore.is_null(request.description):
            body['Description'] = request.description
        if not DaraCore.is_null(request.severity):
            body['Severity'] = request.severity
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTicket',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTicketResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_ticket(
        self,
        request: main_models.CreateTicketRequest,
    ) -> main_models.CreateTicketResponse:
        runtime = RuntimeOptions()
        return self.create_ticket_with_options(request, runtime)

    async def create_ticket_async(
        self,
        request: main_models.CreateTicketRequest,
    ) -> main_models.CreateTicketResponse:
        runtime = RuntimeOptions()
        return await self.create_ticket_with_options_async(request, runtime)

    def get_message_tag_with_options(
        self,
        request: main_models.GetMessageTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMessageTagResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetMessageTag',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMessageTagResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_message_tag_with_options_async(
        self,
        request: main_models.GetMessageTagRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMessageTagResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'GetMessageTag',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMessageTagResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_message_tag(
        self,
        request: main_models.GetMessageTagRequest,
    ) -> main_models.GetMessageTagResponse:
        runtime = RuntimeOptions()
        return self.get_message_tag_with_options(request, runtime)

    async def get_message_tag_async(
        self,
        request: main_models.GetMessageTagRequest,
    ) -> main_models.GetMessageTagResponse:
        runtime = RuntimeOptions()
        return await self.get_message_tag_with_options_async(request, runtime)

    def list_categories_with_options(
        self,
        request: main_models.ListCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.parent_id):
            query['ParentId'] = request.parent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCategories',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCategoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_categories_with_options_async(
        self,
        request: main_models.ListCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.parent_id):
            query['ParentId'] = request.parent_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCategories',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCategoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_categories(
        self,
        request: main_models.ListCategoriesRequest,
    ) -> main_models.ListCategoriesResponse:
        runtime = RuntimeOptions()
        return self.list_categories_with_options(request, runtime)

    async def list_categories_async(
        self,
        request: main_models.ListCategoriesRequest,
    ) -> main_models.ListCategoriesResponse:
        runtime = RuntimeOptions()
        return await self.list_categories_with_options_async(request, runtime)

    def list_products_with_options(
        self,
        request: main_models.ListProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListProductsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProducts',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProductsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_products_with_options_async(
        self,
        request: main_models.ListProductsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListProductsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListProducts',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListProductsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_products(
        self,
        request: main_models.ListProductsRequest,
    ) -> main_models.ListProductsResponse:
        runtime = RuntimeOptions()
        return self.list_products_with_options(request, runtime)

    async def list_products_async(
        self,
        request: main_models.ListProductsRequest,
    ) -> main_models.ListProductsResponse:
        runtime = RuntimeOptions()
        return await self.list_products_with_options_async(request, runtime)

    def list_ticket_notes_with_options(
        self,
        request: main_models.ListTicketNotesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTicketNotesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ticket_id):
            query['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTicketNotes',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTicketNotesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_ticket_notes_with_options_async(
        self,
        request: main_models.ListTicketNotesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTicketNotesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.ticket_id):
            query['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTicketNotes',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTicketNotesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_ticket_notes(
        self,
        request: main_models.ListTicketNotesRequest,
    ) -> main_models.ListTicketNotesResponse:
        runtime = RuntimeOptions()
        return self.list_ticket_notes_with_options(request, runtime)

    async def list_ticket_notes_async(
        self,
        request: main_models.ListTicketNotesRequest,
    ) -> main_models.ListTicketNotesResponse:
        runtime = RuntimeOptions()
        return await self.list_ticket_notes_with_options_async(request, runtime)

    def list_tickets_with_options(
        self,
        request: main_models.ListTicketsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTicketsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.begin_date):
            query['BeginDate'] = request.begin_date
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status_list):
            query['StatusList'] = request.status_list
        if not DaraCore.is_null(request.ticket_id):
            query['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTickets',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTicketsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tickets_with_options_async(
        self,
        request: main_models.ListTicketsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTicketsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.begin_date):
            query['BeginDate'] = request.begin_date
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.keyword):
            query['Keyword'] = request.keyword
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status_list):
            query['StatusList'] = request.status_list
        if not DaraCore.is_null(request.ticket_id):
            query['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTickets',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTicketsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_tickets(
        self,
        request: main_models.ListTicketsRequest,
    ) -> main_models.ListTicketsResponse:
        runtime = RuntimeOptions()
        return self.list_tickets_with_options(request, runtime)

    async def list_tickets_async(
        self,
        request: main_models.ListTicketsRequest,
    ) -> main_models.ListTicketsResponse:
        runtime = RuntimeOptions()
        return await self.list_tickets_with_options_async(request, runtime)

    def reply_ticket_with_options(
        self,
        request: main_models.ReplyTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReplyTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['Content'] = request.content
        if not DaraCore.is_null(request.sec_content):
            body['SecContent'] = request.sec_content
        if not DaraCore.is_null(request.ticket_id):
            body['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReplyTicket',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReplyTicketResponse(),
            self.call_api(params, req, runtime)
        )

    async def reply_ticket_with_options_async(
        self,
        request: main_models.ReplyTicketRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ReplyTicketResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.content):
            body['Content'] = request.content
        if not DaraCore.is_null(request.sec_content):
            body['SecContent'] = request.sec_content
        if not DaraCore.is_null(request.ticket_id):
            body['TicketId'] = request.ticket_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ReplyTicket',
            version = '2021-05-10',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ReplyTicketResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reply_ticket(
        self,
        request: main_models.ReplyTicketRequest,
    ) -> main_models.ReplyTicketResponse:
        runtime = RuntimeOptions()
        return self.reply_ticket_with_options(request, runtime)

    async def reply_ticket_async(
        self,
        request: main_models.ReplyTicketRequest,
    ) -> main_models.ReplyTicketResponse:
        runtime = RuntimeOptions()
        return await self.reply_ticket_with_options_async(request, runtime)
