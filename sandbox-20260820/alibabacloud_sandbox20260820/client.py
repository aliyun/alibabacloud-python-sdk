# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_sandbox20260820 import models as main_models
from alibabacloud_tea_openapi import utils_models as open_api_util_models
from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi.utils import Utils
from darabonba.core import DaraCore as DaraCore
from darabonba.runtime import RuntimeOptions
from darabonba.url import Url as DaraURL

"""
"""
class Client(OpenApiClient):

    def __init__(
        self,
        config: open_api_util_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'Sandbox'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self.check_config(config)
        self._endpoint = self.get_endpoint('sandbox', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def create_api_key_with_options(
        self,
        request: main_models.CreateApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_api_key_with_options_async(
        self,
        request: main_models.CreateApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_api_key(
        self,
        request: main_models.CreateApiKeyRequest,
    ) -> main_models.CreateApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_api_key_with_options(request, headers, runtime)

    async def create_api_key_async(
        self,
        request: main_models.CreateApiKeyRequest,
    ) -> main_models.CreateApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_api_key_with_options_async(request, headers, runtime)

    def create_custom_domain_with_options(
        self,
        request: main_models.CreateCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCustomDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_custom_domain_with_options_async(
        self,
        request: main_models.CreateCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateCustomDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_custom_domain(
        self,
        request: main_models.CreateCustomDomainRequest,
    ) -> main_models.CreateCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_custom_domain_with_options(request, headers, runtime)

    async def create_custom_domain_async(
        self,
        request: main_models.CreateCustomDomainRequest,
    ) -> main_models.CreateCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_custom_domain_with_options_async(request, headers, runtime)

    def create_snapshot_with_options(
        self,
        request: main_models.CreateSnapshotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSnapshotResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSnapshot',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSnapshotResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_snapshot_with_options_async(
        self,
        request: main_models.CreateSnapshotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateSnapshotResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateSnapshot',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateSnapshotResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_snapshot(
        self,
        request: main_models.CreateSnapshotRequest,
    ) -> main_models.CreateSnapshotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_snapshot_with_options(request, headers, runtime)

    async def create_snapshot_async(
        self,
        request: main_models.CreateSnapshotRequest,
    ) -> main_models.CreateSnapshotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_snapshot_with_options_async(request, headers, runtime)

    def create_team_with_options(
        self,
        request: main_models.CreateTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTeamResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_team_with_options_async(
        self,
        request: main_models.CreateTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTeamResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_team(
        self,
        request: main_models.CreateTeamRequest,
    ) -> main_models.CreateTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_team_with_options(request, headers, runtime)

    async def create_team_async(
        self,
        request: main_models.CreateTeamRequest,
    ) -> main_models.CreateTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_team_with_options_async(request, headers, runtime)

    def create_template_with_options(
        self,
        request: main_models.CreateTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTemplateResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_template_with_options_async(
        self,
        request: main_models.CreateTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTemplateResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_template(
        self,
        request: main_models.CreateTemplateRequest,
    ) -> main_models.CreateTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_template_with_options(request, headers, runtime)

    async def create_template_async(
        self,
        request: main_models.CreateTemplateRequest,
    ) -> main_models.CreateTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_template_with_options_async(request, headers, runtime)

    def create_template_cache_with_options(
        self,
        request: main_models.CreateTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTemplateCacheResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTemplateCacheResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_template_cache_with_options_async(
        self,
        request: main_models.CreateTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateTemplateCacheResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateTemplateCacheResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_template_cache(
        self,
        request: main_models.CreateTemplateCacheRequest,
    ) -> main_models.CreateTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_template_cache_with_options(request, headers, runtime)

    async def create_template_cache_async(
        self,
        request: main_models.CreateTemplateCacheRequest,
    ) -> main_models.CreateTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_template_cache_with_options_async(request, headers, runtime)

    def create_volume_with_options(
        self,
        request: main_models.CreateVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateVolumeResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVolumeResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_volume_with_options_async(
        self,
        request: main_models.CreateVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateVolumeResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateVolumeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_volume(
        self,
        request: main_models.CreateVolumeRequest,
    ) -> main_models.CreateVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_volume_with_options(request, headers, runtime)

    async def create_volume_async(
        self,
        request: main_models.CreateVolumeRequest,
    ) -> main_models.CreateVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_volume_with_options_async(request, headers, runtime)

    def create_warm_pool_with_options(
        self,
        team_id: str,
        request: main_models.CreateWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWarmPoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_warm_pool_with_options_async(
        self,
        team_id: str,
        request: main_models.CreateWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.CreateWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'CreateWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools',
            method = 'POST',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateWarmPoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_warm_pool(
        self,
        team_id: str,
        request: main_models.CreateWarmPoolRequest,
    ) -> main_models.CreateWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.create_warm_pool_with_options(team_id, request, headers, runtime)

    async def create_warm_pool_async(
        self,
        team_id: str,
        request: main_models.CreateWarmPoolRequest,
    ) -> main_models.CreateWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.create_warm_pool_with_options_async(team_id, request, headers, runtime)

    def delete_api_key_with_options(
        self,
        api_key_id: str,
        request: main_models.DeleteApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_api_key_with_options_async(
        self,
        api_key_id: str,
        request: main_models.DeleteApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_api_key(
        self,
        api_key_id: str,
        request: main_models.DeleteApiKeyRequest,
    ) -> main_models.DeleteApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_api_key_with_options(api_key_id, request, headers, runtime)

    async def delete_api_key_async(
        self,
        api_key_id: str,
        request: main_models.DeleteApiKeyRequest,
    ) -> main_models.DeleteApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_api_key_with_options_async(api_key_id, request, headers, runtime)

    def delete_custom_domain_with_options(
        self,
        domain_name: str,
        request: main_models.DeleteCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains/{DaraURL.percent_encode(domain_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCustomDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_custom_domain_with_options_async(
        self,
        domain_name: str,
        request: main_models.DeleteCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains/{DaraURL.percent_encode(domain_name)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteCustomDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_custom_domain(
        self,
        domain_name: str,
        request: main_models.DeleteCustomDomainRequest,
    ) -> main_models.DeleteCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_custom_domain_with_options(domain_name, request, headers, runtime)

    async def delete_custom_domain_async(
        self,
        domain_name: str,
        request: main_models.DeleteCustomDomainRequest,
    ) -> main_models.DeleteCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_custom_domain_with_options_async(domain_name, request, headers, runtime)

    def delete_quota_with_options(
        self,
        request: main_models.DeleteQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tag_value):
            query['tagValue'] = request.tag_value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas/tag',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_quota_with_options_async(
        self,
        request: main_models.DeleteQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tag_value):
            query['tagValue'] = request.tag_value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas/tag',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_quota(
        self,
        request: main_models.DeleteQuotaRequest,
    ) -> main_models.DeleteQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_quota_with_options(request, headers, runtime)

    async def delete_quota_async(
        self,
        request: main_models.DeleteQuotaRequest,
    ) -> main_models.DeleteQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_quota_with_options_async(request, headers, runtime)

    def delete_snapshot_with_options(
        self,
        snapshot_id: str,
        request: main_models.DeleteSnapshotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSnapshotResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSnapshot',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots/{DaraURL.percent_encode(snapshot_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSnapshotResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_snapshot_with_options_async(
        self,
        snapshot_id: str,
        request: main_models.DeleteSnapshotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteSnapshotResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteSnapshot',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots/{DaraURL.percent_encode(snapshot_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteSnapshotResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_snapshot(
        self,
        snapshot_id: str,
        request: main_models.DeleteSnapshotRequest,
    ) -> main_models.DeleteSnapshotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_snapshot_with_options(snapshot_id, request, headers, runtime)

    async def delete_snapshot_async(
        self,
        snapshot_id: str,
        request: main_models.DeleteSnapshotRequest,
    ) -> main_models.DeleteSnapshotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_snapshot_with_options_async(snapshot_id, request, headers, runtime)

    def delete_team_with_options(
        self,
        team_id: str,
        request: main_models.DeleteTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTeamResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_team_with_options_async(
        self,
        team_id: str,
        request: main_models.DeleteTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTeamResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_team(
        self,
        team_id: str,
        request: main_models.DeleteTeamRequest,
    ) -> main_models.DeleteTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_team_with_options(team_id, request, headers, runtime)

    async def delete_team_async(
        self,
        team_id: str,
        request: main_models.DeleteTeamRequest,
    ) -> main_models.DeleteTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_team_with_options_async(team_id, request, headers, runtime)

    def delete_template_with_options(
        self,
        template_id: str,
        request: main_models.DeleteTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates/{DaraURL.percent_encode(template_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_template_with_options_async(
        self,
        template_id: str,
        request: main_models.DeleteTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates/{DaraURL.percent_encode(template_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_template(
        self,
        template_id: str,
        request: main_models.DeleteTemplateRequest,
    ) -> main_models.DeleteTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_template_with_options(template_id, request, headers, runtime)

    async def delete_template_async(
        self,
        template_id: str,
        request: main_models.DeleteTemplateRequest,
    ) -> main_models.DeleteTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_template_with_options_async(template_id, request, headers, runtime)

    def delete_template_cache_with_options(
        self,
        template_id: str,
        request: main_models.DeleteTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTemplateCacheResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches/{DaraURL.percent_encode(template_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTemplateCacheResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_template_cache_with_options_async(
        self,
        template_id: str,
        request: main_models.DeleteTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteTemplateCacheResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches/{DaraURL.percent_encode(template_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteTemplateCacheResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_template_cache(
        self,
        template_id: str,
        request: main_models.DeleteTemplateCacheRequest,
    ) -> main_models.DeleteTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_template_cache_with_options(template_id, request, headers, runtime)

    async def delete_template_cache_async(
        self,
        template_id: str,
        request: main_models.DeleteTemplateCacheRequest,
    ) -> main_models.DeleteTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_template_cache_with_options_async(template_id, request, headers, runtime)

    def delete_volume_with_options(
        self,
        volume_id: str,
        request: main_models.DeleteVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes/{DaraURL.percent_encode(volume_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVolumeResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_volume_with_options_async(
        self,
        volume_id: str,
        request: main_models.DeleteVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes/{DaraURL.percent_encode(volume_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteVolumeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_volume(
        self,
        volume_id: str,
        request: main_models.DeleteVolumeRequest,
    ) -> main_models.DeleteVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_volume_with_options(volume_id, request, headers, runtime)

    async def delete_volume_async(
        self,
        volume_id: str,
        request: main_models.DeleteVolumeRequest,
    ) -> main_models.DeleteVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_volume_with_options_async(volume_id, request, headers, runtime)

    def delete_warm_pool_with_options(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DeleteWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools/{DaraURL.percent_encode(template_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'none'
        )
        return DaraCore.from_map(
            main_models.DeleteWarmPoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_warm_pool_with_options_async(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DeleteWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DeleteWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DeleteWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools/{DaraURL.percent_encode(template_id)}',
            method = 'DELETE',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'none'
        )
        return DaraCore.from_map(
            main_models.DeleteWarmPoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_warm_pool(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DeleteWarmPoolRequest,
    ) -> main_models.DeleteWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.delete_warm_pool_with_options(team_id, template_id, request, headers, runtime)

    async def delete_warm_pool_async(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DeleteWarmPoolRequest,
    ) -> main_models.DeleteWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.delete_warm_pool_with_options_async(team_id, template_id, request, headers, runtime)

    def describe_api_key_with_options(
        self,
        api_key_id: str,
        request: main_models.DescribeApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_api_key_with_options_async(
        self,
        api_key_id: str,
        request: main_models.DescribeApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_api_key(
        self,
        api_key_id: str,
        request: main_models.DescribeApiKeyRequest,
    ) -> main_models.DescribeApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_api_key_with_options(api_key_id, request, headers, runtime)

    async def describe_api_key_async(
        self,
        api_key_id: str,
        request: main_models.DescribeApiKeyRequest,
    ) -> main_models.DescribeApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_api_key_with_options_async(api_key_id, request, headers, runtime)

    def describe_quota_with_options(
        self,
        request: main_models.DescribeQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tag_value):
            query['tagValue'] = request.tag_value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas/tag',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_quota_with_options_async(
        self,
        request: main_models.DescribeQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.tag_value):
            query['tagValue'] = request.tag_value
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas/tag',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_quota(
        self,
        request: main_models.DescribeQuotaRequest,
    ) -> main_models.DescribeQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_quota_with_options(request, headers, runtime)

    async def describe_quota_async(
        self,
        request: main_models.DescribeQuotaRequest,
    ) -> main_models.DescribeQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_quota_with_options_async(request, headers, runtime)

    def describe_template_cache_with_options(
        self,
        template_id: str,
        request: main_models.DescribeTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTemplateCacheResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches/{DaraURL.percent_encode(template_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTemplateCacheResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_template_cache_with_options_async(
        self,
        template_id: str,
        request: main_models.DescribeTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTemplateCacheResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches/{DaraURL.percent_encode(template_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTemplateCacheResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_template_cache(
        self,
        template_id: str,
        request: main_models.DescribeTemplateCacheRequest,
    ) -> main_models.DescribeTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_template_cache_with_options(template_id, request, headers, runtime)

    async def describe_template_cache_async(
        self,
        template_id: str,
        request: main_models.DescribeTemplateCacheRequest,
    ) -> main_models.DescribeTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_template_cache_with_options_async(template_id, request, headers, runtime)

    def describe_warm_pool_with_options(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DescribeWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools/{DaraURL.percent_encode(template_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWarmPoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_warm_pool_with_options_async(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DescribeWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.DescribeWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'DescribeWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools/{DaraURL.percent_encode(template_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeWarmPoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_warm_pool(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DescribeWarmPoolRequest,
    ) -> main_models.DescribeWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.describe_warm_pool_with_options(team_id, template_id, request, headers, runtime)

    async def describe_warm_pool_async(
        self,
        team_id: str,
        template_id: str,
        request: main_models.DescribeWarmPoolRequest,
    ) -> main_models.DescribeWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.describe_warm_pool_with_options_async(team_id, template_id, request, headers, runtime)

    def get_custom_domain_with_options(
        self,
        domain_name: str,
        request: main_models.GetCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains/{DaraURL.percent_encode(domain_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_custom_domain_with_options_async(
        self,
        domain_name: str,
        request: main_models.GetCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains/{DaraURL.percent_encode(domain_name)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetCustomDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_custom_domain(
        self,
        domain_name: str,
        request: main_models.GetCustomDomainRequest,
    ) -> main_models.GetCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_custom_domain_with_options(domain_name, request, headers, runtime)

    async def get_custom_domain_async(
        self,
        domain_name: str,
        request: main_models.GetCustomDomainRequest,
    ) -> main_models.GetCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_custom_domain_with_options_async(domain_name, request, headers, runtime)

    def get_metric_data_with_options(
        self,
        tmp_req: main_models.GetMetricDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMetricDataResponse:
        tmp_req.validate()
        request = main_models.GetMetricDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.group_by):
            request.group_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.group_by, 'groupBy', 'json')
        if not DaraCore.is_null(tmp_req.metric_names):
            request.metric_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.metric_names, 'metricNames', 'json')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.group_by_shrink):
            query['groupBy'] = request.group_by_shrink
        if not DaraCore.is_null(request.metric_names_shrink):
            query['metricNames'] = request.metric_names_shrink
        if not DaraCore.is_null(request.period):
            query['period'] = request.period
        if not DaraCore.is_null(request.sandbox_id):
            query['sandboxID'] = request.sandbox_id
        if not DaraCore.is_null(request.sandbox_plan):
            query['sandboxPlan'] = request.sandbox_plan
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.template_id):
            query['templateID'] = request.template_id
        if not DaraCore.is_null(request.time):
            query['time'] = request.time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMetricData',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/metrics',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMetricDataResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_metric_data_with_options_async(
        self,
        tmp_req: main_models.GetMetricDataRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetMetricDataResponse:
        tmp_req.validate()
        request = main_models.GetMetricDataShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.group_by):
            request.group_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.group_by, 'groupBy', 'json')
        if not DaraCore.is_null(tmp_req.metric_names):
            request.metric_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.metric_names, 'metricNames', 'json')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.group_by_shrink):
            query['groupBy'] = request.group_by_shrink
        if not DaraCore.is_null(request.metric_names_shrink):
            query['metricNames'] = request.metric_names_shrink
        if not DaraCore.is_null(request.period):
            query['period'] = request.period
        if not DaraCore.is_null(request.sandbox_id):
            query['sandboxID'] = request.sandbox_id
        if not DaraCore.is_null(request.sandbox_plan):
            query['sandboxPlan'] = request.sandbox_plan
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.template_id):
            query['templateID'] = request.template_id
        if not DaraCore.is_null(request.time):
            query['time'] = request.time
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetMetricData',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/metrics',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetMetricDataResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_metric_data(
        self,
        request: main_models.GetMetricDataRequest,
    ) -> main_models.GetMetricDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_metric_data_with_options(request, headers, runtime)

    async def get_metric_data_async(
        self,
        request: main_models.GetMetricDataRequest,
    ) -> main_models.GetMetricDataResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_metric_data_with_options_async(request, headers, runtime)

    def get_resource_usage_with_options(
        self,
        tmp_req: main_models.GetResourceUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceUsageResponse:
        tmp_req.validate()
        request = main_models.GetResourceUsageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.group_by):
            request.group_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.group_by, 'groupBy', 'json')
        if not DaraCore.is_null(tmp_req.usage_names):
            request.usage_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.usage_names, 'usageNames', 'json')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['granularity'] = request.granularity
        if not DaraCore.is_null(request.group_by_shrink):
            query['groupBy'] = request.group_by_shrink
        if not DaraCore.is_null(request.sandbox_plan):
            query['sandboxPlan'] = request.sandbox_plan
        if not DaraCore.is_null(request.snapshot_id):
            query['snapshotID'] = request.snapshot_id
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.template_id):
            query['templateID'] = request.template_id
        if not DaraCore.is_null(request.usage_names_shrink):
            query['usageNames'] = request.usage_names_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceUsage',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/resource-usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceUsageResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_resource_usage_with_options_async(
        self,
        tmp_req: main_models.GetResourceUsageRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetResourceUsageResponse:
        tmp_req.validate()
        request = main_models.GetResourceUsageShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.group_by):
            request.group_by_shrink = Utils.array_to_string_with_specified_style(tmp_req.group_by, 'groupBy', 'json')
        if not DaraCore.is_null(tmp_req.usage_names):
            request.usage_names_shrink = Utils.array_to_string_with_specified_style(tmp_req.usage_names, 'usageNames', 'json')
        query = {}
        if not DaraCore.is_null(request.end_time):
            query['endTime'] = request.end_time
        if not DaraCore.is_null(request.granularity):
            query['granularity'] = request.granularity
        if not DaraCore.is_null(request.group_by_shrink):
            query['groupBy'] = request.group_by_shrink
        if not DaraCore.is_null(request.sandbox_plan):
            query['sandboxPlan'] = request.sandbox_plan
        if not DaraCore.is_null(request.snapshot_id):
            query['snapshotID'] = request.snapshot_id
        if not DaraCore.is_null(request.start_time):
            query['startTime'] = request.start_time
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.template_id):
            query['templateID'] = request.template_id
        if not DaraCore.is_null(request.usage_names_shrink):
            query['usageNames'] = request.usage_names_shrink
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetResourceUsage',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/resource-usage',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetResourceUsageResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_resource_usage(
        self,
        request: main_models.GetResourceUsageRequest,
    ) -> main_models.GetResourceUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_resource_usage_with_options(request, headers, runtime)

    async def get_resource_usage_async(
        self,
        request: main_models.GetResourceUsageRequest,
    ) -> main_models.GetResourceUsageResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_resource_usage_with_options_async(request, headers, runtime)

    def get_snapshot_with_options(
        self,
        snapshot_id: str,
        request: main_models.GetSnapshotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSnapshotResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSnapshot',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots/{DaraURL.percent_encode(snapshot_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSnapshotResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_snapshot_with_options_async(
        self,
        snapshot_id: str,
        request: main_models.GetSnapshotRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetSnapshotResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetSnapshot',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots/{DaraURL.percent_encode(snapshot_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetSnapshotResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_snapshot(
        self,
        snapshot_id: str,
        request: main_models.GetSnapshotRequest,
    ) -> main_models.GetSnapshotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_snapshot_with_options(snapshot_id, request, headers, runtime)

    async def get_snapshot_async(
        self,
        snapshot_id: str,
        request: main_models.GetSnapshotRequest,
    ) -> main_models.GetSnapshotResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_snapshot_with_options_async(snapshot_id, request, headers, runtime)

    def get_team_with_options(
        self,
        team_id: str,
        request: main_models.GetTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTeamResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_team_with_options_async(
        self,
        team_id: str,
        request: main_models.GetTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'GetTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetTeamResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_team(
        self,
        team_id: str,
        request: main_models.GetTeamRequest,
    ) -> main_models.GetTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_team_with_options(team_id, request, headers, runtime)

    async def get_team_async(
        self,
        team_id: str,
        request: main_models.GetTeamRequest,
    ) -> main_models.GetTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_team_with_options_async(team_id, request, headers, runtime)

    def get_template_with_options(
        self,
        template_id: str,
        request: main_models.GetTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates/{DaraURL.percent_encode(template_id)}',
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
        template_id: str,
        request: main_models.GetTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates/{DaraURL.percent_encode(template_id)}',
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
        template_id: str,
        request: main_models.GetTemplateRequest,
    ) -> main_models.GetTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_template_with_options(template_id, request, headers, runtime)

    async def get_template_async(
        self,
        template_id: str,
        request: main_models.GetTemplateRequest,
    ) -> main_models.GetTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_template_with_options_async(template_id, request, headers, runtime)

    def get_volume_with_options(
        self,
        volume_id: str,
        request: main_models.GetVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes/{DaraURL.percent_encode(volume_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVolumeResponse(),
            self.call_api(params, req, runtime)
        )

    async def get_volume_with_options_async(
        self,
        volume_id: str,
        request: main_models.GetVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.GetVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'GetVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes/{DaraURL.percent_encode(volume_id)}',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.GetVolumeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def get_volume(
        self,
        volume_id: str,
        request: main_models.GetVolumeRequest,
    ) -> main_models.GetVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.get_volume_with_options(volume_id, request, headers, runtime)

    async def get_volume_async(
        self,
        volume_id: str,
        request: main_models.GetVolumeRequest,
    ) -> main_models.GetVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.get_volume_with_options_async(volume_id, request, headers, runtime)

    def list_api_keys_with_options(
        self,
        request: main_models.ListApiKeysRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListApiKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key_name):
            query['apiKeyName'] = request.api_key_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.user_id):
            query['userID'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApiKeys',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListApiKeysResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_api_keys_with_options_async(
        self,
        request: main_models.ListApiKeysRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListApiKeysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.api_key_name):
            query['apiKeyName'] = request.api_key_name
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.user_id):
            query['userID'] = request.user_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListApiKeys',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListApiKeysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_api_keys(
        self,
        request: main_models.ListApiKeysRequest,
    ) -> main_models.ListApiKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_api_keys_with_options(request, headers, runtime)

    async def list_api_keys_async(
        self,
        request: main_models.ListApiKeysRequest,
    ) -> main_models.ListApiKeysResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_api_keys_with_options_async(request, headers, runtime)

    def list_custom_domains_with_options(
        self,
        request: main_models.ListCustomDomainsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCustomDomainsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCustomDomains',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCustomDomainsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_custom_domains_with_options_async(
        self,
        request: main_models.ListCustomDomainsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListCustomDomainsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListCustomDomains',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListCustomDomainsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_custom_domains(
        self,
        request: main_models.ListCustomDomainsRequest,
    ) -> main_models.ListCustomDomainsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_custom_domains_with_options(request, headers, runtime)

    async def list_custom_domains_async(
        self,
        request: main_models.ListCustomDomainsRequest,
    ) -> main_models.ListCustomDomainsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_custom_domains_with_options_async(request, headers, runtime)

    def list_quota_with_options(
        self,
        request: main_models.ListQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_quota_with_options_async(
        self,
        request: main_models.ListQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListQuotaResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_quota(
        self,
        request: main_models.ListQuotaRequest,
    ) -> main_models.ListQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_quota_with_options(request, headers, runtime)

    async def list_quota_async(
        self,
        request: main_models.ListQuotaRequest,
    ) -> main_models.ListQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_quota_with_options_async(request, headers, runtime)

    def list_snapshots_with_options(
        self,
        tmp_req: main_models.ListSnapshotsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSnapshotsResponse:
        tmp_req.validate()
        request = main_models.ListSnapshotsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_tags):
            request.resource_tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_tags, 'resourceTags', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_tags_shrink):
            query['resourceTags'] = request.resource_tags_shrink
        if not DaraCore.is_null(request.sandbox_id):
            query['sandboxID'] = request.sandbox_id
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSnapshots',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSnapshotsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_snapshots_with_options_async(
        self,
        tmp_req: main_models.ListSnapshotsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListSnapshotsResponse:
        tmp_req.validate()
        request = main_models.ListSnapshotsShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_tags):
            request.resource_tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_tags, 'resourceTags', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.name):
            query['name'] = request.name
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.resource_tags_shrink):
            query['resourceTags'] = request.resource_tags_shrink
        if not DaraCore.is_null(request.sandbox_id):
            query['sandboxID'] = request.sandbox_id
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListSnapshots',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/snapshots',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListSnapshotsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_snapshots(
        self,
        request: main_models.ListSnapshotsRequest,
    ) -> main_models.ListSnapshotsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_snapshots_with_options(request, headers, runtime)

    async def list_snapshots_async(
        self,
        request: main_models.ListSnapshotsRequest,
    ) -> main_models.ListSnapshotsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_snapshots_with_options_async(request, headers, runtime)

    def list_teams_with_options(
        self,
        request: main_models.ListTeamsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTeamsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.plan):
            query['plan'] = request.plan
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.team_name):
            query['teamName'] = request.team_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTeams',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTeamsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_teams_with_options_async(
        self,
        request: main_models.ListTeamsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTeamsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['pageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['pageSize'] = request.page_size
        if not DaraCore.is_null(request.plan):
            query['plan'] = request.plan
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.team_name):
            query['teamName'] = request.team_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTeams',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTeamsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_teams(
        self,
        request: main_models.ListTeamsRequest,
    ) -> main_models.ListTeamsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_teams_with_options(request, headers, runtime)

    async def list_teams_async(
        self,
        request: main_models.ListTeamsRequest,
    ) -> main_models.ListTeamsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_teams_with_options_async(request, headers, runtime)

    def list_template_cache_with_options(
        self,
        request: main_models.ListTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTemplateCacheResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.template_id):
            query['templateID'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTemplateCacheResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_template_cache_with_options_async(
        self,
        request: main_models.ListTemplateCacheRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTemplateCacheResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.template_id):
            query['templateID'] = request.template_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTemplateCache',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/template-caches',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTemplateCacheResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_template_cache(
        self,
        request: main_models.ListTemplateCacheRequest,
    ) -> main_models.ListTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_template_cache_with_options(request, headers, runtime)

    async def list_template_cache_async(
        self,
        request: main_models.ListTemplateCacheRequest,
    ) -> main_models.ListTemplateCacheResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_template_cache_with_options_async(request, headers, runtime)

    def list_templates_with_options(
        self,
        tmp_req: main_models.ListTemplatesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_tags):
            request.resource_tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_tags, 'resourceTags', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_tags_shrink):
            query['resourceTags'] = request.resource_tags_shrink
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTemplates',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTemplatesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_templates_with_options_async(
        self,
        tmp_req: main_models.ListTemplatesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListTemplatesResponse:
        tmp_req.validate()
        request = main_models.ListTemplatesShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.resource_tags):
            request.resource_tags_shrink = Utils.array_to_string_with_specified_style(tmp_req.resource_tags, 'resourceTags', 'json')
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_tags_shrink):
            query['resourceTags'] = request.resource_tags_shrink
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTemplates',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTemplatesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_templates(
        self,
        request: main_models.ListTemplatesRequest,
    ) -> main_models.ListTemplatesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_templates_with_options(request, headers, runtime)

    async def list_templates_async(
        self,
        request: main_models.ListTemplatesRequest,
    ) -> main_models.ListTemplatesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_templates_with_options_async(request, headers, runtime)

    def list_volumes_with_options(
        self,
        request: main_models.ListVolumesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListVolumesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.storage_class):
            query['storageClass'] = request.storage_class
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.user_id):
            query['userID'] = request.user_id
        if not DaraCore.is_null(request.volume_name):
            query['volumeName'] = request.volume_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVolumes',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVolumesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_volumes_with_options_async(
        self,
        request: main_models.ListVolumesRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListVolumesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        if not DaraCore.is_null(request.resource_group_id):
            query['resourceGroupID'] = request.resource_group_id
        if not DaraCore.is_null(request.status):
            query['status'] = request.status
        if not DaraCore.is_null(request.storage_class):
            query['storageClass'] = request.storage_class
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        if not DaraCore.is_null(request.user_id):
            query['userID'] = request.user_id
        if not DaraCore.is_null(request.volume_name):
            query['volumeName'] = request.volume_name
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListVolumes',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListVolumesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_volumes(
        self,
        request: main_models.ListVolumesRequest,
    ) -> main_models.ListVolumesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_volumes_with_options(request, headers, runtime)

    async def list_volumes_async(
        self,
        request: main_models.ListVolumesRequest,
    ) -> main_models.ListVolumesResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_volumes_with_options_async(request, headers, runtime)

    def list_warm_pools_with_options(
        self,
        team_id: str,
        request: main_models.ListWarmPoolsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWarmPoolsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWarmPools',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWarmPoolsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_warm_pools_with_options_async(
        self,
        team_id: str,
        request: main_models.ListWarmPoolsRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ListWarmPoolsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.max_results):
            query['maxResults'] = request.max_results
        if not DaraCore.is_null(request.next_token):
            query['nextToken'] = request.next_token
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListWarmPools',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools',
            method = 'GET',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListWarmPoolsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_warm_pools(
        self,
        team_id: str,
        request: main_models.ListWarmPoolsRequest,
    ) -> main_models.ListWarmPoolsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.list_warm_pools_with_options(team_id, request, headers, runtime)

    async def list_warm_pools_async(
        self,
        team_id: str,
        request: main_models.ListWarmPoolsRequest,
    ) -> main_models.ListWarmPoolsResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.list_warm_pools_with_options_async(team_id, request, headers, runtime)

    def reset_api_key_with_options(
        self,
        api_key_id: str,
        request: main_models.ResetApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResetApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ResetApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}/reset',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def reset_api_key_with_options_async(
        self,
        api_key_id: str,
        request: main_models.ResetApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.ResetApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers
        )
        params = open_api_util_models.Params(
            action = 'ResetApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}/reset',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ResetApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def reset_api_key(
        self,
        api_key_id: str,
        request: main_models.ResetApiKeyRequest,
    ) -> main_models.ResetApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.reset_api_key_with_options(api_key_id, request, headers, runtime)

    async def reset_api_key_async(
        self,
        api_key_id: str,
        request: main_models.ResetApiKeyRequest,
    ) -> main_models.ResetApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.reset_api_key_with_options_async(api_key_id, request, headers, runtime)

    def update_api_key_with_options(
        self,
        api_key_id: str,
        request: main_models.UpdateApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateApiKeyResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_api_key_with_options_async(
        self,
        api_key_id: str,
        request: main_models.UpdateApiKeyRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateApiKeyResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateApiKey',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/api-keys/{DaraURL.percent_encode(api_key_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateApiKeyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_api_key(
        self,
        api_key_id: str,
        request: main_models.UpdateApiKeyRequest,
    ) -> main_models.UpdateApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_api_key_with_options(api_key_id, request, headers, runtime)

    async def update_api_key_async(
        self,
        api_key_id: str,
        request: main_models.UpdateApiKeyRequest,
    ) -> main_models.UpdateApiKeyResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_api_key_with_options_async(api_key_id, request, headers, runtime)

    def update_custom_domain_with_options(
        self,
        domain_name: str,
        request: main_models.UpdateCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains/{DaraURL.percent_encode(domain_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCustomDomainResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_custom_domain_with_options_async(
        self,
        domain_name: str,
        request: main_models.UpdateCustomDomainRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateCustomDomainResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateCustomDomain',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/custom-domains/{DaraURL.percent_encode(domain_name)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateCustomDomainResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_custom_domain(
        self,
        domain_name: str,
        request: main_models.UpdateCustomDomainRequest,
    ) -> main_models.UpdateCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_custom_domain_with_options(domain_name, request, headers, runtime)

    async def update_custom_domain_async(
        self,
        domain_name: str,
        request: main_models.UpdateCustomDomainRequest,
    ) -> main_models.UpdateCustomDomainResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_custom_domain_with_options_async(domain_name, request, headers, runtime)

    def update_quota_with_options(
        self,
        request: main_models.UpdateQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas/tag',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_quota_with_options_async(
        self,
        request: main_models.UpdateQuotaRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateQuotaResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateQuota',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/quotas/tag',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateQuotaResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_quota(
        self,
        request: main_models.UpdateQuotaRequest,
    ) -> main_models.UpdateQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_quota_with_options(request, headers, runtime)

    async def update_quota_async(
        self,
        request: main_models.UpdateQuotaRequest,
    ) -> main_models.UpdateQuotaResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_quota_with_options_async(request, headers, runtime)

    def update_team_with_options(
        self,
        team_id: str,
        request: main_models.UpdateTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTeamResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_team_with_options_async(
        self,
        team_id: str,
        request: main_models.UpdateTeamRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTeamResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTeam',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTeamResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_team(
        self,
        team_id: str,
        request: main_models.UpdateTeamRequest,
    ) -> main_models.UpdateTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_team_with_options(team_id, request, headers, runtime)

    async def update_team_async(
        self,
        team_id: str,
        request: main_models.UpdateTeamRequest,
    ) -> main_models.UpdateTeamResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_team_with_options_async(team_id, request, headers, runtime)

    def update_template_with_options(
        self,
        template_id: str,
        request: main_models.UpdateTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates/{DaraURL.percent_encode(template_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTemplateResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_template_with_options_async(
        self,
        template_id: str,
        request: main_models.UpdateTemplateRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateTemplateResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateTemplate',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/templates/{DaraURL.percent_encode(template_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateTemplateResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_template(
        self,
        template_id: str,
        request: main_models.UpdateTemplateRequest,
    ) -> main_models.UpdateTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_template_with_options(template_id, request, headers, runtime)

    async def update_template_async(
        self,
        template_id: str,
        request: main_models.UpdateTemplateRequest,
    ) -> main_models.UpdateTemplateResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_template_with_options_async(template_id, request, headers, runtime)

    def update_volume_with_options(
        self,
        volume_id: str,
        request: main_models.UpdateVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes/{DaraURL.percent_encode(volume_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateVolumeResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_volume_with_options_async(
        self,
        volume_id: str,
        request: main_models.UpdateVolumeRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.team_id):
            query['teamID'] = request.team_id
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            query = Utils.query(query),
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateVolume',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/volumes/{DaraURL.percent_encode(volume_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateVolumeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_volume(
        self,
        volume_id: str,
        request: main_models.UpdateVolumeRequest,
    ) -> main_models.UpdateVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_volume_with_options(volume_id, request, headers, runtime)

    async def update_volume_async(
        self,
        volume_id: str,
        request: main_models.UpdateVolumeRequest,
    ) -> main_models.UpdateVolumeResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_volume_with_options_async(volume_id, request, headers, runtime)

    def update_warm_pool_with_options(
        self,
        team_id: str,
        template_id: str,
        request: main_models.UpdateWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools/{DaraURL.percent_encode(template_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWarmPoolResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_warm_pool_with_options_async(
        self,
        team_id: str,
        template_id: str,
        request: main_models.UpdateWarmPoolRequest,
        headers: Dict[str, str],
        runtime: RuntimeOptions,
    ) -> main_models.UpdateWarmPoolResponse:
        request.validate()
        req = open_api_util_models.OpenApiRequest(
            headers = headers,
            body = Utils.parse_to_map(request.body)
        )
        params = open_api_util_models.Params(
            action = 'UpdateWarmPool',
            version = '2026-08-20',
            protocol = 'HTTPS',
            pathname = f'/pop/2026-08-20/teams/{DaraURL.percent_encode(team_id)}/warmPools/{DaraURL.percent_encode(template_id)}',
            method = 'PUT',
            auth_type = 'AK',
            style = 'ROA',
            req_body_type = 'json',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateWarmPoolResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_warm_pool(
        self,
        team_id: str,
        template_id: str,
        request: main_models.UpdateWarmPoolRequest,
    ) -> main_models.UpdateWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return self.update_warm_pool_with_options(team_id, template_id, request, headers, runtime)

    async def update_warm_pool_async(
        self,
        team_id: str,
        template_id: str,
        request: main_models.UpdateWarmPoolRequest,
    ) -> main_models.UpdateWarmPoolResponse:
        runtime = RuntimeOptions()
        headers = {}
        return await self.update_warm_pool_with_options_async(team_id, template_id, request, headers, runtime)
