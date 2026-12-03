# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_dypnsapi20170525 import models as main_models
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
        self._product_id = 'Dypnsapi'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'central'
        self.check_config(config)
        self._endpoint = self.get_endpoint('dypnsapi', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def check_sms_verify_code_with_options(
        self,
        request: main_models.CheckSmsVerifyCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckSmsVerifyCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.case_auth_policy):
            query['CaseAuthPolicy'] = request.case_auth_policy
        if not DaraCore.is_null(request.country_code):
            query['CountryCode'] = request.country_code
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        if not DaraCore.is_null(request.verify_code):
            query['VerifyCode'] = request.verify_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckSmsVerifyCode',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckSmsVerifyCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def check_sms_verify_code_with_options_async(
        self,
        request: main_models.CheckSmsVerifyCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CheckSmsVerifyCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.case_auth_policy):
            query['CaseAuthPolicy'] = request.case_auth_policy
        if not DaraCore.is_null(request.country_code):
            query['CountryCode'] = request.country_code
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        if not DaraCore.is_null(request.verify_code):
            query['VerifyCode'] = request.verify_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CheckSmsVerifyCode',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CheckSmsVerifyCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def check_sms_verify_code(
        self,
        request: main_models.CheckSmsVerifyCodeRequest,
    ) -> main_models.CheckSmsVerifyCodeResponse:
        runtime = RuntimeOptions()
        return self.check_sms_verify_code_with_options(request, runtime)

    async def check_sms_verify_code_async(
        self,
        request: main_models.CheckSmsVerifyCodeRequest,
    ) -> main_models.CheckSmsVerifyCodeResponse:
        runtime = RuntimeOptions()
        return await self.check_sms_verify_code_with_options_async(request, runtime)

    def create_scheme_config_with_options(
        self,
        request: main_models.CreateSchemeConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSchemeConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.android_package_name):
            query['AndroidPackageName'] = request.android_package_name
        if not DaraCore.is_null(request.android_package_sign):
            query['AndroidPackageSign'] = request.android_package_sign
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.h_5origin):
            query['H5Origin'] = request.h_5origin
        if not DaraCore.is_null(request.h_5url):
            query['H5Url'] = request.h_5url
        if not DaraCore.is_null(request.ios_bundle_id):
            query['IosBundleId'] = request.ios_bundle_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSchemeConfig',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSchemeConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_scheme_config_with_options_async(
        self,
        request: main_models.CreateSchemeConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateSchemeConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.android_package_name):
            query['AndroidPackageName'] = request.android_package_name
        if not DaraCore.is_null(request.android_package_sign):
            query['AndroidPackageSign'] = request.android_package_sign
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.h_5origin):
            query['H5Origin'] = request.h_5origin
        if not DaraCore.is_null(request.h_5url):
            query['H5Url'] = request.h_5url
        if not DaraCore.is_null(request.ios_bundle_id):
            query['IosBundleId'] = request.ios_bundle_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateSchemeConfig',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSchemeConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_scheme_config(
        self,
        request: main_models.CreateSchemeConfigRequest,
    ) -> main_models.CreateSchemeConfigResponse:
        runtime = RuntimeOptions()
        return self.create_scheme_config_with_options(request, runtime)

    async def create_scheme_config_async(
        self,
        request: main_models.CreateSchemeConfigRequest,
    ) -> main_models.CreateSchemeConfigResponse:
        runtime = RuntimeOptions()
        return await self.create_scheme_config_with_options_async(request, runtime)

    def create_verify_scheme_with_options(
        self,
        request: main_models.CreateVerifySchemeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateVerifySchemeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.auth_type):
            query['AuthType'] = request.auth_type
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.cm_api_code):
            query['CmApiCode'] = request.cm_api_code
        if not DaraCore.is_null(request.ct_api_code):
            query['CtApiCode'] = request.ct_api_code
        if not DaraCore.is_null(request.cu_api_code):
            query['CuApiCode'] = request.cu_api_code
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.hm_app_identifier):
            query['HmAppIdentifier'] = request.hm_app_identifier
        if not DaraCore.is_null(request.hm_package_name):
            query['HmPackageName'] = request.hm_package_name
        if not DaraCore.is_null(request.hm_sign_name):
            query['HmSignName'] = request.hm_sign_name
        if not DaraCore.is_null(request.ip_white_list):
            query['IpWhiteList'] = request.ip_white_list
        if not DaraCore.is_null(request.origin):
            query['Origin'] = request.origin
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.pack_name):
            query['PackName'] = request.pack_name
        if not DaraCore.is_null(request.pack_sign):
            query['PackSign'] = request.pack_sign
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scene_type):
            query['SceneType'] = request.scene_type
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        if not DaraCore.is_null(request.sms_sign_name):
            query['SmsSignName'] = request.sms_sign_name
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateVerifyScheme',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVerifySchemeResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_verify_scheme_with_options_async(
        self,
        request: main_models.CreateVerifySchemeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateVerifySchemeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.app_name):
            query['AppName'] = request.app_name
        if not DaraCore.is_null(request.auth_type):
            query['AuthType'] = request.auth_type
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.cm_api_code):
            query['CmApiCode'] = request.cm_api_code
        if not DaraCore.is_null(request.ct_api_code):
            query['CtApiCode'] = request.ct_api_code
        if not DaraCore.is_null(request.cu_api_code):
            query['CuApiCode'] = request.cu_api_code
        if not DaraCore.is_null(request.email):
            query['Email'] = request.email
        if not DaraCore.is_null(request.hm_app_identifier):
            query['HmAppIdentifier'] = request.hm_app_identifier
        if not DaraCore.is_null(request.hm_package_name):
            query['HmPackageName'] = request.hm_package_name
        if not DaraCore.is_null(request.hm_sign_name):
            query['HmSignName'] = request.hm_sign_name
        if not DaraCore.is_null(request.ip_white_list):
            query['IpWhiteList'] = request.ip_white_list
        if not DaraCore.is_null(request.origin):
            query['Origin'] = request.origin
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.pack_name):
            query['PackName'] = request.pack_name
        if not DaraCore.is_null(request.pack_sign):
            query['PackSign'] = request.pack_sign
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scene_type):
            query['SceneType'] = request.scene_type
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        if not DaraCore.is_null(request.sms_sign_name):
            query['SmsSignName'] = request.sms_sign_name
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateVerifyScheme',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVerifySchemeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_verify_scheme(
        self,
        request: main_models.CreateVerifySchemeRequest,
    ) -> main_models.CreateVerifySchemeResponse:
        runtime = RuntimeOptions()
        return self.create_verify_scheme_with_options(request, runtime)

    async def create_verify_scheme_async(
        self,
        request: main_models.CreateVerifySchemeRequest,
    ) -> main_models.CreateVerifySchemeResponse:
        runtime = RuntimeOptions()
        return await self.create_verify_scheme_with_options_async(request, runtime)

    def delete_verify_scheme_with_options(
        self,
        request: main_models.DeleteVerifySchemeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVerifySchemeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.customer_id):
            query['CustomerId'] = request.customer_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_code):
            query['SchemeCode'] = request.scheme_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVerifyScheme',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVerifySchemeResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_verify_scheme_with_options_async(
        self,
        request: main_models.DeleteVerifySchemeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVerifySchemeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.customer_id):
            query['CustomerId'] = request.customer_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_code):
            query['SchemeCode'] = request.scheme_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVerifyScheme',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVerifySchemeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_verify_scheme(
        self,
        request: main_models.DeleteVerifySchemeRequest,
    ) -> main_models.DeleteVerifySchemeResponse:
        runtime = RuntimeOptions()
        return self.delete_verify_scheme_with_options(request, runtime)

    async def delete_verify_scheme_async(
        self,
        request: main_models.DeleteVerifySchemeRequest,
    ) -> main_models.DeleteVerifySchemeResponse:
        runtime = RuntimeOptions()
        return await self.delete_verify_scheme_with_options_async(request, runtime)

    def describe_verify_scheme_with_options(
        self,
        request: main_models.DescribeVerifySchemeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeVerifySchemeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.customer_id):
            query['CustomerId'] = request.customer_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_code):
            query['SchemeCode'] = request.scheme_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeVerifyScheme',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeVerifySchemeResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_verify_scheme_with_options_async(
        self,
        request: main_models.DescribeVerifySchemeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeVerifySchemeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.customer_id):
            query['CustomerId'] = request.customer_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_code):
            query['SchemeCode'] = request.scheme_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeVerifyScheme',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeVerifySchemeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_verify_scheme(
        self,
        request: main_models.DescribeVerifySchemeRequest,
    ) -> main_models.DescribeVerifySchemeResponse:
        runtime = RuntimeOptions()
        return self.describe_verify_scheme_with_options(request, runtime)

    async def describe_verify_scheme_async(
        self,
        request: main_models.DescribeVerifySchemeRequest,
    ) -> main_models.DescribeVerifySchemeResponse:
        runtime = RuntimeOptions()
        return await self.describe_verify_scheme_with_options_async(request, runtime)

    def get_auth_token_with_options(
        self,
        request: main_models.GetAuthTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAuthTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.cm_api_code):
            query['CmApiCode'] = request.cm_api_code
        if not DaraCore.is_null(request.ct_api_code):
            query['CtApiCode'] = request.ct_api_code
        if not DaraCore.is_null(request.cu_api_code):
            query['CuApiCode'] = request.cu_api_code
        if not DaraCore.is_null(request.origin):
            query['Origin'] = request.origin
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scene_code):
            query['SceneCode'] = request.scene_code
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        if not DaraCore.is_null(request.version):
            query['Version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAuthToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuthTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_auth_token_with_options_async(
        self,
        request: main_models.GetAuthTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAuthTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.biz_type):
            query['BizType'] = request.biz_type
        if not DaraCore.is_null(request.cm_api_code):
            query['CmApiCode'] = request.cm_api_code
        if not DaraCore.is_null(request.ct_api_code):
            query['CtApiCode'] = request.ct_api_code
        if not DaraCore.is_null(request.cu_api_code):
            query['CuApiCode'] = request.cu_api_code
        if not DaraCore.is_null(request.origin):
            query['Origin'] = request.origin
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scene_code):
            query['SceneCode'] = request.scene_code
        if not DaraCore.is_null(request.url):
            query['Url'] = request.url
        if not DaraCore.is_null(request.version):
            query['Version'] = request.version
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAuthToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuthTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_auth_token(
        self,
        request: main_models.GetAuthTokenRequest,
    ) -> main_models.GetAuthTokenResponse:
        runtime = RuntimeOptions()
        return self.get_auth_token_with_options(request, runtime)

    async def get_auth_token_async(
        self,
        request: main_models.GetAuthTokenRequest,
    ) -> main_models.GetAuthTokenResponse:
        runtime = RuntimeOptions()
        return await self.get_auth_token_with_options_async(request, runtime)

    def get_authorization_url_with_options(
        self,
        request: main_models.GetAuthorizationUrlRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAuthorizationUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_no):
            query['PhoneNo'] = request.phone_no
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_id):
            query['SchemeId'] = request.scheme_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAuthorizationUrl',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuthorizationUrlResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_authorization_url_with_options_async(
        self,
        request: main_models.GetAuthorizationUrlRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetAuthorizationUrlResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_no):
            query['PhoneNo'] = request.phone_no
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_id):
            query['SchemeId'] = request.scheme_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetAuthorizationUrl',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetAuthorizationUrlResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_authorization_url(
        self,
        request: main_models.GetAuthorizationUrlRequest,
    ) -> main_models.GetAuthorizationUrlResponse:
        runtime = RuntimeOptions()
        return self.get_authorization_url_with_options(request, runtime)

    async def get_authorization_url_async(
        self,
        request: main_models.GetAuthorizationUrlRequest,
    ) -> main_models.GetAuthorizationUrlResponse:
        runtime = RuntimeOptions()
        return await self.get_authorization_url_with_options_async(request, runtime)

    def get_fusion_auth_token_with_options(
        self,
        request: main_models.GetFusionAuthTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFusionAuthTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.duration_seconds):
            query['DurationSeconds'] = request.duration_seconds
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        if not DaraCore.is_null(request.package_sign):
            query['PackageSign'] = request.package_sign
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_code):
            query['SchemeCode'] = request.scheme_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFusionAuthToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFusionAuthTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_fusion_auth_token_with_options_async(
        self,
        request: main_models.GetFusionAuthTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetFusionAuthTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.duration_seconds):
            query['DurationSeconds'] = request.duration_seconds
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        if not DaraCore.is_null(request.package_sign):
            query['PackageSign'] = request.package_sign
        if not DaraCore.is_null(request.platform):
            query['Platform'] = request.platform
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scheme_code):
            query['SchemeCode'] = request.scheme_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetFusionAuthToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetFusionAuthTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_fusion_auth_token(
        self,
        request: main_models.GetFusionAuthTokenRequest,
    ) -> main_models.GetFusionAuthTokenResponse:
        runtime = RuntimeOptions()
        return self.get_fusion_auth_token_with_options(request, runtime)

    async def get_fusion_auth_token_async(
        self,
        request: main_models.GetFusionAuthTokenRequest,
    ) -> main_models.GetFusionAuthTokenResponse:
        runtime = RuntimeOptions()
        return await self.get_fusion_auth_token_with_options_async(request, runtime)

    def get_mobile_with_options(
        self,
        request: main_models.GetMobileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMobileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token):
            query['AccessToken'] = request.access_token
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMobile',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMobileResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_mobile_with_options_async(
        self,
        request: main_models.GetMobileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetMobileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_token):
            query['AccessToken'] = request.access_token
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMobile',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMobileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_mobile(
        self,
        request: main_models.GetMobileRequest,
    ) -> main_models.GetMobileResponse:
        runtime = RuntimeOptions()
        return self.get_mobile_with_options(request, runtime)

    async def get_mobile_async(
        self,
        request: main_models.GetMobileRequest,
    ) -> main_models.GetMobileResponse:
        runtime = RuntimeOptions()
        return await self.get_mobile_with_options_async(request, runtime)

    def get_phone_with_token_with_options(
        self,
        request: main_models.GetPhoneWithTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPhoneWithTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.sp_token):
            query['SpToken'] = request.sp_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPhoneWithToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPhoneWithTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_phone_with_token_with_options_async(
        self,
        request: main_models.GetPhoneWithTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetPhoneWithTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.sp_token):
            query['SpToken'] = request.sp_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetPhoneWithToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetPhoneWithTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_phone_with_token(
        self,
        request: main_models.GetPhoneWithTokenRequest,
    ) -> main_models.GetPhoneWithTokenResponse:
        runtime = RuntimeOptions()
        return self.get_phone_with_token_with_options(request, runtime)

    async def get_phone_with_token_async(
        self,
        request: main_models.GetPhoneWithTokenRequest,
    ) -> main_models.GetPhoneWithTokenResponse:
        runtime = RuntimeOptions()
        return await self.get_phone_with_token_with_options_async(request, runtime)

    def get_sms_auth_tokens_with_options(
        self,
        request: main_models.GetSmsAuthTokensRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSmsAuthTokensResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.expire):
            query['Expire'] = request.expire
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scene_code):
            query['SceneCode'] = request.scene_code
        if not DaraCore.is_null(request.sign_name):
            query['SignName'] = request.sign_name
        if not DaraCore.is_null(request.sms_code_expire):
            query['SmsCodeExpire'] = request.sms_code_expire
        if not DaraCore.is_null(request.sms_template_code):
            query['SmsTemplateCode'] = request.sms_template_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSmsAuthTokens',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSmsAuthTokensResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_sms_auth_tokens_with_options_async(
        self,
        request: main_models.GetSmsAuthTokensRequest,
        runtime: RuntimeOptions,
    ) -> main_models.GetSmsAuthTokensResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bundle_id):
            query['BundleId'] = request.bundle_id
        if not DaraCore.is_null(request.expire):
            query['Expire'] = request.expire
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.package_name):
            query['PackageName'] = request.package_name
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.scene_code):
            query['SceneCode'] = request.scene_code
        if not DaraCore.is_null(request.sign_name):
            query['SignName'] = request.sign_name
        if not DaraCore.is_null(request.sms_code_expire):
            query['SmsCodeExpire'] = request.sms_code_expire
        if not DaraCore.is_null(request.sms_template_code):
            query['SmsTemplateCode'] = request.sms_template_code
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSmsAuthTokens',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSmsAuthTokensResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_sms_auth_tokens(
        self,
        request: main_models.GetSmsAuthTokensRequest,
    ) -> main_models.GetSmsAuthTokensResponse:
        runtime = RuntimeOptions()
        return self.get_sms_auth_tokens_with_options(request, runtime)

    async def get_sms_auth_tokens_async(
        self,
        request: main_models.GetSmsAuthTokensRequest,
    ) -> main_models.GetSmsAuthTokensResponse:
        runtime = RuntimeOptions()
        return await self.get_sms_auth_tokens_with_options_async(request, runtime)

    def query_gate_verify_billing_public_with_options(
        self,
        request: main_models.QueryGateVerifyBillingPublicRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryGateVerifyBillingPublicResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.authentication_type):
            query['AuthenticationType'] = request.authentication_type
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryGateVerifyBillingPublic',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryGateVerifyBillingPublicResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_gate_verify_billing_public_with_options_async(
        self,
        request: main_models.QueryGateVerifyBillingPublicRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryGateVerifyBillingPublicResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.authentication_type):
            query['AuthenticationType'] = request.authentication_type
        if not DaraCore.is_null(request.month):
            query['Month'] = request.month
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryGateVerifyBillingPublic',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryGateVerifyBillingPublicResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_gate_verify_billing_public(
        self,
        request: main_models.QueryGateVerifyBillingPublicRequest,
    ) -> main_models.QueryGateVerifyBillingPublicResponse:
        runtime = RuntimeOptions()
        return self.query_gate_verify_billing_public_with_options(request, runtime)

    async def query_gate_verify_billing_public_async(
        self,
        request: main_models.QueryGateVerifyBillingPublicRequest,
    ) -> main_models.QueryGateVerifyBillingPublicResponse:
        runtime = RuntimeOptions()
        return await self.query_gate_verify_billing_public_with_options_async(request, runtime)

    def query_gate_verify_statistic_public_with_options(
        self,
        request: main_models.QueryGateVerifyStatisticPublicRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryGateVerifyStatisticPublicResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.authentication_type):
            query['AuthenticationType'] = request.authentication_type
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.scene_code):
            query['SceneCode'] = request.scene_code
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryGateVerifyStatisticPublic',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryGateVerifyStatisticPublicResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_gate_verify_statistic_public_with_options_async(
        self,
        request: main_models.QueryGateVerifyStatisticPublicRequest,
        runtime: RuntimeOptions,
    ) -> main_models.QueryGateVerifyStatisticPublicResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.authentication_type):
            query['AuthenticationType'] = request.authentication_type
        if not DaraCore.is_null(request.end_date):
            query['EndDate'] = request.end_date
        if not DaraCore.is_null(request.os_type):
            query['OsType'] = request.os_type
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.scene_code):
            query['SceneCode'] = request.scene_code
        if not DaraCore.is_null(request.start_date):
            query['StartDate'] = request.start_date
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'QueryGateVerifyStatisticPublic',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryGateVerifyStatisticPublicResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_gate_verify_statistic_public(
        self,
        request: main_models.QueryGateVerifyStatisticPublicRequest,
    ) -> main_models.QueryGateVerifyStatisticPublicResponse:
        runtime = RuntimeOptions()
        return self.query_gate_verify_statistic_public_with_options(request, runtime)

    async def query_gate_verify_statistic_public_async(
        self,
        request: main_models.QueryGateVerifyStatisticPublicRequest,
    ) -> main_models.QueryGateVerifyStatisticPublicResponse:
        runtime = RuntimeOptions()
        return await self.query_gate_verify_statistic_public_with_options_async(request, runtime)

    def send_sms_verify_code_with_options(
        self,
        request: main_models.SendSmsVerifyCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendSmsVerifyCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auto_retry):
            query['AutoRetry'] = request.auto_retry
        if not DaraCore.is_null(request.code_length):
            query['CodeLength'] = request.code_length
        if not DaraCore.is_null(request.code_type):
            query['CodeType'] = request.code_type
        if not DaraCore.is_null(request.country_code):
            query['CountryCode'] = request.country_code
        if not DaraCore.is_null(request.duplicate_policy):
            query['DuplicatePolicy'] = request.duplicate_policy
        if not DaraCore.is_null(request.interval):
            query['Interval'] = request.interval
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.return_verify_code):
            query['ReturnVerifyCode'] = request.return_verify_code
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        if not DaraCore.is_null(request.sign_name):
            query['SignName'] = request.sign_name
        if not DaraCore.is_null(request.sms_up_extend_code):
            query['SmsUpExtendCode'] = request.sms_up_extend_code
        if not DaraCore.is_null(request.template_code):
            query['TemplateCode'] = request.template_code
        if not DaraCore.is_null(request.template_param):
            query['TemplateParam'] = request.template_param
        if not DaraCore.is_null(request.valid_time):
            query['ValidTime'] = request.valid_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendSmsVerifyCode',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendSmsVerifyCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def send_sms_verify_code_with_options_async(
        self,
        request: main_models.SendSmsVerifyCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SendSmsVerifyCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.auto_retry):
            query['AutoRetry'] = request.auto_retry
        if not DaraCore.is_null(request.code_length):
            query['CodeLength'] = request.code_length
        if not DaraCore.is_null(request.code_type):
            query['CodeType'] = request.code_type
        if not DaraCore.is_null(request.country_code):
            query['CountryCode'] = request.country_code
        if not DaraCore.is_null(request.duplicate_policy):
            query['DuplicatePolicy'] = request.duplicate_policy
        if not DaraCore.is_null(request.interval):
            query['Interval'] = request.interval
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.return_verify_code):
            query['ReturnVerifyCode'] = request.return_verify_code
        if not DaraCore.is_null(request.scheme_name):
            query['SchemeName'] = request.scheme_name
        if not DaraCore.is_null(request.sign_name):
            query['SignName'] = request.sign_name
        if not DaraCore.is_null(request.sms_up_extend_code):
            query['SmsUpExtendCode'] = request.sms_up_extend_code
        if not DaraCore.is_null(request.template_code):
            query['TemplateCode'] = request.template_code
        if not DaraCore.is_null(request.template_param):
            query['TemplateParam'] = request.template_param
        if not DaraCore.is_null(request.valid_time):
            query['ValidTime'] = request.valid_time
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SendSmsVerifyCode',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SendSmsVerifyCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def send_sms_verify_code(
        self,
        request: main_models.SendSmsVerifyCodeRequest,
    ) -> main_models.SendSmsVerifyCodeResponse:
        runtime = RuntimeOptions()
        return self.send_sms_verify_code_with_options(request, runtime)

    async def send_sms_verify_code_async(
        self,
        request: main_models.SendSmsVerifyCodeRequest,
    ) -> main_models.SendSmsVerifyCodeResponse:
        runtime = RuntimeOptions()
        return await self.send_sms_verify_code_with_options_async(request, runtime)

    def verify_mobile_with_options(
        self,
        request: main_models.VerifyMobileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyMobileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_code):
            query['AccessCode'] = request.access_code
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyMobile',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyMobileResponse(),
            self.call_api(params, req, runtime)
        )

    async def verify_mobile_with_options_async(
        self,
        request: main_models.VerifyMobileRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyMobileResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_code):
            query['AccessCode'] = request.access_code
        if not DaraCore.is_null(request.out_id):
            query['OutId'] = request.out_id
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyMobile',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyMobileResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def verify_mobile(
        self,
        request: main_models.VerifyMobileRequest,
    ) -> main_models.VerifyMobileResponse:
        runtime = RuntimeOptions()
        return self.verify_mobile_with_options(request, runtime)

    async def verify_mobile_async(
        self,
        request: main_models.VerifyMobileRequest,
    ) -> main_models.VerifyMobileResponse:
        runtime = RuntimeOptions()
        return await self.verify_mobile_with_options_async(request, runtime)

    def verify_phone_with_token_with_options(
        self,
        request: main_models.VerifyPhoneWithTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyPhoneWithTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.sp_token):
            query['SpToken'] = request.sp_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyPhoneWithToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyPhoneWithTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def verify_phone_with_token_with_options_async(
        self,
        request: main_models.VerifyPhoneWithTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyPhoneWithTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.sp_token):
            query['SpToken'] = request.sp_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyPhoneWithToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyPhoneWithTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def verify_phone_with_token(
        self,
        request: main_models.VerifyPhoneWithTokenRequest,
    ) -> main_models.VerifyPhoneWithTokenResponse:
        runtime = RuntimeOptions()
        return self.verify_phone_with_token_with_options(request, runtime)

    async def verify_phone_with_token_async(
        self,
        request: main_models.VerifyPhoneWithTokenRequest,
    ) -> main_models.VerifyPhoneWithTokenResponse:
        runtime = RuntimeOptions()
        return await self.verify_phone_with_token_with_options_async(request, runtime)

    def verify_sms_code_with_options(
        self,
        request: main_models.VerifySmsCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifySmsCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.sms_code):
            query['SmsCode'] = request.sms_code
        if not DaraCore.is_null(request.sms_token):
            query['SmsToken'] = request.sms_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifySmsCode',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifySmsCodeResponse(),
            self.call_api(params, req, runtime)
        )

    async def verify_sms_code_with_options_async(
        self,
        request: main_models.VerifySmsCodeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifySmsCodeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.phone_number):
            query['PhoneNumber'] = request.phone_number
        if not DaraCore.is_null(request.sms_code):
            query['SmsCode'] = request.sms_code
        if not DaraCore.is_null(request.sms_token):
            query['SmsToken'] = request.sms_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifySmsCode',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifySmsCodeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def verify_sms_code(
        self,
        request: main_models.VerifySmsCodeRequest,
    ) -> main_models.VerifySmsCodeResponse:
        runtime = RuntimeOptions()
        return self.verify_sms_code_with_options(request, runtime)

    async def verify_sms_code_async(
        self,
        request: main_models.VerifySmsCodeRequest,
    ) -> main_models.VerifySmsCodeResponse:
        runtime = RuntimeOptions()
        return await self.verify_sms_code_with_options_async(request, runtime)

    def verify_with_fusion_auth_token_with_options(
        self,
        request: main_models.VerifyWithFusionAuthTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyWithFusionAuthTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.verify_token):
            query['VerifyToken'] = request.verify_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyWithFusionAuthToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyWithFusionAuthTokenResponse(),
            self.call_api(params, req, runtime)
        )

    async def verify_with_fusion_auth_token_with_options_async(
        self,
        request: main_models.VerifyWithFusionAuthTokenRequest,
        runtime: RuntimeOptions,
    ) -> main_models.VerifyWithFusionAuthTokenResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.owner_id):
            query['OwnerId'] = request.owner_id
        if not DaraCore.is_null(request.resource_owner_account):
            query['ResourceOwnerAccount'] = request.resource_owner_account
        if not DaraCore.is_null(request.resource_owner_id):
            query['ResourceOwnerId'] = request.resource_owner_id
        if not DaraCore.is_null(request.verify_token):
            query['VerifyToken'] = request.verify_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'VerifyWithFusionAuthToken',
            version = '2017-05-25',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.VerifyWithFusionAuthTokenResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def verify_with_fusion_auth_token(
        self,
        request: main_models.VerifyWithFusionAuthTokenRequest,
    ) -> main_models.VerifyWithFusionAuthTokenResponse:
        runtime = RuntimeOptions()
        return self.verify_with_fusion_auth_token_with_options(request, runtime)

    async def verify_with_fusion_auth_token_async(
        self,
        request: main_models.VerifyWithFusionAuthTokenRequest,
    ) -> main_models.VerifyWithFusionAuthTokenResponse:
        runtime = RuntimeOptions()
        return await self.verify_with_fusion_auth_token_with_options_async(request, runtime)
