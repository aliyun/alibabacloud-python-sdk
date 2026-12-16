# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_aligenieoauth2_1_0 import models as main_models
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
        self._product_id = 'AliGenie'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('aligenie', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def create_playing_list_with_options(
        self,
        tmp_req: main_models.CreatePlayingListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePlayingListResponse:
        tmp_req.validate()
        request = main_models.CreatePlayingListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.device_info):
            request.device_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.device_info, 'DeviceInfo', 'json')
        if not DaraCore.is_null(tmp_req.open_create_playing_list_request):
            request.open_create_playing_list_request_shrink = Utils.array_to_string_with_specified_style(tmp_req.open_create_playing_list_request, 'OpenCreatePlayingListRequest', 'json')
        query = {}
        if not DaraCore.is_null(request.device_info_shrink):
            query['DeviceInfo'] = request.device_info_shrink
        body = {}
        if not DaraCore.is_null(request.open_create_playing_list_request_shrink):
            body['OpenCreatePlayingListRequest'] = request.open_create_playing_list_request_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePlayingList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/content/playing/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePlayingListResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_playing_list_with_options_async(
        self,
        tmp_req: main_models.CreatePlayingListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreatePlayingListResponse:
        tmp_req.validate()
        request = main_models.CreatePlayingListShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.device_info):
            request.device_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.device_info, 'DeviceInfo', 'json')
        if not DaraCore.is_null(tmp_req.open_create_playing_list_request):
            request.open_create_playing_list_request_shrink = Utils.array_to_string_with_specified_style(tmp_req.open_create_playing_list_request, 'OpenCreatePlayingListRequest', 'json')
        query = {}
        if not DaraCore.is_null(request.device_info_shrink):
            query['DeviceInfo'] = request.device_info_shrink
        body = {}
        if not DaraCore.is_null(request.open_create_playing_list_request_shrink):
            body['OpenCreatePlayingListRequest'] = request.open_create_playing_list_request_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'CreatePlayingList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/content/playing/create',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreatePlayingListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_playing_list(
        self,
        request: main_models.CreatePlayingListRequest,
    ) -> main_models.CreatePlayingListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_playing_list_with_options(request, headers, runtime)

    async def create_playing_list_async(
        self,
        request: main_models.CreatePlayingListRequest,
    ) -> main_models.CreatePlayingListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_playing_list_with_options_async(request, headers, runtime)

    def execute_scene_with_options(
        self,
        request: main_models.ExecuteSceneRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteSceneResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.scene_id):
            body['SceneId'] = request.scene_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteScene',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/scene/execute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteSceneResponse(),
            self.call_api(params, req, runtime)
        )

    async def execute_scene_with_options_async(
        self,
        request: main_models.ExecuteSceneRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteSceneResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.scene_id):
            body['SceneId'] = request.scene_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteScene',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/scene/execute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteSceneResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def execute_scene(
        self,
        request: main_models.ExecuteSceneRequest,
    ) -> main_models.ExecuteSceneResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.execute_scene_with_options(request, headers, runtime)

    async def execute_scene_async(
        self,
        request: main_models.ExecuteSceneRequest,
    ) -> main_models.ExecuteSceneResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.execute_scene_with_options_async(request, headers, runtime)

    def execute_smart_home_scene_with_options(
        self,
        request: main_models.ExecuteSmartHomeSceneRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteSmartHomeSceneResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.family_id):
            body['FamilyId'] = request.family_id
        if not DaraCore.is_null(request.scene_id):
            body['SceneId'] = request.scene_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteSmartHomeScene',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/smart_home/scene/execute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteSmartHomeSceneResponse(),
            self.call_api(params, req, runtime)
        )

    async def execute_smart_home_scene_with_options_async(
        self,
        request: main_models.ExecuteSmartHomeSceneRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ExecuteSmartHomeSceneResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.family_id):
            body['FamilyId'] = request.family_id
        if not DaraCore.is_null(request.scene_id):
            body['SceneId'] = request.scene_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'ExecuteSmartHomeScene',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/smart_home/scene/execute',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExecuteSmartHomeSceneResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def execute_smart_home_scene(
        self,
        request: main_models.ExecuteSmartHomeSceneRequest,
    ) -> main_models.ExecuteSmartHomeSceneResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.execute_smart_home_scene_with_options(request, headers, runtime)

    async def execute_smart_home_scene_async(
        self,
        request: main_models.ExecuteSmartHomeSceneRequest,
    ) -> main_models.ExecuteSmartHomeSceneResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.execute_smart_home_scene_with_options_async(request, headers, runtime)

    def get_scene_list_with_options(
        self,
        request: main_models.GetSceneListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSceneListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSceneList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/scene/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSceneListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_scene_list_with_options_async(
        self,
        request: main_models.GetSceneListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSceneListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSceneList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/scene/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSceneListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_scene_list(
        self,
        request: main_models.GetSceneListRequest,
    ) -> main_models.GetSceneListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_scene_list_with_options(request, headers, runtime)

    async def get_scene_list_async(
        self,
        request: main_models.GetSceneListRequest,
    ) -> main_models.GetSceneListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_scene_list_with_options_async(request, headers, runtime)

    def get_smart_home_scene_list_with_options(
        self,
        request: main_models.GetSmartHomeSceneListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSmartHomeSceneListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSmartHomeSceneList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/smart_home/scene/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSmartHomeSceneListResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_smart_home_scene_list_with_options_async(
        self,
        request: main_models.GetSmartHomeSceneListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSmartHomeSceneListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetSmartHomeSceneList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/iot/smart_home/scene/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSmartHomeSceneListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_smart_home_scene_list(
        self,
        request: main_models.GetSmartHomeSceneListRequest,
    ) -> main_models.GetSmartHomeSceneListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_smart_home_scene_list_with_options(request, headers, runtime)

    async def get_smart_home_scene_list_async(
        self,
        request: main_models.GetSmartHomeSceneListRequest,
    ) -> main_models.GetSmartHomeSceneListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_smart_home_scene_list_with_options_async(request, headers, runtime)

    def get_user_basic_info_with_options(
        self,
        request: main_models.GetUserBasicInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUserBasicInfoResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUserBasicInfo',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/users/basic',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserBasicInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_user_basic_info_with_options_async(
        self,
        request: main_models.GetUserBasicInfoRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUserBasicInfoResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUserBasicInfo',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/users/basic',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserBasicInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_user_basic_info(
        self,
        request: main_models.GetUserBasicInfoRequest,
    ) -> main_models.GetUserBasicInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_user_basic_info_with_options(request, headers, runtime)

    async def get_user_basic_info_async(
        self,
        request: main_models.GetUserBasicInfoRequest,
    ) -> main_models.GetUserBasicInfoResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_user_basic_info_with_options_async(request, headers, runtime)

    def get_user_phone_with_options(
        self,
        request: main_models.GetUserPhoneRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUserPhoneResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUserPhone',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/user/profile/phone',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserPhoneResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_user_phone_with_options_async(
        self,
        request: main_models.GetUserPhoneRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetUserPhoneResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetUserPhone',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/user/profile/phone',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetUserPhoneResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_user_phone(
        self,
        request: main_models.GetUserPhoneRequest,
    ) -> main_models.GetUserPhoneResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_user_phone_with_options(request, headers, runtime)

    async def get_user_phone_async(
        self,
        request: main_models.GetUserPhoneRequest,
    ) -> main_models.GetUserPhoneResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_user_phone_with_options_async(request, headers, runtime)

    def o_auth_2revocation_endpoint_with_options(
        self,
        request: main_models.OAuth2RevocationEndpointRequest,
        headers: main_models.OAuth2RevocationEndpointHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.OAuth2RevocationEndpointResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.token):
            body['Token'] = request.token
        if not DaraCore.is_null(request.token_type_hint):
            body['TokenTypeHint'] = request.token_type_hint
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.x_acs_aligenie_access_token):
            real_headers['x-acs-aligenie-access-token'] = str(headers.x_acs_aligenie_access_token)
        if not DaraCore.is_null(headers.authorization):
            real_headers['Authorization'] = str(headers.authorization)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OAuth2RevocationEndpoint',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/revoke',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OAuth2RevocationEndpointResponse(),
            self.call_api(params, req, runtime)
        )

    async def o_auth_2revocation_endpoint_with_options_async(
        self,
        request: main_models.OAuth2RevocationEndpointRequest,
        headers: main_models.OAuth2RevocationEndpointHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.OAuth2RevocationEndpointResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.token):
            body['Token'] = request.token
        if not DaraCore.is_null(request.token_type_hint):
            body['TokenTypeHint'] = request.token_type_hint
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.x_acs_aligenie_access_token):
            real_headers['x-acs-aligenie-access-token'] = str(headers.x_acs_aligenie_access_token)
        if not DaraCore.is_null(headers.authorization):
            real_headers['Authorization'] = str(headers.authorization)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OAuth2RevocationEndpoint',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/revoke',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OAuth2RevocationEndpointResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def o_auth_2revocation_endpoint(
        self,
        request: main_models.OAuth2RevocationEndpointRequest,
    ) -> main_models.OAuth2RevocationEndpointResponse:
        runtime = RuntimeOptions()
        headers = main_models.OAuth2RevocationEndpointHeaders()
        return self.o_auth_2revocation_endpoint_with_options(request, headers, runtime)

    async def o_auth_2revocation_endpoint_async(
        self,
        request: main_models.OAuth2RevocationEndpointRequest,
    ) -> main_models.OAuth2RevocationEndpointResponse:
        runtime = RuntimeOptions()
        headers = main_models.OAuth2RevocationEndpointHeaders()
        return await self.o_auth_2revocation_endpoint_with_options_async(request, headers, runtime)

    def o_auth_2token_endpoint_with_options(
        self,
        request: main_models.OAuth2TokenEndpointRequest,
        headers: main_models.OAuth2TokenEndpointHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.OAuth2TokenEndpointResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.grant_type):
            body['GrantType'] = request.grant_type
        if not DaraCore.is_null(request.redirect_uri):
            body['RedirectUri'] = request.redirect_uri
        if not DaraCore.is_null(request.refresh_token):
            body['RefreshToken'] = request.refresh_token
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.x_acs_aligenie_access_token):
            real_headers['x-acs-aligenie-access-token'] = str(headers.x_acs_aligenie_access_token)
        if not DaraCore.is_null(headers.authorization):
            real_headers['Authorization'] = str(headers.authorization)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OAuth2TokenEndpoint',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/token',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OAuth2TokenEndpointResponse(),
            self.call_api(params, req, runtime)
        )

    async def o_auth_2token_endpoint_with_options_async(
        self,
        request: main_models.OAuth2TokenEndpointRequest,
        headers: main_models.OAuth2TokenEndpointHeaders,
        runtime: RuntimeOptions,
    ) -> main_models.OAuth2TokenEndpointResponse:
        request.validate()
        body = {}
        if not DaraCore.is_null(request.code):
            body['Code'] = request.code
        if not DaraCore.is_null(request.grant_type):
            body['GrantType'] = request.grant_type
        if not DaraCore.is_null(request.redirect_uri):
            body['RedirectUri'] = request.redirect_uri
        if not DaraCore.is_null(request.refresh_token):
            body['RefreshToken'] = request.refresh_token
        real_headers = {}
        if not DaraCore.is_null(headers.common_headers):
            real_headers = headers.common_headers
        if not DaraCore.is_null(headers.x_acs_aligenie_access_token):
            real_headers['x-acs-aligenie-access-token'] = str(headers.x_acs_aligenie_access_token)
        if not DaraCore.is_null(headers.authorization):
            real_headers['Authorization'] = str(headers.authorization)
        req = open_api_util_models.OpenApiRequest(
            headers = real_headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'OAuth2TokenEndpoint',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/token',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OAuth2TokenEndpointResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def o_auth_2token_endpoint(
        self,
        request: main_models.OAuth2TokenEndpointRequest,
    ) -> main_models.OAuth2TokenEndpointResponse:
        runtime = RuntimeOptions()
        headers = main_models.OAuth2TokenEndpointHeaders()
        return self.o_auth_2token_endpoint_with_options(request, headers, runtime)

    async def o_auth_2token_endpoint_async(
        self,
        request: main_models.OAuth2TokenEndpointRequest,
    ) -> main_models.OAuth2TokenEndpointResponse:
        runtime = RuntimeOptions()
        headers = main_models.OAuth2TokenEndpointHeaders()
        return await self.o_auth_2token_endpoint_with_options_async(request, headers, runtime)

    def push_device_notification_with_options(
        self,
        tmp_req: main_models.PushDeviceNotificationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PushDeviceNotificationResponse:
        tmp_req.validate()
        request = main_models.PushDeviceNotificationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tenant_info):
            request.tenant_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.tenant_info, 'TenantInfo', 'json')
        if not DaraCore.is_null(tmp_req.body):
            request.body_shrink = Utils.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        body = {}
        if not DaraCore.is_null(request.tenant_info_shrink):
            body['TenantInfo'] = request.tenant_info_shrink
        if not DaraCore.is_null(request.body_shrink):
            body['body'] = request.body_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PushDeviceNotification',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/device/notification/push',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PushDeviceNotificationResponse(),
            self.call_api(params, req, runtime)
        )

    async def push_device_notification_with_options_async(
        self,
        tmp_req: main_models.PushDeviceNotificationRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.PushDeviceNotificationResponse:
        tmp_req.validate()
        request = main_models.PushDeviceNotificationShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.tenant_info):
            request.tenant_info_shrink = Utils.array_to_string_with_specified_style(tmp_req.tenant_info, 'TenantInfo', 'json')
        if not DaraCore.is_null(tmp_req.body):
            request.body_shrink = Utils.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        body = {}
        if not DaraCore.is_null(request.tenant_info_shrink):
            body['TenantInfo'] = request.tenant_info_shrink
        if not DaraCore.is_null(request.body_shrink):
            body['body'] = request.body_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(body)
        )
        params = open_api_util_models.Params(
            action = 'PushDeviceNotification',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/device/notification/push',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.PushDeviceNotificationResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def push_device_notification(
        self,
        request: main_models.PushDeviceNotificationRequest,
    ) -> main_models.PushDeviceNotificationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.push_device_notification_with_options(request, headers, runtime)

    async def push_device_notification_async(
        self,
        request: main_models.PushDeviceNotificationRequest,
    ) -> main_models.PushDeviceNotificationResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.push_device_notification_with_options_async(request, headers, runtime)

    def query_device_list_with_options(
        self,
        request: main_models.QueryDeviceListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryDeviceListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'QueryDeviceList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/device/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDeviceListResponse(),
            self.call_api(params, req, runtime)
        )

    async def query_device_list_with_options_async(
        self,
        request: main_models.QueryDeviceListRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.QueryDeviceListResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'QueryDeviceList',
            version = 'oauth2_1.0',
            protocol = 'HTTPS',
            pathname = f'/v1.0/oauth2/device/list',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.QueryDeviceListResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def query_device_list(
        self,
        request: main_models.QueryDeviceListRequest,
    ) -> main_models.QueryDeviceListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.query_device_list_with_options(request, headers, runtime)

    async def query_device_list_async(
        self,
        request: main_models.QueryDeviceListRequest,
    ) -> main_models.QueryDeviceListResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.query_device_list_with_options_async(request, headers, runtime)
