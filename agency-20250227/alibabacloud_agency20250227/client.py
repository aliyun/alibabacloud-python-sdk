# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_agency20250227 import models as main_models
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
        self._product_id = 'Agency'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'ap-northeast-1': 'agency.aliyuncs.com',
            'ap-northeast-2-pop': 'agency.aliyuncs.com',
            'ap-south-1': 'agency.aliyuncs.com',
            'ap-southeast-2': 'agency.aliyuncs.com',
            'ap-southeast-3': 'agency.aliyuncs.com',
            'ap-southeast-5': 'agency.aliyuncs.com',
            'cn-beijing': 'agency.aliyuncs.com',
            'cn-beijing-finance-1': 'agency.aliyuncs.com',
            'cn-beijing-finance-pop': 'agency.aliyuncs.com',
            'cn-beijing-gov-1': 'agency.aliyuncs.com',
            'cn-beijing-nu16-b01': 'agency.aliyuncs.com',
            'cn-chengdu': 'agency.aliyuncs.com',
            'cn-edge-1': 'agency.aliyuncs.com',
            'cn-fujian': 'agency.aliyuncs.com',
            'cn-haidian-cm12-c01': 'agency.aliyuncs.com',
            'cn-hangzhou': 'agency.aliyuncs.com',
            'cn-hangzhou-bj-b01': 'agency.aliyuncs.com',
            'cn-hangzhou-finance': 'agency.aliyuncs.com',
            'cn-hangzhou-internal-prod-1': 'agency.aliyuncs.com',
            'cn-hangzhou-internal-test-1': 'agency.aliyuncs.com',
            'cn-hangzhou-internal-test-2': 'agency.aliyuncs.com',
            'cn-hangzhou-internal-test-3': 'agency.aliyuncs.com',
            'cn-hangzhou-test-306': 'agency.aliyuncs.com',
            'cn-hongkong': 'agency.aliyuncs.com',
            'cn-hongkong-finance-pop': 'agency.aliyuncs.com',
            'cn-huhehaote': 'agency.aliyuncs.com',
            'cn-huhehaote-nebula-1': 'agency.aliyuncs.com',
            'cn-north-2-gov-1': 'agency.aliyuncs.com',
            'cn-qingdao': 'agency.aliyuncs.com',
            'cn-qingdao-nebula': 'agency.aliyuncs.com',
            'cn-shanghai': 'agency.aliyuncs.com',
            'cn-shanghai-et15-b01': 'agency.aliyuncs.com',
            'cn-shanghai-et2-b01': 'agency.aliyuncs.com',
            'cn-shanghai-finance-1': 'agency.aliyuncs.com',
            'cn-shanghai-inner': 'agency.aliyuncs.com',
            'cn-shanghai-internal-test-1': 'agency.aliyuncs.com',
            'cn-shenzhen': 'agency.aliyuncs.com',
            'cn-shenzhen-finance-1': 'agency.aliyuncs.com',
            'cn-shenzhen-inner': 'agency.aliyuncs.com',
            'cn-shenzhen-st4-d01': 'agency.aliyuncs.com',
            'cn-shenzhen-su18-b01': 'agency.aliyuncs.com',
            'cn-wuhan': 'agency.aliyuncs.com',
            'cn-wulanchabu': 'agency.aliyuncs.com',
            'cn-yushanfang': 'agency.aliyuncs.com',
            'cn-zhangbei': 'agency.aliyuncs.com',
            'cn-zhangbei-na61-b01': 'agency.aliyuncs.com',
            'cn-zhangjiakou': 'agency.aliyuncs.com',
            'cn-zhangjiakou-na62-a01': 'agency.aliyuncs.com',
            'cn-zhengzhou-nebula-1': 'agency.aliyuncs.com',
            'eu-central-1': 'agency.aliyuncs.com',
            'eu-west-1': 'agency.aliyuncs.com',
            'eu-west-1-oxs': 'agency.aliyuncs.com',
            'me-east-1': 'agency.aliyuncs.com',
            'rus-west-1-pop': 'agency.aliyuncs.com',
            'us-east-1': 'agency.aliyuncs.com',
            'us-west-1': 'agency.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('agency', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def customer_note_create_with_options(
        self,
        request: main_models.CustomerNoteCreateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteCreateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_information):
            body['ContactInformation'] = request.contact_information
        if not DaraCore.is_null(request.contact_name):
            body['ContactName'] = request.contact_name
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.customer_uid):
            body['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.note_content):
            body['NoteContent'] = request.note_content
        if not DaraCore.is_null(request.touch_date):
            body['TouchDate'] = request.touch_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteCreate',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteCreateResponse(),
            self.call_api(params, req, runtime)
        )

    async def customer_note_create_with_options_async(
        self,
        request: main_models.CustomerNoteCreateRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteCreateResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_information):
            body['ContactInformation'] = request.contact_information
        if not DaraCore.is_null(request.contact_name):
            body['ContactName'] = request.contact_name
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.customer_uid):
            body['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.note_content):
            body['NoteContent'] = request.note_content
        if not DaraCore.is_null(request.touch_date):
            body['TouchDate'] = request.touch_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteCreate',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteCreateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def customer_note_create(
        self,
        request: main_models.CustomerNoteCreateRequest,
    ) -> main_models.CustomerNoteCreateResponse:
        runtime = RuntimeOptions()
        return self.customer_note_create_with_options(request, runtime)

    async def customer_note_create_async(
        self,
        request: main_models.CustomerNoteCreateRequest,
    ) -> main_models.CustomerNoteCreateResponse:
        runtime = RuntimeOptions()
        return await self.customer_note_create_with_options_async(request, runtime)

    def customer_note_edit_with_options(
        self,
        request: main_models.CustomerNoteEditRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteEditResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_information):
            body['ContactInformation'] = request.contact_information
        if not DaraCore.is_null(request.contact_name):
            body['ContactName'] = request.contact_name
        if not DaraCore.is_null(request.note_content):
            body['NoteContent'] = request.note_content
        if not DaraCore.is_null(request.note_id):
            body['NoteId'] = request.note_id
        if not DaraCore.is_null(request.touch_date):
            body['TouchDate'] = request.touch_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteEdit',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteEditResponse(),
            self.call_api(params, req, runtime)
        )

    async def customer_note_edit_with_options_async(
        self,
        request: main_models.CustomerNoteEditRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteEditResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.contact_information):
            body['ContactInformation'] = request.contact_information
        if not DaraCore.is_null(request.contact_name):
            body['ContactName'] = request.contact_name
        if not DaraCore.is_null(request.note_content):
            body['NoteContent'] = request.note_content
        if not DaraCore.is_null(request.note_id):
            body['NoteId'] = request.note_id
        if not DaraCore.is_null(request.touch_date):
            body['TouchDate'] = request.touch_date
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteEdit',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteEditResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def customer_note_edit(
        self,
        request: main_models.CustomerNoteEditRequest,
    ) -> main_models.CustomerNoteEditResponse:
        runtime = RuntimeOptions()
        return self.customer_note_edit_with_options(request, runtime)

    async def customer_note_edit_async(
        self,
        request: main_models.CustomerNoteEditRequest,
    ) -> main_models.CustomerNoteEditResponse:
        runtime = RuntimeOptions()
        return await self.customer_note_edit_with_options_async(request, runtime)

    def customer_note_list_with_options(
        self,
        request: main_models.CustomerNoteListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.customer_uid):
            body['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.page_num):
            body['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteListResponse(),
            self.call_api(params, req, runtime)
        )

    async def customer_note_list_with_options_async(
        self,
        request: main_models.CustomerNoteListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.customer_uid):
            body['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.page_num):
            body['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def customer_note_list(
        self,
        request: main_models.CustomerNoteListRequest,
    ) -> main_models.CustomerNoteListResponse:
        runtime = RuntimeOptions()
        return self.customer_note_list_with_options(request, runtime)

    async def customer_note_list_async(
        self,
        request: main_models.CustomerNoteListRequest,
    ) -> main_models.CustomerNoteListResponse:
        runtime = RuntimeOptions()
        return await self.customer_note_list_with_options_async(request, runtime)

    def customer_note_list_detail_with_options(
        self,
        request: main_models.CustomerNoteListDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteListDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.note_id):
            body['NoteId'] = request.note_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteListDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteListDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def customer_note_list_detail_with_options_async(
        self,
        request: main_models.CustomerNoteListDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CustomerNoteListDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.note_id):
            body['NoteId'] = request.note_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CustomerNoteListDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CustomerNoteListDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def customer_note_list_detail(
        self,
        request: main_models.CustomerNoteListDetailRequest,
    ) -> main_models.CustomerNoteListDetailResponse:
        runtime = RuntimeOptions()
        return self.customer_note_list_detail_with_options(request, runtime)

    async def customer_note_list_detail_async(
        self,
        request: main_models.CustomerNoteListDetailRequest,
    ) -> main_models.CustomerNoteListDetailResponse:
        runtime = RuntimeOptions()
        return await self.customer_note_list_detail_with_options_async(request, runtime)

    def get_bill_detail_file_list_with_options(
        self,
        request: main_models.GetBillDetailFileListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBillDetailFileListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bill_month):
            query['BillMonth'] = request.bill_month
        if not DaraCore.is_null(request.oss_access_key_id):
            query['OssAccessKeyId'] = request.oss_access_key_id
        if not DaraCore.is_null(request.oss_access_key_secret):
            query['OssAccessKeySecret'] = request.oss_access_key_secret
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.oss_region):
            query['OssRegion'] = request.oss_region
        if not DaraCore.is_null(request.oss_security_token):
            query['OssSecurityToken'] = request.oss_security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBillDetailFileList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBillDetailFileListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_bill_detail_file_list_with_options_async(
        self,
        request: main_models.GetBillDetailFileListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetBillDetailFileListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bill_month):
            query['BillMonth'] = request.bill_month
        if not DaraCore.is_null(request.oss_access_key_id):
            query['OssAccessKeyId'] = request.oss_access_key_id
        if not DaraCore.is_null(request.oss_access_key_secret):
            query['OssAccessKeySecret'] = request.oss_access_key_secret
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.oss_region):
            query['OssRegion'] = request.oss_region
        if not DaraCore.is_null(request.oss_security_token):
            query['OssSecurityToken'] = request.oss_security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetBillDetailFileList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetBillDetailFileListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_bill_detail_file_list(
        self,
        request: main_models.GetBillDetailFileListRequest,
    ) -> main_models.GetBillDetailFileListResponse:
        runtime = RuntimeOptions()
        return self.get_bill_detail_file_list_with_options(request, runtime)

    async def get_bill_detail_file_list_async(
        self,
        request: main_models.GetBillDetailFileListRequest,
    ) -> main_models.GetBillDetailFileListResponse:
        runtime = RuntimeOptions()
        return await self.get_bill_detail_file_list_with_options_async(request, runtime)

    def get_commission_detail_file_list_with_options(
        self,
        request: main_models.GetCommissionDetailFileListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCommissionDetailFileListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bill_month):
            query['BillMonth'] = request.bill_month
        if not DaraCore.is_null(request.oss_access_key_id):
            query['OssAccessKeyId'] = request.oss_access_key_id
        if not DaraCore.is_null(request.oss_access_key_secret):
            query['OssAccessKeySecret'] = request.oss_access_key_secret
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.oss_region):
            query['OssRegion'] = request.oss_region
        if not DaraCore.is_null(request.oss_security_token):
            query['OssSecurityToken'] = request.oss_security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCommissionDetailFileList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCommissionDetailFileListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_commission_detail_file_list_with_options_async(
        self,
        request: main_models.GetCommissionDetailFileListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCommissionDetailFileListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bill_month):
            query['BillMonth'] = request.bill_month
        if not DaraCore.is_null(request.oss_access_key_id):
            query['OssAccessKeyId'] = request.oss_access_key_id
        if not DaraCore.is_null(request.oss_access_key_secret):
            query['OssAccessKeySecret'] = request.oss_access_key_secret
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.oss_region):
            query['OssRegion'] = request.oss_region
        if not DaraCore.is_null(request.oss_security_token):
            query['OssSecurityToken'] = request.oss_security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCommissionDetailFileList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCommissionDetailFileListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_commission_detail_file_list(
        self,
        request: main_models.GetCommissionDetailFileListRequest,
    ) -> main_models.GetCommissionDetailFileListResponse:
        runtime = RuntimeOptions()
        return self.get_commission_detail_file_list_with_options(request, runtime)

    async def get_commission_detail_file_list_async(
        self,
        request: main_models.GetCommissionDetailFileListRequest,
    ) -> main_models.GetCommissionDetailFileListResponse:
        runtime = RuntimeOptions()
        return await self.get_commission_detail_file_list_with_options_async(request, runtime)

    def get_customer_basic_detail_with_options(
        self,
        request: main_models.GetCustomerBasicDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerBasicDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerBasicDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerBasicDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_customer_basic_detail_with_options_async(
        self,
        request: main_models.GetCustomerBasicDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerBasicDetailResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerBasicDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerBasicDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_customer_basic_detail(
        self,
        request: main_models.GetCustomerBasicDetailRequest,
    ) -> main_models.GetCustomerBasicDetailResponse:
        runtime = RuntimeOptions()
        return self.get_customer_basic_detail_with_options(request, runtime)

    async def get_customer_basic_detail_async(
        self,
        request: main_models.GetCustomerBasicDetailRequest,
    ) -> main_models.GetCustomerBasicDetailResponse:
        runtime = RuntimeOptions()
        return await self.get_customer_basic_detail_with_options_async(request, runtime)

    def get_customer_invitation_list_with_options(
        self,
        request: main_models.GetCustomerInvitationListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerInvitationListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.record_id):
            query['RecordId'] = request.record_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerInvitationList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerInvitationListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_customer_invitation_list_with_options_async(
        self,
        request: main_models.GetCustomerInvitationListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerInvitationListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.record_id):
            query['RecordId'] = request.record_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerInvitationList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerInvitationListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_customer_invitation_list(
        self,
        request: main_models.GetCustomerInvitationListRequest,
    ) -> main_models.GetCustomerInvitationListResponse:
        runtime = RuntimeOptions()
        return self.get_customer_invitation_list_with_options(request, runtime)

    async def get_customer_invitation_list_async(
        self,
        request: main_models.GetCustomerInvitationListRequest,
    ) -> main_models.GetCustomerInvitationListResponse:
        runtime = RuntimeOptions()
        return await self.get_customer_invitation_list_with_options_async(request, runtime)

    def get_customer_list_with_options(
        self,
        tmp_req: main_models.GetCustomerListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerListResponse:
        tmp_req.validate()
        request = main_models.GetCustomerListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.global_consumption_tag):
            request.global_consumption_tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.global_consumption_tag, 'GlobalConsumptionTag', 'json')
        if not DaraCore.is_null(tmp_req.maas_consumption_tag):
            request.maas_consumption_tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.maas_consumption_tag, 'MaasConsumptionTag', 'json')
        query = {}
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.cash_balance_max):
            query['CashBalanceMax'] = request.cash_balance_max
        if not DaraCore.is_null(request.cash_balance_min):
            query['CashBalanceMin'] = request.cash_balance_min
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_classification):
            query['CustomerClassification'] = request.customer_classification
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        if not DaraCore.is_null(request.customer_rebate_type):
            query['CustomerRebateType'] = request.customer_rebate_type
        if not DaraCore.is_null(request.global_consumption_tag_shrink):
            query['GlobalConsumptionTag'] = request.global_consumption_tag_shrink
        if not DaraCore.is_null(request.is_new_customer):
            query['IsNewCustomer'] = request.is_new_customer
        if not DaraCore.is_null(request.maas_consumption_tag_shrink):
            query['MaasConsumptionTag'] = request.maas_consumption_tag_shrink
        if not DaraCore.is_null(request.maas_library_type):
            query['MaasLibraryType'] = request.maas_library_type
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.payment_notification_status):
            query['PaymentNotificationStatus'] = request.payment_notification_status
        if not DaraCore.is_null(request.pending_invoice_amount_max):
            query['PendingInvoiceAmountMax'] = request.pending_invoice_amount_max
        if not DaraCore.is_null(request.pending_invoice_amount_min):
            query['PendingInvoiceAmountMin'] = request.pending_invoice_amount_min
        if not DaraCore.is_null(request.plan_release_date_end):
            query['PlanReleaseDateEnd'] = request.plan_release_date_end
        if not DaraCore.is_null(request.plan_release_date_start):
            query['PlanReleaseDateStart'] = request.plan_release_date_start
        if not DaraCore.is_null(request.plan_release_reason):
            query['PlanReleaseReason'] = request.plan_release_reason
        if not DaraCore.is_null(request.real_name):
            query['RealName'] = request.real_name
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_customer_list_with_options_async(
        self,
        tmp_req: main_models.GetCustomerListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerListResponse:
        tmp_req.validate()
        request = main_models.GetCustomerListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.global_consumption_tag):
            request.global_consumption_tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.global_consumption_tag, 'GlobalConsumptionTag', 'json')
        if not DaraCore.is_null(tmp_req.maas_consumption_tag):
            request.maas_consumption_tag_shrink = Utils.array_to_string_with_specified_style(tmp_req.maas_consumption_tag, 'MaasConsumptionTag', 'json')
        query = {}
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.cash_balance_max):
            query['CashBalanceMax'] = request.cash_balance_max
        if not DaraCore.is_null(request.cash_balance_min):
            query['CashBalanceMin'] = request.cash_balance_min
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_classification):
            query['CustomerClassification'] = request.customer_classification
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        if not DaraCore.is_null(request.customer_rebate_type):
            query['CustomerRebateType'] = request.customer_rebate_type
        if not DaraCore.is_null(request.global_consumption_tag_shrink):
            query['GlobalConsumptionTag'] = request.global_consumption_tag_shrink
        if not DaraCore.is_null(request.is_new_customer):
            query['IsNewCustomer'] = request.is_new_customer
        if not DaraCore.is_null(request.maas_consumption_tag_shrink):
            query['MaasConsumptionTag'] = request.maas_consumption_tag_shrink
        if not DaraCore.is_null(request.maas_library_type):
            query['MaasLibraryType'] = request.maas_library_type
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.payment_notification_status):
            query['PaymentNotificationStatus'] = request.payment_notification_status
        if not DaraCore.is_null(request.pending_invoice_amount_max):
            query['PendingInvoiceAmountMax'] = request.pending_invoice_amount_max
        if not DaraCore.is_null(request.pending_invoice_amount_min):
            query['PendingInvoiceAmountMin'] = request.pending_invoice_amount_min
        if not DaraCore.is_null(request.plan_release_date_end):
            query['PlanReleaseDateEnd'] = request.plan_release_date_end
        if not DaraCore.is_null(request.plan_release_date_start):
            query['PlanReleaseDateStart'] = request.plan_release_date_start
        if not DaraCore.is_null(request.plan_release_reason):
            query['PlanReleaseReason'] = request.plan_release_reason
        if not DaraCore.is_null(request.real_name):
            query['RealName'] = request.real_name
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_customer_list(
        self,
        request: main_models.GetCustomerListRequest,
    ) -> main_models.GetCustomerListResponse:
        runtime = RuntimeOptions()
        return self.get_customer_list_with_options(request, runtime)

    async def get_customer_list_async(
        self,
        request: main_models.GetCustomerListRequest,
    ) -> main_models.GetCustomerListResponse:
        runtime = RuntimeOptions()
        return await self.get_customer_list_with_options_async(request, runtime)

    def get_customer_order_list_with_options(
        self,
        tmp_req: main_models.GetCustomerOrderListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerOrderListResponse:
        tmp_req.validate()
        request = main_models.GetCustomerOrderListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.order_type_list):
            request.order_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.order_type_list, 'OrderTypeList', 'json')
        query = {}
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_uid):
            query['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.order_create_after):
            query['OrderCreateAfter'] = request.order_create_after
        if not DaraCore.is_null(request.order_create_before):
            query['OrderCreateBefore'] = request.order_create_before
        if not DaraCore.is_null(request.order_id):
            query['OrderId'] = request.order_id
        if not DaraCore.is_null(request.order_pay_after):
            query['OrderPayAfter'] = request.order_pay_after
        if not DaraCore.is_null(request.order_pay_before):
            query['OrderPayBefore'] = request.order_pay_before
        if not DaraCore.is_null(request.order_status):
            query['OrderStatus'] = request.order_status
        if not DaraCore.is_null(request.order_type_list_shrink):
            query['OrderTypeList'] = request.order_type_list_shrink
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.pay_amount_after):
            query['PayAmountAfter'] = request.pay_amount_after
        if not DaraCore.is_null(request.pay_amount_before):
            query['PayAmountBefore'] = request.pay_amount_before
        if not DaraCore.is_null(request.pay_type):
            query['PayType'] = request.pay_type
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.product_name):
            query['ProductName'] = request.product_name
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.ram_account_for_customer_manager):
            query['RamAccountForCustomerManager'] = request.ram_account_for_customer_manager
        if not DaraCore.is_null(request.rebate_type):
            query['RebateType'] = request.rebate_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerOrderList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerOrderListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_customer_order_list_with_options_async(
        self,
        tmp_req: main_models.GetCustomerOrderListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerOrderListResponse:
        tmp_req.validate()
        request = main_models.GetCustomerOrderListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.order_type_list):
            request.order_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.order_type_list, 'OrderTypeList', 'json')
        query = {}
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_uid):
            query['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.order_create_after):
            query['OrderCreateAfter'] = request.order_create_after
        if not DaraCore.is_null(request.order_create_before):
            query['OrderCreateBefore'] = request.order_create_before
        if not DaraCore.is_null(request.order_id):
            query['OrderId'] = request.order_id
        if not DaraCore.is_null(request.order_pay_after):
            query['OrderPayAfter'] = request.order_pay_after
        if not DaraCore.is_null(request.order_pay_before):
            query['OrderPayBefore'] = request.order_pay_before
        if not DaraCore.is_null(request.order_status):
            query['OrderStatus'] = request.order_status
        if not DaraCore.is_null(request.order_type_list_shrink):
            query['OrderTypeList'] = request.order_type_list_shrink
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.pay_amount_after):
            query['PayAmountAfter'] = request.pay_amount_after
        if not DaraCore.is_null(request.pay_amount_before):
            query['PayAmountBefore'] = request.pay_amount_before
        if not DaraCore.is_null(request.pay_type):
            query['PayType'] = request.pay_type
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.product_name):
            query['ProductName'] = request.product_name
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.ram_account_for_customer_manager):
            query['RamAccountForCustomerManager'] = request.ram_account_for_customer_manager
        if not DaraCore.is_null(request.rebate_type):
            query['RebateType'] = request.rebate_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerOrderList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerOrderListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_customer_order_list(
        self,
        request: main_models.GetCustomerOrderListRequest,
    ) -> main_models.GetCustomerOrderListResponse:
        runtime = RuntimeOptions()
        return self.get_customer_order_list_with_options(request, runtime)

    async def get_customer_order_list_async(
        self,
        request: main_models.GetCustomerOrderListRequest,
    ) -> main_models.GetCustomerOrderListResponse:
        runtime = RuntimeOptions()
        return await self.get_customer_order_list_with_options_async(request, runtime)

    def get_customer_report_list_with_options(
        self,
        request: main_models.GetCustomerReportListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerReportListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.apply_type):
            query['ApplyType'] = request.apply_type
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.report_invalid_time_end):
            query['ReportInvalidTimeEnd'] = request.report_invalid_time_end
        if not DaraCore.is_null(request.report_invalid_time_start):
            query['ReportInvalidTimeStart'] = request.report_invalid_time_start
        if not DaraCore.is_null(request.report_name):
            query['ReportName'] = request.report_name
        if not DaraCore.is_null(request.report_status):
            query['ReportStatus'] = request.report_status
        if not DaraCore.is_null(request.report_time_end):
            query['ReportTimeEnd'] = request.report_time_end
        if not DaraCore.is_null(request.report_time_start):
            query['ReportTimeStart'] = request.report_time_start
        if not DaraCore.is_null(request.scene_type):
            query['SceneType'] = request.scene_type
        if not DaraCore.is_null(request.submitted_by_account):
            query['SubmittedByAccount'] = request.submitted_by_account
        if not DaraCore.is_null(request.submitted_by_name):
            query['SubmittedByName'] = request.submitted_by_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerReportList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerReportListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_customer_report_list_with_options_async(
        self,
        request: main_models.GetCustomerReportListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomerReportListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.apply_type):
            query['ApplyType'] = request.apply_type
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.report_invalid_time_end):
            query['ReportInvalidTimeEnd'] = request.report_invalid_time_end
        if not DaraCore.is_null(request.report_invalid_time_start):
            query['ReportInvalidTimeStart'] = request.report_invalid_time_start
        if not DaraCore.is_null(request.report_name):
            query['ReportName'] = request.report_name
        if not DaraCore.is_null(request.report_status):
            query['ReportStatus'] = request.report_status
        if not DaraCore.is_null(request.report_time_end):
            query['ReportTimeEnd'] = request.report_time_end
        if not DaraCore.is_null(request.report_time_start):
            query['ReportTimeStart'] = request.report_time_start
        if not DaraCore.is_null(request.scene_type):
            query['SceneType'] = request.scene_type
        if not DaraCore.is_null(request.submitted_by_account):
            query['SubmittedByAccount'] = request.submitted_by_account
        if not DaraCore.is_null(request.submitted_by_name):
            query['SubmittedByName'] = request.submitted_by_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetCustomerReportList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomerReportListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_customer_report_list(
        self,
        request: main_models.GetCustomerReportListRequest,
    ) -> main_models.GetCustomerReportListResponse:
        runtime = RuntimeOptions()
        return self.get_customer_report_list_with_options(request, runtime)

    async def get_customer_report_list_async(
        self,
        request: main_models.GetCustomerReportListRequest,
    ) -> main_models.GetCustomerReportListResponse:
        runtime = RuntimeOptions()
        return await self.get_customer_report_list_with_options_async(request, runtime)

    def get_intl_commission_detail_file_list_with_options(
        self,
        request: main_models.GetIntlCommissionDetailFileListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetIntlCommissionDetailFileListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bill_month):
            query['BillMonth'] = request.bill_month
        if not DaraCore.is_null(request.oss_access_key_id):
            query['OssAccessKeyId'] = request.oss_access_key_id
        if not DaraCore.is_null(request.oss_access_key_secret):
            query['OssAccessKeySecret'] = request.oss_access_key_secret
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.oss_region):
            query['OssRegion'] = request.oss_region
        if not DaraCore.is_null(request.oss_security_token):
            query['OssSecurityToken'] = request.oss_security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIntlCommissionDetailFileList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIntlCommissionDetailFileListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_intl_commission_detail_file_list_with_options_async(
        self,
        request: main_models.GetIntlCommissionDetailFileListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetIntlCommissionDetailFileListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bill_month):
            query['BillMonth'] = request.bill_month
        if not DaraCore.is_null(request.oss_access_key_id):
            query['OssAccessKeyId'] = request.oss_access_key_id
        if not DaraCore.is_null(request.oss_access_key_secret):
            query['OssAccessKeySecret'] = request.oss_access_key_secret
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.oss_region):
            query['OssRegion'] = request.oss_region
        if not DaraCore.is_null(request.oss_security_token):
            query['OssSecurityToken'] = request.oss_security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetIntlCommissionDetailFileList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetIntlCommissionDetailFileListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_intl_commission_detail_file_list(
        self,
        request: main_models.GetIntlCommissionDetailFileListRequest,
    ) -> main_models.GetIntlCommissionDetailFileListResponse:
        runtime = RuntimeOptions()
        return self.get_intl_commission_detail_file_list_with_options(request, runtime)

    async def get_intl_commission_detail_file_list_async(
        self,
        request: main_models.GetIntlCommissionDetailFileListRequest,
    ) -> main_models.GetIntlCommissionDetailFileListResponse:
        runtime = RuntimeOptions()
        return await self.get_intl_commission_detail_file_list_with_options_async(request, runtime)

    def get_released_customer_list_with_options(
        self,
        request: main_models.GetReleasedCustomerListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetReleasedCustomerListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.actual_release_date_end):
            query['ActualReleaseDateEnd'] = request.actual_release_date_end
        if not DaraCore.is_null(request.actual_release_date_start):
            query['ActualReleaseDateStart'] = request.actual_release_date_start
        if not DaraCore.is_null(request.actual_release_reason):
            query['ActualReleaseReason'] = request.actual_release_reason
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.cash_balance_max):
            query['CashBalanceMax'] = request.cash_balance_max
        if not DaraCore.is_null(request.cash_balance_min):
            query['CashBalanceMin'] = request.cash_balance_min
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_classification):
            query['CustomerClassification'] = request.customer_classification
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        if not DaraCore.is_null(request.customer_rebate_type):
            query['CustomerRebateType'] = request.customer_rebate_type
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.payment_notification_status):
            query['PaymentNotificationStatus'] = request.payment_notification_status
        if not DaraCore.is_null(request.pending_invoice_amount_max):
            query['PendingInvoiceAmountMax'] = request.pending_invoice_amount_max
        if not DaraCore.is_null(request.pending_invoice_amount_min):
            query['PendingInvoiceAmountMin'] = request.pending_invoice_amount_min
        if not DaraCore.is_null(request.real_name):
            query['RealName'] = request.real_name
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetReleasedCustomerList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetReleasedCustomerListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_released_customer_list_with_options_async(
        self,
        request: main_models.GetReleasedCustomerListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetReleasedCustomerListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.actual_release_date_end):
            query['ActualReleaseDateEnd'] = request.actual_release_date_end
        if not DaraCore.is_null(request.actual_release_date_start):
            query['ActualReleaseDateStart'] = request.actual_release_date_start
        if not DaraCore.is_null(request.actual_release_reason):
            query['ActualReleaseReason'] = request.actual_release_reason
        if not DaraCore.is_null(request.business_relation_type):
            query['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.cash_balance_max):
            query['CashBalanceMax'] = request.cash_balance_max
        if not DaraCore.is_null(request.cash_balance_min):
            query['CashBalanceMin'] = request.cash_balance_min
        if not DaraCore.is_null(request.customer_account):
            query['CustomerAccount'] = request.customer_account
        if not DaraCore.is_null(request.customer_classification):
            query['CustomerClassification'] = request.customer_classification
        if not DaraCore.is_null(request.customer_pk):
            query['CustomerPk'] = request.customer_pk
        if not DaraCore.is_null(request.customer_rebate_type):
            query['CustomerRebateType'] = request.customer_rebate_type
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.payment_notification_status):
            query['PaymentNotificationStatus'] = request.payment_notification_status
        if not DaraCore.is_null(request.pending_invoice_amount_max):
            query['PendingInvoiceAmountMax'] = request.pending_invoice_amount_max
        if not DaraCore.is_null(request.pending_invoice_amount_min):
            query['PendingInvoiceAmountMin'] = request.pending_invoice_amount_min
        if not DaraCore.is_null(request.real_name):
            query['RealName'] = request.real_name
        if not DaraCore.is_null(request.report_type):
            query['ReportType'] = request.report_type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetReleasedCustomerList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetReleasedCustomerListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_released_customer_list(
        self,
        request: main_models.GetReleasedCustomerListRequest,
    ) -> main_models.GetReleasedCustomerListResponse:
        runtime = RuntimeOptions()
        return self.get_released_customer_list_with_options(request, runtime)

    async def get_released_customer_list_async(
        self,
        request: main_models.GetReleasedCustomerListRequest,
    ) -> main_models.GetReleasedCustomerListResponse:
        runtime = RuntimeOptions()
        return await self.get_released_customer_list_with_options_async(request, runtime)

    def get_renewal_rate_list_with_options(
        self,
        request: main_models.GetRenewalRateListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRenewalRateListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.fiscal_year_and_quarter):
            query['FiscalYearAndQuarter'] = request.fiscal_year_and_quarter
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRenewalRateList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRenewalRateListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_renewal_rate_list_with_options_async(
        self,
        request: main_models.GetRenewalRateListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetRenewalRateListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.fiscal_year_and_quarter):
            query['FiscalYearAndQuarter'] = request.fiscal_year_and_quarter
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetRenewalRateList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetRenewalRateListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_renewal_rate_list(
        self,
        request: main_models.GetRenewalRateListRequest,
    ) -> main_models.GetRenewalRateListResponse:
        runtime = RuntimeOptions()
        return self.get_renewal_rate_list_with_options(request, runtime)

    async def get_renewal_rate_list_async(
        self,
        request: main_models.GetRenewalRateListRequest,
    ) -> main_models.GetRenewalRateListResponse:
        runtime = RuntimeOptions()
        return await self.get_renewal_rate_list_with_options_async(request, runtime)

    def get_sub_partner_list_with_options(
        self,
        request: main_models.GetSubPartnerListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSubPartnerListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sub_partner_company_name):
            query['SubPartnerCompanyName'] = request.sub_partner_company_name
        if not DaraCore.is_null(request.sub_partner_pid):
            query['SubPartnerPid'] = request.sub_partner_pid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubPartnerList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubPartnerListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_sub_partner_list_with_options_async(
        self,
        request: main_models.GetSubPartnerListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSubPartnerListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.sub_partner_company_name):
            query['SubPartnerCompanyName'] = request.sub_partner_company_name
        if not DaraCore.is_null(request.sub_partner_pid):
            query['SubPartnerPid'] = request.sub_partner_pid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubPartnerList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubPartnerListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_sub_partner_list(
        self,
        request: main_models.GetSubPartnerListRequest,
    ) -> main_models.GetSubPartnerListResponse:
        runtime = RuntimeOptions()
        return self.get_sub_partner_list_with_options(request, runtime)

    async def get_sub_partner_list_async(
        self,
        request: main_models.GetSubPartnerListRequest,
    ) -> main_models.GetSubPartnerListResponse:
        runtime = RuntimeOptions()
        return await self.get_sub_partner_list_with_options_async(request, runtime)

    def get_sub_partner_order_list_with_options(
        self,
        tmp_req: main_models.GetSubPartnerOrderListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSubPartnerOrderListResponse:
        tmp_req.validate()
        request = main_models.GetSubPartnerOrderListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.order_type_list):
            request.order_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.order_type_list, 'OrderTypeList', 'json')
        query = {}
        if not DaraCore.is_null(request.order_create_after):
            query['OrderCreateAfter'] = request.order_create_after
        if not DaraCore.is_null(request.order_create_before):
            query['OrderCreateBefore'] = request.order_create_before
        if not DaraCore.is_null(request.order_id):
            query['OrderId'] = request.order_id
        if not DaraCore.is_null(request.order_pay_after):
            query['OrderPayAfter'] = request.order_pay_after
        if not DaraCore.is_null(request.order_pay_before):
            query['OrderPayBefore'] = request.order_pay_before
        if not DaraCore.is_null(request.order_status):
            query['OrderStatus'] = request.order_status
        if not DaraCore.is_null(request.order_type_list_shrink):
            query['OrderTypeList'] = request.order_type_list_shrink
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.pay_amount_after):
            query['PayAmountAfter'] = request.pay_amount_after
        if not DaraCore.is_null(request.pay_amount_before):
            query['PayAmountBefore'] = request.pay_amount_before
        if not DaraCore.is_null(request.pay_type):
            query['PayType'] = request.pay_type
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.product_name):
            query['ProductName'] = request.product_name
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.sub_partner_name):
            query['SubPartnerName'] = request.sub_partner_name
        if not DaraCore.is_null(request.sub_partner_uid):
            query['SubPartnerUid'] = request.sub_partner_uid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubPartnerOrderList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubPartnerOrderListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_sub_partner_order_list_with_options_async(
        self,
        tmp_req: main_models.GetSubPartnerOrderListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSubPartnerOrderListResponse:
        tmp_req.validate()
        request = main_models.GetSubPartnerOrderListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.order_type_list):
            request.order_type_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.order_type_list, 'OrderTypeList', 'json')
        query = {}
        if not DaraCore.is_null(request.order_create_after):
            query['OrderCreateAfter'] = request.order_create_after
        if not DaraCore.is_null(request.order_create_before):
            query['OrderCreateBefore'] = request.order_create_before
        if not DaraCore.is_null(request.order_id):
            query['OrderId'] = request.order_id
        if not DaraCore.is_null(request.order_pay_after):
            query['OrderPayAfter'] = request.order_pay_after
        if not DaraCore.is_null(request.order_pay_before):
            query['OrderPayBefore'] = request.order_pay_before
        if not DaraCore.is_null(request.order_status):
            query['OrderStatus'] = request.order_status
        if not DaraCore.is_null(request.order_type_list_shrink):
            query['OrderTypeList'] = request.order_type_list_shrink
        if not DaraCore.is_null(request.page_no):
            query['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.pay_amount_after):
            query['PayAmountAfter'] = request.pay_amount_after
        if not DaraCore.is_null(request.pay_amount_before):
            query['PayAmountBefore'] = request.pay_amount_before
        if not DaraCore.is_null(request.pay_type):
            query['PayType'] = request.pay_type
        if not DaraCore.is_null(request.product_code):
            query['ProductCode'] = request.product_code
        if not DaraCore.is_null(request.product_name):
            query['ProductName'] = request.product_name
        if not DaraCore.is_null(request.project_id):
            query['ProjectId'] = request.project_id
        if not DaraCore.is_null(request.sub_partner_name):
            query['SubPartnerName'] = request.sub_partner_name
        if not DaraCore.is_null(request.sub_partner_uid):
            query['SubPartnerUid'] = request.sub_partner_uid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSubPartnerOrderList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSubPartnerOrderListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_sub_partner_order_list(
        self,
        request: main_models.GetSubPartnerOrderListRequest,
    ) -> main_models.GetSubPartnerOrderListResponse:
        runtime = RuntimeOptions()
        return self.get_sub_partner_order_list_with_options(request, runtime)

    async def get_sub_partner_order_list_async(
        self,
        request: main_models.GetSubPartnerOrderListRequest,
    ) -> main_models.GetSubPartnerOrderListResponse:
        runtime = RuntimeOptions()
        return await self.get_sub_partner_order_list_with_options_async(request, runtime)

    def intelligence_detail_with_options(
        self,
        request: main_models.IntelligenceDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def intelligence_detail_with_options_async(
        self,
        request: main_models.IntelligenceDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def intelligence_detail(
        self,
        request: main_models.IntelligenceDetailRequest,
    ) -> main_models.IntelligenceDetailResponse:
        runtime = RuntimeOptions()
        return self.intelligence_detail_with_options(request, runtime)

    async def intelligence_detail_async(
        self,
        request: main_models.IntelligenceDetailRequest,
    ) -> main_models.IntelligenceDetailResponse:
        runtime = RuntimeOptions()
        return await self.intelligence_detail_with_options_async(request, runtime)

    def intelligence_feedback_with_options(
        self,
        request: main_models.IntelligenceFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceFeedbackResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.feedback_info):
            body['FeedbackInfo'] = request.feedback_info
        if not DaraCore.is_null(request.feedback_json):
            body['FeedbackJson'] = request.feedback_json
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.opportunity_id):
            body['OpportunityId'] = request.opportunity_id
        if not DaraCore.is_null(request.opportunity_name):
            body['OpportunityName'] = request.opportunity_name
        if not DaraCore.is_null(request.target_status):
            body['TargetStatus'] = request.target_status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceFeedback',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceFeedbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def intelligence_feedback_with_options_async(
        self,
        request: main_models.IntelligenceFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceFeedbackResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.feedback_info):
            body['FeedbackInfo'] = request.feedback_info
        if not DaraCore.is_null(request.feedback_json):
            body['FeedbackJson'] = request.feedback_json
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        if not DaraCore.is_null(request.opportunity_id):
            body['OpportunityId'] = request.opportunity_id
        if not DaraCore.is_null(request.opportunity_name):
            body['OpportunityName'] = request.opportunity_name
        if not DaraCore.is_null(request.target_status):
            body['TargetStatus'] = request.target_status
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceFeedback',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceFeedbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def intelligence_feedback(
        self,
        request: main_models.IntelligenceFeedbackRequest,
    ) -> main_models.IntelligenceFeedbackResponse:
        runtime = RuntimeOptions()
        return self.intelligence_feedback_with_options(request, runtime)

    async def intelligence_feedback_async(
        self,
        request: main_models.IntelligenceFeedbackRequest,
    ) -> main_models.IntelligenceFeedbackResponse:
        runtime = RuntimeOptions()
        return await self.intelligence_feedback_with_options_async(request, runtime)

    def intelligence_list_with_options(
        self,
        tmp_req: main_models.IntelligenceListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceListResponse:
        tmp_req.validate()
        request = main_models.IntelligenceListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.intelligence_status_list):
            request.intelligence_status_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.intelligence_status_list, 'IntelligenceStatusList', 'json')
        body = {}
        if not DaraCore.is_null(request.account_name):
            body['AccountName'] = request.account_name
        if not DaraCore.is_null(request.business_relation_type):
            body['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.employee_account_name):
            body['EmployeeAccountName'] = request.employee_account_name
        if not DaraCore.is_null(request.follow_days_max):
            body['FollowDaysMax'] = request.follow_days_max
        if not DaraCore.is_null(request.follow_days_min):
            body['FollowDaysMin'] = request.follow_days_min
        if not DaraCore.is_null(request.gmt_create_end):
            body['GmtCreateEnd'] = request.gmt_create_end
        if not DaraCore.is_null(request.gmt_create_start):
            body['GmtCreateStart'] = request.gmt_create_start
        if not DaraCore.is_null(request.intelligence_name):
            body['IntelligenceName'] = request.intelligence_name
        if not DaraCore.is_null(request.intelligence_status_list_shrink):
            body['IntelligenceStatusList'] = request.intelligence_status_list_shrink
        if not DaraCore.is_null(request.order_direction):
            body['OrderDirection'] = request.order_direction
        if not DaraCore.is_null(request.order_field):
            body['OrderField'] = request.order_field
        if not DaraCore.is_null(request.page_no):
            body['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceListResponse(),
            self.call_api(params, req, runtime)
        )

    async def intelligence_list_with_options_async(
        self,
        tmp_req: main_models.IntelligenceListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceListResponse:
        tmp_req.validate()
        request = main_models.IntelligenceListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.intelligence_status_list):
            request.intelligence_status_list_shrink = Utils.array_to_string_with_specified_style(tmp_req.intelligence_status_list, 'IntelligenceStatusList', 'json')
        body = {}
        if not DaraCore.is_null(request.account_name):
            body['AccountName'] = request.account_name
        if not DaraCore.is_null(request.business_relation_type):
            body['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.employee_account_name):
            body['EmployeeAccountName'] = request.employee_account_name
        if not DaraCore.is_null(request.follow_days_max):
            body['FollowDaysMax'] = request.follow_days_max
        if not DaraCore.is_null(request.follow_days_min):
            body['FollowDaysMin'] = request.follow_days_min
        if not DaraCore.is_null(request.gmt_create_end):
            body['GmtCreateEnd'] = request.gmt_create_end
        if not DaraCore.is_null(request.gmt_create_start):
            body['GmtCreateStart'] = request.gmt_create_start
        if not DaraCore.is_null(request.intelligence_name):
            body['IntelligenceName'] = request.intelligence_name
        if not DaraCore.is_null(request.intelligence_status_list_shrink):
            body['IntelligenceStatusList'] = request.intelligence_status_list_shrink
        if not DaraCore.is_null(request.order_direction):
            body['OrderDirection'] = request.order_direction
        if not DaraCore.is_null(request.order_field):
            body['OrderField'] = request.order_field
        if not DaraCore.is_null(request.page_no):
            body['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def intelligence_list(
        self,
        request: main_models.IntelligenceListRequest,
    ) -> main_models.IntelligenceListResponse:
        runtime = RuntimeOptions()
        return self.intelligence_list_with_options(request, runtime)

    async def intelligence_list_async(
        self,
        request: main_models.IntelligenceListRequest,
    ) -> main_models.IntelligenceListResponse:
        runtime = RuntimeOptions()
        return await self.intelligence_list_with_options_async(request, runtime)

    def intelligence_process_records_with_options(
        self,
        request: main_models.IntelligenceProcessRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceProcessRecordsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceProcessRecords',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceProcessRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def intelligence_process_records_with_options_async(
        self,
        request: main_models.IntelligenceProcessRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.IntelligenceProcessRecordsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.group_id):
            body['GroupId'] = request.group_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'IntelligenceProcessRecords',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.IntelligenceProcessRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def intelligence_process_records(
        self,
        request: main_models.IntelligenceProcessRecordsRequest,
    ) -> main_models.IntelligenceProcessRecordsResponse:
        runtime = RuntimeOptions()
        return self.intelligence_process_records_with_options(request, runtime)

    async def intelligence_process_records_async(
        self,
        request: main_models.IntelligenceProcessRecordsRequest,
    ) -> main_models.IntelligenceProcessRecordsResponse:
        runtime = RuntimeOptions()
        return await self.intelligence_process_records_with_options_async(request, runtime)

    def leads_detail_with_options(
        self,
        request: main_models.LeadsDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def leads_detail_with_options_async(
        self,
        request: main_models.LeadsDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def leads_detail(
        self,
        request: main_models.LeadsDetailRequest,
    ) -> main_models.LeadsDetailResponse:
        runtime = RuntimeOptions()
        return self.leads_detail_with_options(request, runtime)

    async def leads_detail_async(
        self,
        request: main_models.LeadsDetailRequest,
    ) -> main_models.LeadsDetailResponse:
        runtime = RuntimeOptions()
        return await self.leads_detail_with_options_async(request, runtime)

    def leads_list_with_options(
        self,
        request: main_models.LeadsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.assigned_emp_id):
            body['AssignedEmpId'] = request.assigned_emp_id
        if not DaraCore.is_null(request.business_relation_type):
            body['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.gmt_create_end):
            body['GmtCreateEnd'] = request.gmt_create_end
        if not DaraCore.is_null(request.gmt_create_start):
            body['GmtCreateStart'] = request.gmt_create_start
        if not DaraCore.is_null(request.gmt_protection_end_end):
            body['GmtProtectionEndEnd'] = request.gmt_protection_end_end
        if not DaraCore.is_null(request.gmt_protection_end_start):
            body['GmtProtectionEndStart'] = request.gmt_protection_end_start
        if not DaraCore.is_null(request.leads_name):
            body['LeadsName'] = request.leads_name
        if not DaraCore.is_null(request.leads_status):
            body['LeadsStatus'] = request.leads_status
        if not DaraCore.is_null(request.leads_tag):
            body['LeadsTag'] = request.leads_tag
        if not DaraCore.is_null(request.order_direction):
            body['OrderDirection'] = request.order_direction
        if not DaraCore.is_null(request.order_field):
            body['OrderField'] = request.order_field
        if not DaraCore.is_null(request.page_no):
            body['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsListResponse(),
            self.call_api(params, req, runtime)
        )

    async def leads_list_with_options_async(
        self,
        request: main_models.LeadsListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsListResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.assigned_emp_id):
            body['AssignedEmpId'] = request.assigned_emp_id
        if not DaraCore.is_null(request.business_relation_type):
            body['BusinessRelationType'] = request.business_relation_type
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.gmt_create_end):
            body['GmtCreateEnd'] = request.gmt_create_end
        if not DaraCore.is_null(request.gmt_create_start):
            body['GmtCreateStart'] = request.gmt_create_start
        if not DaraCore.is_null(request.gmt_protection_end_end):
            body['GmtProtectionEndEnd'] = request.gmt_protection_end_end
        if not DaraCore.is_null(request.gmt_protection_end_start):
            body['GmtProtectionEndStart'] = request.gmt_protection_end_start
        if not DaraCore.is_null(request.leads_name):
            body['LeadsName'] = request.leads_name
        if not DaraCore.is_null(request.leads_status):
            body['LeadsStatus'] = request.leads_status
        if not DaraCore.is_null(request.leads_tag):
            body['LeadsTag'] = request.leads_tag
        if not DaraCore.is_null(request.order_direction):
            body['OrderDirection'] = request.order_direction
        if not DaraCore.is_null(request.order_field):
            body['OrderField'] = request.order_field
        if not DaraCore.is_null(request.page_no):
            body['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def leads_list(
        self,
        request: main_models.LeadsListRequest,
    ) -> main_models.LeadsListResponse:
        runtime = RuntimeOptions()
        return self.leads_list_with_options(request, runtime)

    async def leads_list_async(
        self,
        request: main_models.LeadsListRequest,
    ) -> main_models.LeadsListResponse:
        runtime = RuntimeOptions()
        return await self.leads_list_with_options_async(request, runtime)

    def leads_process_records_with_options(
        self,
        request: main_models.LeadsProcessRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsProcessRecordsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsProcessRecords',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsProcessRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def leads_process_records_with_options_async(
        self,
        request: main_models.LeadsProcessRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsProcessRecordsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsProcessRecords',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsProcessRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def leads_process_records(
        self,
        request: main_models.LeadsProcessRecordsRequest,
    ) -> main_models.LeadsProcessRecordsResponse:
        runtime = RuntimeOptions()
        return self.leads_process_records_with_options(request, runtime)

    async def leads_process_records_async(
        self,
        request: main_models.LeadsProcessRecordsRequest,
    ) -> main_models.LeadsProcessRecordsResponse:
        runtime = RuntimeOptions()
        return await self.leads_process_records_with_options_async(request, runtime)

    def leads_report_records_with_options(
        self,
        request: main_models.LeadsReportRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsReportRecordsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        if not DaraCore.is_null(request.page_no):
            body['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsReportRecords',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsReportRecordsResponse(),
            self.call_api(params, req, runtime)
        )

    async def leads_report_records_with_options_async(
        self,
        request: main_models.LeadsReportRecordsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsReportRecordsResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        if not DaraCore.is_null(request.page_no):
            body['PageNo'] = request.page_no
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsReportRecords',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsReportRecordsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def leads_report_records(
        self,
        request: main_models.LeadsReportRecordsRequest,
    ) -> main_models.LeadsReportRecordsResponse:
        runtime = RuntimeOptions()
        return self.leads_report_records_with_options(request, runtime)

    async def leads_report_records_async(
        self,
        request: main_models.LeadsReportRecordsRequest,
    ) -> main_models.LeadsReportRecordsResponse:
        runtime = RuntimeOptions()
        return await self.leads_report_records_with_options_async(request, runtime)

    def leads_submit_feedback_with_options(
        self,
        request: main_models.LeadsSubmitFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsSubmitFeedbackResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.feedback_info):
            body['FeedbackInfo'] = request.feedback_info
        if not DaraCore.is_null(request.feedback_json):
            body['FeedbackJson'] = request.feedback_json
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        if not DaraCore.is_null(request.leads_status):
            body['LeadsStatus'] = request.leads_status
        if not DaraCore.is_null(request.no_intention_reason):
            body['NoIntentionReason'] = request.no_intention_reason
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsSubmitFeedback',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsSubmitFeedbackResponse(),
            self.call_api(params, req, runtime)
        )

    async def leads_submit_feedback_with_options_async(
        self,
        request: main_models.LeadsSubmitFeedbackRequest,
        runtime: RuntimeOptions,
    ) -> main_models.LeadsSubmitFeedbackResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.feedback_info):
            body['FeedbackInfo'] = request.feedback_info
        if not DaraCore.is_null(request.feedback_json):
            body['FeedbackJson'] = request.feedback_json
        if not DaraCore.is_null(request.leads_id):
            body['LeadsId'] = request.leads_id
        if not DaraCore.is_null(request.leads_status):
            body['LeadsStatus'] = request.leads_status
        if not DaraCore.is_null(request.no_intention_reason):
            body['NoIntentionReason'] = request.no_intention_reason
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'LeadsSubmitFeedback',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.LeadsSubmitFeedbackResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def leads_submit_feedback(
        self,
        request: main_models.LeadsSubmitFeedbackRequest,
    ) -> main_models.LeadsSubmitFeedbackResponse:
        runtime = RuntimeOptions()
        return self.leads_submit_feedback_with_options(request, runtime)

    async def leads_submit_feedback_async(
        self,
        request: main_models.LeadsSubmitFeedbackRequest,
    ) -> main_models.LeadsSubmitFeedbackResponse:
        runtime = RuntimeOptions()
        return await self.leads_submit_feedback_with_options_async(request, runtime)

    def outbound_query_record_list_with_options(
        self,
        request: main_models.OutboundQueryRecordListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OutboundQueryRecordListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.call_status):
            query['CallStatus'] = request.call_status
        if not DaraCore.is_null(request.call_time_end):
            query['CallTimeEnd'] = request.call_time_end
        if not DaraCore.is_null(request.call_time_start):
            query['CallTimeStart'] = request.call_time_start
        if not DaraCore.is_null(request.caller_name):
            query['CallerName'] = request.caller_name
        if not DaraCore.is_null(request.customer_name):
            query['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.lead_name):
            query['LeadName'] = request.lead_name
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.phone_last_4):
            query['PhoneLast4'] = request.phone_last_4
        if not DaraCore.is_null(request.sort_field):
            query['SortField'] = request.sort_field
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        body = {}
        if not DaraCore.is_null(request.view_partner_uid):
            body['ViewPartnerUid'] = request.view_partner_uid
        if not DaraCore.is_null(request.view_ram_uid):
            body['ViewRamUid'] = request.view_ram_uid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OutboundQueryRecordList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OutboundQueryRecordListResponse(),
            self.call_api(params, req, runtime)
        )

    async def outbound_query_record_list_with_options_async(
        self,
        request: main_models.OutboundQueryRecordListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.OutboundQueryRecordListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.call_status):
            query['CallStatus'] = request.call_status
        if not DaraCore.is_null(request.call_time_end):
            query['CallTimeEnd'] = request.call_time_end
        if not DaraCore.is_null(request.call_time_start):
            query['CallTimeStart'] = request.call_time_start
        if not DaraCore.is_null(request.caller_name):
            query['CallerName'] = request.caller_name
        if not DaraCore.is_null(request.customer_name):
            query['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.language):
            query['Language'] = request.language
        if not DaraCore.is_null(request.lead_name):
            query['LeadName'] = request.lead_name
        if not DaraCore.is_null(request.page_num):
            query['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.phone_last_4):
            query['PhoneLast4'] = request.phone_last_4
        if not DaraCore.is_null(request.sort_field):
            query['SortField'] = request.sort_field
        if not DaraCore.is_null(request.sort_order):
            query['SortOrder'] = request.sort_order
        body = {}
        if not DaraCore.is_null(request.view_partner_uid):
            body['ViewPartnerUid'] = request.view_partner_uid
        if not DaraCore.is_null(request.view_ram_uid):
            body['ViewRamUid'] = request.view_ram_uid
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OutboundQueryRecordList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OutboundQueryRecordListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def outbound_query_record_list(
        self,
        request: main_models.OutboundQueryRecordListRequest,
    ) -> main_models.OutboundQueryRecordListResponse:
        runtime = RuntimeOptions()
        return self.outbound_query_record_list_with_options(request, runtime)

    async def outbound_query_record_list_async(
        self,
        request: main_models.OutboundQueryRecordListRequest,
    ) -> main_models.OutboundQueryRecordListResponse:
        runtime = RuntimeOptions()
        return await self.outbound_query_record_list_with_options_async(request, runtime)

    def visit_detail_with_options(
        self,
        request: main_models.VisitDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VisitDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.visit_id):
            body['VisitId'] = request.visit_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VisitDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VisitDetailResponse(),
            self.call_api(params, req, runtime)
        )

    async def visit_detail_with_options_async(
        self,
        request: main_models.VisitDetailRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VisitDetailResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.visit_id):
            body['VisitId'] = request.visit_id
        req = open_api_util_models.OpenApiRequest(
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VisitDetail',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VisitDetailResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def visit_detail(
        self,
        request: main_models.VisitDetailRequest,
    ) -> main_models.VisitDetailResponse:
        runtime = RuntimeOptions()
        return self.visit_detail_with_options(request, runtime)

    async def visit_detail_async(
        self,
        request: main_models.VisitDetailRequest,
    ) -> main_models.VisitDetailResponse:
        runtime = RuntimeOptions()
        return await self.visit_detail_with_options_async(request, runtime)

    def visit_list_with_options(
        self,
        request: main_models.VisitListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VisitListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.creator_name):
            query['CreatorName'] = request.creator_name
        body = {}
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.customer_uid):
            body['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.page_num):
            body['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.visit_begin_date):
            body['VisitBeginDate'] = request.visit_begin_date
        if not DaraCore.is_null(request.visit_end_date):
            body['VisitEndDate'] = request.visit_end_date
        if not DaraCore.is_null(request.visit_id):
            body['VisitId'] = request.visit_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VisitList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VisitListResponse(),
            self.call_api(params, req, runtime)
        )

    async def visit_list_with_options_async(
        self,
        request: main_models.VisitListRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VisitListResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.creator_name):
            query['CreatorName'] = request.creator_name
        body = {}
        if not DaraCore.is_null(request.customer_name):
            body['CustomerName'] = request.customer_name
        if not DaraCore.is_null(request.customer_uid):
            body['CustomerUid'] = request.customer_uid
        if not DaraCore.is_null(request.page_num):
            body['PageNum'] = request.page_num
        if not DaraCore.is_null(request.page_size):
            body['PageSize'] = request.page_size
        if not DaraCore.is_null(request.status):
            body['Status'] = request.status
        if not DaraCore.is_null(request.visit_begin_date):
            body['VisitBeginDate'] = request.visit_begin_date
        if not DaraCore.is_null(request.visit_end_date):
            body['VisitEndDate'] = request.visit_end_date
        if not DaraCore.is_null(request.visit_id):
            body['VisitId'] = request.visit_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'VisitList',
            version = '2025-02-27',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VisitListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def visit_list(
        self,
        request: main_models.VisitListRequest,
    ) -> main_models.VisitListResponse:
        runtime = RuntimeOptions()
        return self.visit_list_with_options(request, runtime)

    async def visit_list_async(
        self,
        request: main_models.VisitListRequest,
    ) -> main_models.VisitListResponse:
        runtime = RuntimeOptions()
        return await self.visit_list_with_options_async(request, runtime)
