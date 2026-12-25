# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_gateway_pop.client import Client as GatewayClientClient
from alibabacloud_sgw20180511 import models as main_models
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
        self._product_id = 'sgw'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = 'regional'
        self._endpoint_map = {
            'cn-qingdao': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-beijing': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-chengdu': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-zhangjiakou': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-huhehaote': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-hangzhou': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-shenzhen': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-hongkong': 'sgw.cn-shanghai.aliyuncs.com',
            'us-east-1': 'sgw.us-west-1.aliyuncs.com',
            'cn-guangzhou': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-heyuan': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-wulanchabu': 'sgw.cn-shanghai.aliyuncs.com',
            'cn-shenzhen-finance-1': 'sgw.cn-shanghai-finance-1.aliyuncs.com'
        }
        self.check_config(config)
        self._endpoint = self.get_endpoint('sgw', self._region_id, self._endpoint_rule, self._network, self._suffix, self._endpoint_map, self._endpoint)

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

    def add_shares_to_express_sync_with_options(
        self,
        request: main_models.AddSharesToExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddSharesToExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_id):
            query['ExpressSyncId'] = request.express_sync_id
        if not DaraCore.is_null(request.gateway_shares):
            query['GatewayShares'] = request.gateway_shares
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddSharesToExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddSharesToExpressSyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def add_shares_to_express_sync_with_options_async(
        self,
        request: main_models.AddSharesToExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.AddSharesToExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_id):
            query['ExpressSyncId'] = request.express_sync_id
        if not DaraCore.is_null(request.gateway_shares):
            query['GatewayShares'] = request.gateway_shares
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'AddSharesToExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.AddSharesToExpressSyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def add_shares_to_express_sync(
        self,
        request: main_models.AddSharesToExpressSyncRequest,
    ) -> main_models.AddSharesToExpressSyncResponse:
        runtime = RuntimeOptions()
        return self.add_shares_to_express_sync_with_options(request, runtime)

    async def add_shares_to_express_sync_async(
        self,
        request: main_models.AddSharesToExpressSyncRequest,
    ) -> main_models.AddSharesToExpressSyncResponse:
        runtime = RuntimeOptions()
        return await self.add_shares_to_express_sync_with_options_async(request, runtime)

    def create_express_sync_with_options(
        self,
        request: main_models.CreateExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_prefix):
            query['BucketPrefix'] = request.bucket_prefix
        if not DaraCore.is_null(request.bucket_region):
            query['BucketRegion'] = request.bucket_region
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExpressSyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_express_sync_with_options_async(
        self,
        request: main_models.CreateExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_prefix):
            query['BucketPrefix'] = request.bucket_prefix
        if not DaraCore.is_null(request.bucket_region):
            query['BucketRegion'] = request.bucket_region
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateExpressSyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_express_sync(
        self,
        request: main_models.CreateExpressSyncRequest,
    ) -> main_models.CreateExpressSyncResponse:
        runtime = RuntimeOptions()
        return self.create_express_sync_with_options(request, runtime)

    async def create_express_sync_async(
        self,
        request: main_models.CreateExpressSyncRequest,
    ) -> main_models.CreateExpressSyncResponse:
        runtime = RuntimeOptions()
        return await self.create_express_sync_with_options_async(request, runtime)

    def create_gateway_with_options(
        self,
        request: main_models.CreateGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.gateway_class):
            query['GatewayClass'] = request.gateway_class
        if not DaraCore.is_null(request.location):
            query['Location'] = request.location
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.post_paid):
            query['PostPaid'] = request.post_paid
        if not DaraCore.is_null(request.public_network_bandwidth):
            query['PublicNetworkBandwidth'] = request.public_network_bandwidth
        if not DaraCore.is_null(request.release_after_expiration):
            query['ReleaseAfterExpiration'] = request.release_after_expiration
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.secondary_vswitch_id):
            query['SecondaryVSwitchId'] = request.secondary_vswitch_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.untrusted_env_id):
            query['UntrustedEnvId'] = request.untrusted_env_id
        if not DaraCore.is_null(request.untrusted_env_instance_type):
            query['UntrustedEnvInstanceType'] = request.untrusted_env_instance_type
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_with_options_async(
        self,
        request: main_models.CreateGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.category):
            query['Category'] = request.category
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.gateway_class):
            query['GatewayClass'] = request.gateway_class
        if not DaraCore.is_null(request.location):
            query['Location'] = request.location
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.post_paid):
            query['PostPaid'] = request.post_paid
        if not DaraCore.is_null(request.public_network_bandwidth):
            query['PublicNetworkBandwidth'] = request.public_network_bandwidth
        if not DaraCore.is_null(request.release_after_expiration):
            query['ReleaseAfterExpiration'] = request.release_after_expiration
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.secondary_vswitch_id):
            query['SecondaryVSwitchId'] = request.secondary_vswitch_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        if not DaraCore.is_null(request.untrusted_env_id):
            query['UntrustedEnvId'] = request.untrusted_env_id
        if not DaraCore.is_null(request.untrusted_env_instance_type):
            query['UntrustedEnvInstanceType'] = request.untrusted_env_instance_type
        if not DaraCore.is_null(request.v_switch_id):
            query['VSwitchId'] = request.v_switch_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway(
        self,
        request: main_models.CreateGatewayRequest,
    ) -> main_models.CreateGatewayResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_with_options(request, runtime)

    async def create_gateway_async(
        self,
        request: main_models.CreateGatewayRequest,
    ) -> main_models.CreateGatewayResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_with_options_async(request, runtime)

    def create_gateway_block_volume_with_options(
        self,
        request: main_models.CreateGatewayBlockVolumeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayBlockVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cache_mode):
            query['CacheMode'] = request.cache_mode
        if not DaraCore.is_null(request.chap_enabled):
            query['ChapEnabled'] = request.chap_enabled
        if not DaraCore.is_null(request.chap_in_password):
            query['ChapInPassword'] = request.chap_in_password
        if not DaraCore.is_null(request.chap_in_user):
            query['ChapInUser'] = request.chap_in_user
        if not DaraCore.is_null(request.chunk_size):
            query['ChunkSize'] = request.chunk_size
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_bucket_region_id):
            query['OssBucketRegionId'] = request.oss_bucket_region_id
        if not DaraCore.is_null(request.oss_bucket_ssl):
            query['OssBucketSsl'] = request.oss_bucket_ssl
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.recovery):
            query['Recovery'] = request.recovery
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.size):
            query['Size'] = request.size
        if not DaraCore.is_null(request.volume_protocol):
            query['VolumeProtocol'] = request.volume_protocol
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayBlockVolume',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayBlockVolumeResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_block_volume_with_options_async(
        self,
        request: main_models.CreateGatewayBlockVolumeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayBlockVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cache_mode):
            query['CacheMode'] = request.cache_mode
        if not DaraCore.is_null(request.chap_enabled):
            query['ChapEnabled'] = request.chap_enabled
        if not DaraCore.is_null(request.chap_in_password):
            query['ChapInPassword'] = request.chap_in_password
        if not DaraCore.is_null(request.chap_in_user):
            query['ChapInUser'] = request.chap_in_user
        if not DaraCore.is_null(request.chunk_size):
            query['ChunkSize'] = request.chunk_size
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_bucket_region_id):
            query['OssBucketRegionId'] = request.oss_bucket_region_id
        if not DaraCore.is_null(request.oss_bucket_ssl):
            query['OssBucketSsl'] = request.oss_bucket_ssl
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.recovery):
            query['Recovery'] = request.recovery
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.size):
            query['Size'] = request.size
        if not DaraCore.is_null(request.volume_protocol):
            query['VolumeProtocol'] = request.volume_protocol
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayBlockVolume',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayBlockVolumeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway_block_volume(
        self,
        request: main_models.CreateGatewayBlockVolumeRequest,
    ) -> main_models.CreateGatewayBlockVolumeResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_block_volume_with_options(request, runtime)

    async def create_gateway_block_volume_async(
        self,
        request: main_models.CreateGatewayBlockVolumeRequest,
    ) -> main_models.CreateGatewayBlockVolumeResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_block_volume_with_options_async(request, runtime)

    def create_gateway_cache_disk_with_options(
        self,
        request: main_models.CreateGatewayCacheDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayCacheDiskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cache_disk_category):
            query['CacheDiskCategory'] = request.cache_disk_category
        if not DaraCore.is_null(request.cache_disk_size_in_gb):
            query['CacheDiskSizeInGB'] = request.cache_disk_size_in_gb
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.performance_level):
            query['PerformanceLevel'] = request.performance_level
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayCacheDisk',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayCacheDiskResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_cache_disk_with_options_async(
        self,
        request: main_models.CreateGatewayCacheDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayCacheDiskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cache_disk_category):
            query['CacheDiskCategory'] = request.cache_disk_category
        if not DaraCore.is_null(request.cache_disk_size_in_gb):
            query['CacheDiskSizeInGB'] = request.cache_disk_size_in_gb
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.performance_level):
            query['PerformanceLevel'] = request.performance_level
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayCacheDisk',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayCacheDiskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway_cache_disk(
        self,
        request: main_models.CreateGatewayCacheDiskRequest,
    ) -> main_models.CreateGatewayCacheDiskResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_cache_disk_with_options(request, runtime)

    async def create_gateway_cache_disk_async(
        self,
        request: main_models.CreateGatewayCacheDiskRequest,
    ) -> main_models.CreateGatewayCacheDiskResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_cache_disk_with_options_async(request, runtime)

    def create_gateway_file_share_with_options(
        self,
        tmp_req: main_models.CreateGatewayFileShareRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayFileShareResponse:
        tmp_req.validate()
        request = main_models.CreateGatewayFileShareShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bucket_infos):
            request.bucket_infos_shrink = Utils.array_to_string_with_specified_style(tmp_req.bucket_infos, 'BucketInfos', 'json')
        query = {}
        if not DaraCore.is_null(request.access_based_enumeration):
            query['AccessBasedEnumeration'] = request.access_based_enumeration
        if not DaraCore.is_null(request.backend_limit):
            query['BackendLimit'] = request.backend_limit
        if not DaraCore.is_null(request.bind_ipaddr):
            query['BindIPAddr'] = request.bind_ipaddr
        if not DaraCore.is_null(request.browsable):
            query['Browsable'] = request.browsable
        if not DaraCore.is_null(request.bucket_infos_shrink):
            query['BucketInfos'] = request.bucket_infos_shrink
        if not DaraCore.is_null(request.bucket_stub):
            query['BucketStub'] = request.bucket_stub
        if not DaraCore.is_null(request.bypass_cache_read):
            query['BypassCacheRead'] = request.bypass_cache_read
        if not DaraCore.is_null(request.cache_mode):
            query['CacheMode'] = request.cache_mode
        if not DaraCore.is_null(request.client_side_cmk):
            query['ClientSideCmk'] = request.client_side_cmk
        if not DaraCore.is_null(request.client_side_encryption):
            query['ClientSideEncryption'] = request.client_side_encryption
        if not DaraCore.is_null(request.direct_io):
            query['DirectIO'] = request.direct_io
        if not DaraCore.is_null(request.download_limit):
            query['DownloadLimit'] = request.download_limit
        if not DaraCore.is_null(request.fast_reclaim):
            query['FastReclaim'] = request.fast_reclaim
        if not DaraCore.is_null(request.frontend_limit):
            query['FrontendLimit'] = request.frontend_limit
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.ignore_delete):
            query['IgnoreDelete'] = request.ignore_delete
        if not DaraCore.is_null(request.in_place):
            query['InPlace'] = request.in_place
        if not DaraCore.is_null(request.kms_rotate_period):
            query['KmsRotatePeriod'] = request.kms_rotate_period
        if not DaraCore.is_null(request.lag_period):
            query['LagPeriod'] = request.lag_period
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.nfs_v4optimization):
            query['NfsV4Optimization'] = request.nfs_v4optimization
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_bucket_region_id):
            query['OssBucketRegionId'] = request.oss_bucket_region_id
        if not DaraCore.is_null(request.oss_bucket_ssl):
            query['OssBucketSsl'] = request.oss_bucket_ssl
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.partial_sync_paths):
            query['PartialSyncPaths'] = request.partial_sync_paths
        if not DaraCore.is_null(request.path_prefix):
            query['PathPrefix'] = request.path_prefix
        if not DaraCore.is_null(request.polling_interval):
            query['PollingInterval'] = request.polling_interval
        if not DaraCore.is_null(request.read_only_client_list):
            query['ReadOnlyClientList'] = request.read_only_client_list
        if not DaraCore.is_null(request.read_only_user_list):
            query['ReadOnlyUserList'] = request.read_only_user_list
        if not DaraCore.is_null(request.read_write_client_list):
            query['ReadWriteClientList'] = request.read_write_client_list
        if not DaraCore.is_null(request.read_write_user_list):
            query['ReadWriteUserList'] = request.read_write_user_list
        if not DaraCore.is_null(request.remote_sync):
            query['RemoteSync'] = request.remote_sync
        if not DaraCore.is_null(request.remote_sync_download):
            query['RemoteSyncDownload'] = request.remote_sync_download
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_side_algorithm):
            query['ServerSideAlgorithm'] = request.server_side_algorithm
        if not DaraCore.is_null(request.server_side_cmk):
            query['ServerSideCmk'] = request.server_side_cmk
        if not DaraCore.is_null(request.server_side_encryption):
            query['ServerSideEncryption'] = request.server_side_encryption
        if not DaraCore.is_null(request.share_protocol):
            query['ShareProtocol'] = request.share_protocol
        if not DaraCore.is_null(request.squash):
            query['Squash'] = request.squash
        if not DaraCore.is_null(request.support_archive):
            query['SupportArchive'] = request.support_archive
        if not DaraCore.is_null(request.transfer_acceleration):
            query['TransferAcceleration'] = request.transfer_acceleration
        if not DaraCore.is_null(request.windows_acl):
            query['WindowsAcl'] = request.windows_acl
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayFileShare',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayFileShareResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_file_share_with_options_async(
        self,
        tmp_req: main_models.CreateGatewayFileShareRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayFileShareResponse:
        tmp_req.validate()
        request = main_models.CreateGatewayFileShareShrinkRequest()
        Utils.convert(tmp_req, request)
        if not DaraCore.is_null(tmp_req.bucket_infos):
            request.bucket_infos_shrink = Utils.array_to_string_with_specified_style(tmp_req.bucket_infos, 'BucketInfos', 'json')
        query = {}
        if not DaraCore.is_null(request.access_based_enumeration):
            query['AccessBasedEnumeration'] = request.access_based_enumeration
        if not DaraCore.is_null(request.backend_limit):
            query['BackendLimit'] = request.backend_limit
        if not DaraCore.is_null(request.bind_ipaddr):
            query['BindIPAddr'] = request.bind_ipaddr
        if not DaraCore.is_null(request.browsable):
            query['Browsable'] = request.browsable
        if not DaraCore.is_null(request.bucket_infos_shrink):
            query['BucketInfos'] = request.bucket_infos_shrink
        if not DaraCore.is_null(request.bucket_stub):
            query['BucketStub'] = request.bucket_stub
        if not DaraCore.is_null(request.bypass_cache_read):
            query['BypassCacheRead'] = request.bypass_cache_read
        if not DaraCore.is_null(request.cache_mode):
            query['CacheMode'] = request.cache_mode
        if not DaraCore.is_null(request.client_side_cmk):
            query['ClientSideCmk'] = request.client_side_cmk
        if not DaraCore.is_null(request.client_side_encryption):
            query['ClientSideEncryption'] = request.client_side_encryption
        if not DaraCore.is_null(request.direct_io):
            query['DirectIO'] = request.direct_io
        if not DaraCore.is_null(request.download_limit):
            query['DownloadLimit'] = request.download_limit
        if not DaraCore.is_null(request.fast_reclaim):
            query['FastReclaim'] = request.fast_reclaim
        if not DaraCore.is_null(request.frontend_limit):
            query['FrontendLimit'] = request.frontend_limit
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.ignore_delete):
            query['IgnoreDelete'] = request.ignore_delete
        if not DaraCore.is_null(request.in_place):
            query['InPlace'] = request.in_place
        if not DaraCore.is_null(request.kms_rotate_period):
            query['KmsRotatePeriod'] = request.kms_rotate_period
        if not DaraCore.is_null(request.lag_period):
            query['LagPeriod'] = request.lag_period
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.nfs_v4optimization):
            query['NfsV4Optimization'] = request.nfs_v4optimization
        if not DaraCore.is_null(request.oss_bucket_name):
            query['OssBucketName'] = request.oss_bucket_name
        if not DaraCore.is_null(request.oss_bucket_region_id):
            query['OssBucketRegionId'] = request.oss_bucket_region_id
        if not DaraCore.is_null(request.oss_bucket_ssl):
            query['OssBucketSsl'] = request.oss_bucket_ssl
        if not DaraCore.is_null(request.oss_endpoint):
            query['OssEndpoint'] = request.oss_endpoint
        if not DaraCore.is_null(request.partial_sync_paths):
            query['PartialSyncPaths'] = request.partial_sync_paths
        if not DaraCore.is_null(request.path_prefix):
            query['PathPrefix'] = request.path_prefix
        if not DaraCore.is_null(request.polling_interval):
            query['PollingInterval'] = request.polling_interval
        if not DaraCore.is_null(request.read_only_client_list):
            query['ReadOnlyClientList'] = request.read_only_client_list
        if not DaraCore.is_null(request.read_only_user_list):
            query['ReadOnlyUserList'] = request.read_only_user_list
        if not DaraCore.is_null(request.read_write_client_list):
            query['ReadWriteClientList'] = request.read_write_client_list
        if not DaraCore.is_null(request.read_write_user_list):
            query['ReadWriteUserList'] = request.read_write_user_list
        if not DaraCore.is_null(request.remote_sync):
            query['RemoteSync'] = request.remote_sync
        if not DaraCore.is_null(request.remote_sync_download):
            query['RemoteSyncDownload'] = request.remote_sync_download
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_side_algorithm):
            query['ServerSideAlgorithm'] = request.server_side_algorithm
        if not DaraCore.is_null(request.server_side_cmk):
            query['ServerSideCmk'] = request.server_side_cmk
        if not DaraCore.is_null(request.server_side_encryption):
            query['ServerSideEncryption'] = request.server_side_encryption
        if not DaraCore.is_null(request.share_protocol):
            query['ShareProtocol'] = request.share_protocol
        if not DaraCore.is_null(request.squash):
            query['Squash'] = request.squash
        if not DaraCore.is_null(request.support_archive):
            query['SupportArchive'] = request.support_archive
        if not DaraCore.is_null(request.transfer_acceleration):
            query['TransferAcceleration'] = request.transfer_acceleration
        if not DaraCore.is_null(request.windows_acl):
            query['WindowsAcl'] = request.windows_acl
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayFileShare',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayFileShareResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway_file_share(
        self,
        request: main_models.CreateGatewayFileShareRequest,
    ) -> main_models.CreateGatewayFileShareResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_file_share_with_options(request, runtime)

    async def create_gateway_file_share_async(
        self,
        request: main_models.CreateGatewayFileShareRequest,
    ) -> main_models.CreateGatewayFileShareResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_file_share_with_options_async(request, runtime)

    def create_gateway_logging_with_options(
        self,
        request: main_models.CreateGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.sls_logstore):
            query['SlsLogstore'] = request.sls_logstore
        if not DaraCore.is_null(request.sls_project):
            query['SlsProject'] = request.sls_project
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayLoggingResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_logging_with_options_async(
        self,
        request: main_models.CreateGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.sls_logstore):
            query['SlsLogstore'] = request.sls_logstore
        if not DaraCore.is_null(request.sls_project):
            query['SlsProject'] = request.sls_project
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewayLoggingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway_logging(
        self,
        request: main_models.CreateGatewayLoggingRequest,
    ) -> main_models.CreateGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_logging_with_options(request, runtime)

    async def create_gateway_logging_async(
        self,
        request: main_models.CreateGatewayLoggingRequest,
    ) -> main_models.CreateGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_logging_with_options_async(request, runtime)

    def create_gateway_smbuser_with_options(
        self,
        request: main_models.CreateGatewaySMBUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewaySMBUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.username):
            query['Username'] = request.username
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewaySMBUser',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewaySMBUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_gateway_smbuser_with_options_async(
        self,
        request: main_models.CreateGatewaySMBUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateGatewaySMBUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.username):
            query['Username'] = request.username
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateGatewaySMBUser',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateGatewaySMBUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_gateway_smbuser(
        self,
        request: main_models.CreateGatewaySMBUserRequest,
    ) -> main_models.CreateGatewaySMBUserResponse:
        runtime = RuntimeOptions()
        return self.create_gateway_smbuser_with_options(request, runtime)

    async def create_gateway_smbuser_async(
        self,
        request: main_models.CreateGatewaySMBUserRequest,
    ) -> main_models.CreateGatewaySMBUserResponse:
        runtime = RuntimeOptions()
        return await self.create_gateway_smbuser_with_options_async(request, runtime)

    def create_storage_bundle_with_options(
        self,
        request: main_models.CreateStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backend_bucket_region_id):
            query['BackendBucketRegionId'] = request.backend_bucket_region_id
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateStorageBundleResponse(),
            self.call_api(params, req, runtime)
        )

    async def create_storage_bundle_with_options_async(
        self,
        request: main_models.CreateStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.CreateStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backend_bucket_region_id):
            query['BackendBucketRegionId'] = request.backend_bucket_region_id
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'CreateStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.CreateStorageBundleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def create_storage_bundle(
        self,
        request: main_models.CreateStorageBundleRequest,
    ) -> main_models.CreateStorageBundleResponse:
        runtime = RuntimeOptions()
        return self.create_storage_bundle_with_options(request, runtime)

    async def create_storage_bundle_async(
        self,
        request: main_models.CreateStorageBundleRequest,
    ) -> main_models.CreateStorageBundleResponse:
        runtime = RuntimeOptions()
        return await self.create_storage_bundle_with_options_async(request, runtime)

    def delete_express_sync_with_options(
        self,
        request: main_models.DeleteExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_id):
            query['ExpressSyncId'] = request.express_sync_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteExpressSyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_express_sync_with_options_async(
        self,
        request: main_models.DeleteExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_id):
            query['ExpressSyncId'] = request.express_sync_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteExpressSyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_express_sync(
        self,
        request: main_models.DeleteExpressSyncRequest,
    ) -> main_models.DeleteExpressSyncResponse:
        runtime = RuntimeOptions()
        return self.delete_express_sync_with_options(request, runtime)

    async def delete_express_sync_async(
        self,
        request: main_models.DeleteExpressSyncRequest,
    ) -> main_models.DeleteExpressSyncResponse:
        runtime = RuntimeOptions()
        return await self.delete_express_sync_with_options_async(request, runtime)

    def delete_gateway_with_options(
        self,
        request: main_models.DeleteGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.reason_detail):
            query['ReasonDetail'] = request.reason_detail
        if not DaraCore.is_null(request.reason_type):
            query['ReasonType'] = request.reason_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_with_options_async(
        self,
        request: main_models.DeleteGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.reason_detail):
            query['ReasonDetail'] = request.reason_detail
        if not DaraCore.is_null(request.reason_type):
            query['ReasonType'] = request.reason_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway(
        self,
        request: main_models.DeleteGatewayRequest,
    ) -> main_models.DeleteGatewayResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_with_options(request, runtime)

    async def delete_gateway_async(
        self,
        request: main_models.DeleteGatewayRequest,
    ) -> main_models.DeleteGatewayResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_with_options_async(request, runtime)

    def delete_gateway_block_volumes_with_options(
        self,
        request: main_models.DeleteGatewayBlockVolumesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayBlockVolumesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.is_source_deletion):
            query['IsSourceDeletion'] = request.is_source_deletion
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayBlockVolumes',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayBlockVolumesResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_block_volumes_with_options_async(
        self,
        request: main_models.DeleteGatewayBlockVolumesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayBlockVolumesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.is_source_deletion):
            query['IsSourceDeletion'] = request.is_source_deletion
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayBlockVolumes',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayBlockVolumesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway_block_volumes(
        self,
        request: main_models.DeleteGatewayBlockVolumesRequest,
    ) -> main_models.DeleteGatewayBlockVolumesResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_block_volumes_with_options(request, runtime)

    async def delete_gateway_block_volumes_async(
        self,
        request: main_models.DeleteGatewayBlockVolumesRequest,
    ) -> main_models.DeleteGatewayBlockVolumesResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_block_volumes_with_options_async(request, runtime)

    def delete_gateway_cache_disk_with_options(
        self,
        request: main_models.DeleteGatewayCacheDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayCacheDiskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cache_id):
            query['CacheId'] = request.cache_id
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayCacheDisk',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayCacheDiskResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_cache_disk_with_options_async(
        self,
        request: main_models.DeleteGatewayCacheDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayCacheDiskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.cache_id):
            query['CacheId'] = request.cache_id
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayCacheDisk',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayCacheDiskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway_cache_disk(
        self,
        request: main_models.DeleteGatewayCacheDiskRequest,
    ) -> main_models.DeleteGatewayCacheDiskResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_cache_disk_with_options(request, runtime)

    async def delete_gateway_cache_disk_async(
        self,
        request: main_models.DeleteGatewayCacheDiskRequest,
    ) -> main_models.DeleteGatewayCacheDiskResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_cache_disk_with_options_async(request, runtime)

    def delete_gateway_file_shares_with_options(
        self,
        request: main_models.DeleteGatewayFileSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayFileSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayFileShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayFileSharesResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_file_shares_with_options_async(
        self,
        request: main_models.DeleteGatewayFileSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayFileSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.force):
            query['Force'] = request.force
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayFileShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayFileSharesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway_file_shares(
        self,
        request: main_models.DeleteGatewayFileSharesRequest,
    ) -> main_models.DeleteGatewayFileSharesResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_file_shares_with_options(request, runtime)

    async def delete_gateway_file_shares_async(
        self,
        request: main_models.DeleteGatewayFileSharesRequest,
    ) -> main_models.DeleteGatewayFileSharesResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_file_shares_with_options_async(request, runtime)

    def delete_gateway_logging_with_options(
        self,
        request: main_models.DeleteGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayLoggingResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_logging_with_options_async(
        self,
        request: main_models.DeleteGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewayLoggingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway_logging(
        self,
        request: main_models.DeleteGatewayLoggingRequest,
    ) -> main_models.DeleteGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_logging_with_options(request, runtime)

    async def delete_gateway_logging_async(
        self,
        request: main_models.DeleteGatewayLoggingRequest,
    ) -> main_models.DeleteGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_logging_with_options_async(request, runtime)

    def delete_gateway_smbuser_with_options(
        self,
        request: main_models.DeleteGatewaySMBUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewaySMBUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.username):
            query['Username'] = request.username
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewaySMBUser',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewaySMBUserResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_gateway_smbuser_with_options_async(
        self,
        request: main_models.DeleteGatewaySMBUserRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteGatewaySMBUserResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.username):
            query['Username'] = request.username
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteGatewaySMBUser',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteGatewaySMBUserResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_gateway_smbuser(
        self,
        request: main_models.DeleteGatewaySMBUserRequest,
    ) -> main_models.DeleteGatewaySMBUserResponse:
        runtime = RuntimeOptions()
        return self.delete_gateway_smbuser_with_options(request, runtime)

    async def delete_gateway_smbuser_async(
        self,
        request: main_models.DeleteGatewaySMBUserRequest,
    ) -> main_models.DeleteGatewaySMBUserResponse:
        runtime = RuntimeOptions()
        return await self.delete_gateway_smbuser_with_options_async(request, runtime)

    def delete_storage_bundle_with_options(
        self,
        request: main_models.DeleteStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteStorageBundleResponse(),
            self.call_api(params, req, runtime)
        )

    async def delete_storage_bundle_with_options_async(
        self,
        request: main_models.DeleteStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeleteStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeleteStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeleteStorageBundleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def delete_storage_bundle(
        self,
        request: main_models.DeleteStorageBundleRequest,
    ) -> main_models.DeleteStorageBundleResponse:
        runtime = RuntimeOptions()
        return self.delete_storage_bundle_with_options(request, runtime)

    async def delete_storage_bundle_async(
        self,
        request: main_models.DeleteStorageBundleRequest,
    ) -> main_models.DeleteStorageBundleResponse:
        runtime = RuntimeOptions()
        return await self.delete_storage_bundle_with_options_async(request, runtime)

    def deploy_gateway_with_options(
        self,
        request: main_models.DeployGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeployGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_class):
            query['GatewayClass'] = request.gateway_class
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeployGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeployGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def deploy_gateway_with_options_async(
        self,
        request: main_models.DeployGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DeployGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_class):
            query['GatewayClass'] = request.gateway_class
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DeployGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DeployGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def deploy_gateway(
        self,
        request: main_models.DeployGatewayRequest,
    ) -> main_models.DeployGatewayResponse:
        runtime = RuntimeOptions()
        return self.deploy_gateway_with_options(request, runtime)

    async def deploy_gateway_async(
        self,
        request: main_models.DeployGatewayRequest,
    ) -> main_models.DeployGatewayResponse:
        runtime = RuntimeOptions()
        return await self.deploy_gateway_with_options_async(request, runtime)

    def describe_account_config_with_options(
        self,
        request: main_models.DescribeAccountConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAccountConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAccountConfig',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAccountConfigResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_account_config_with_options_async(
        self,
        request: main_models.DescribeAccountConfigRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeAccountConfigResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeAccountConfig',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeAccountConfigResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_account_config(
        self,
        request: main_models.DescribeAccountConfigRequest,
    ) -> main_models.DescribeAccountConfigResponse:
        runtime = RuntimeOptions()
        return self.describe_account_config_with_options(request, runtime)

    async def describe_account_config_async(
        self,
        request: main_models.DescribeAccountConfigRequest,
    ) -> main_models.DescribeAccountConfigResponse:
        runtime = RuntimeOptions()
        return await self.describe_account_config_with_options_async(request, runtime)

    def describe_express_sync_shares_with_options(
        self,
        request: main_models.DescribeExpressSyncSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeExpressSyncSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_ids):
            query['ExpressSyncIds'] = request.express_sync_ids
        if not DaraCore.is_null(request.is_external):
            query['IsExternal'] = request.is_external
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeExpressSyncShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeExpressSyncSharesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_express_sync_shares_with_options_async(
        self,
        request: main_models.DescribeExpressSyncSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeExpressSyncSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_ids):
            query['ExpressSyncIds'] = request.express_sync_ids
        if not DaraCore.is_null(request.is_external):
            query['IsExternal'] = request.is_external
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeExpressSyncShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeExpressSyncSharesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_express_sync_shares(
        self,
        request: main_models.DescribeExpressSyncSharesRequest,
    ) -> main_models.DescribeExpressSyncSharesResponse:
        runtime = RuntimeOptions()
        return self.describe_express_sync_shares_with_options(request, runtime)

    async def describe_express_sync_shares_async(
        self,
        request: main_models.DescribeExpressSyncSharesRequest,
    ) -> main_models.DescribeExpressSyncSharesResponse:
        runtime = RuntimeOptions()
        return await self.describe_express_sync_shares_with_options_async(request, runtime)

    def describe_express_syncs_with_options(
        self,
        request: main_models.DescribeExpressSyncsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeExpressSyncsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_prefix):
            query['BucketPrefix'] = request.bucket_prefix
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeExpressSyncs',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeExpressSyncsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_express_syncs_with_options_async(
        self,
        request: main_models.DescribeExpressSyncsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeExpressSyncsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.bucket_name):
            query['BucketName'] = request.bucket_name
        if not DaraCore.is_null(request.bucket_prefix):
            query['BucketPrefix'] = request.bucket_prefix
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeExpressSyncs',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeExpressSyncsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_express_syncs(
        self,
        request: main_models.DescribeExpressSyncsRequest,
    ) -> main_models.DescribeExpressSyncsResponse:
        runtime = RuntimeOptions()
        return self.describe_express_syncs_with_options(request, runtime)

    async def describe_express_syncs_async(
        self,
        request: main_models.DescribeExpressSyncsRequest,
    ) -> main_models.DescribeExpressSyncsResponse:
        runtime = RuntimeOptions()
        return await self.describe_express_syncs_with_options_async(request, runtime)

    def describe_gateway_with_options(
        self,
        request: main_models.DescribeGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_with_options_async(
        self,
        request: main_models.DescribeGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway(
        self,
        request: main_models.DescribeGatewayRequest,
    ) -> main_models.DescribeGatewayResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_with_options(request, runtime)

    async def describe_gateway_async(
        self,
        request: main_models.DescribeGatewayRequest,
    ) -> main_models.DescribeGatewayResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_with_options_async(request, runtime)

    def describe_gateway_adinfo_with_options(
        self,
        request: main_models.DescribeGatewayADInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayADInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayADInfo',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayADInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_adinfo_with_options_async(
        self,
        request: main_models.DescribeGatewayADInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayADInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayADInfo',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayADInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_adinfo(
        self,
        request: main_models.DescribeGatewayADInfoRequest,
    ) -> main_models.DescribeGatewayADInfoResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_adinfo_with_options(request, runtime)

    async def describe_gateway_adinfo_async(
        self,
        request: main_models.DescribeGatewayADInfoRequest,
    ) -> main_models.DescribeGatewayADInfoResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_adinfo_with_options_async(request, runtime)

    def describe_gateway_block_volumes_with_options(
        self,
        request: main_models.DescribeGatewayBlockVolumesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayBlockVolumesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.refresh):
            query['Refresh'] = request.refresh
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayBlockVolumes',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayBlockVolumesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_block_volumes_with_options_async(
        self,
        request: main_models.DescribeGatewayBlockVolumesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayBlockVolumesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.refresh):
            query['Refresh'] = request.refresh
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayBlockVolumes',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayBlockVolumesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_block_volumes(
        self,
        request: main_models.DescribeGatewayBlockVolumesRequest,
    ) -> main_models.DescribeGatewayBlockVolumesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_block_volumes_with_options(request, runtime)

    async def describe_gateway_block_volumes_async(
        self,
        request: main_models.DescribeGatewayBlockVolumesRequest,
    ) -> main_models.DescribeGatewayBlockVolumesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_block_volumes_with_options_async(request, runtime)

    def describe_gateway_caches_with_options(
        self,
        request: main_models.DescribeGatewayCachesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayCachesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayCaches',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayCachesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_caches_with_options_async(
        self,
        request: main_models.DescribeGatewayCachesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayCachesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayCaches',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayCachesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_caches(
        self,
        request: main_models.DescribeGatewayCachesRequest,
    ) -> main_models.DescribeGatewayCachesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_caches_with_options(request, runtime)

    async def describe_gateway_caches_async(
        self,
        request: main_models.DescribeGatewayCachesRequest,
    ) -> main_models.DescribeGatewayCachesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_caches_with_options_async(request, runtime)

    def describe_gateway_categories_with_options(
        self,
        request: main_models.DescribeGatewayCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_location):
            query['GatewayLocation'] = request.gateway_location
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayCategories',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayCategoriesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_categories_with_options_async(
        self,
        request: main_models.DescribeGatewayCategoriesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayCategoriesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_location):
            query['GatewayLocation'] = request.gateway_location
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayCategories',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayCategoriesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_categories(
        self,
        request: main_models.DescribeGatewayCategoriesRequest,
    ) -> main_models.DescribeGatewayCategoriesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_categories_with_options(request, runtime)

    async def describe_gateway_categories_async(
        self,
        request: main_models.DescribeGatewayCategoriesRequest,
    ) -> main_models.DescribeGatewayCategoriesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_categories_with_options_async(request, runtime)

    def describe_gateway_classes_with_options(
        self,
        request: main_models.DescribeGatewayClassesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayClassesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayClasses',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayClassesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_classes_with_options_async(
        self,
        request: main_models.DescribeGatewayClassesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayClassesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayClasses',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayClassesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_classes(
        self,
        request: main_models.DescribeGatewayClassesRequest,
    ) -> main_models.DescribeGatewayClassesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_classes_with_options(request, runtime)

    async def describe_gateway_classes_async(
        self,
        request: main_models.DescribeGatewayClassesRequest,
    ) -> main_models.DescribeGatewayClassesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_classes_with_options_async(request, runtime)

    def describe_gateway_dnswith_options(
        self,
        request: main_models.DescribeGatewayDNSRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayDNSResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayDNS',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayDNSResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_dnswith_options_async(
        self,
        request: main_models.DescribeGatewayDNSRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayDNSResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayDNS',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayDNSResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_dns(
        self,
        request: main_models.DescribeGatewayDNSRequest,
    ) -> main_models.DescribeGatewayDNSResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_dnswith_options(request, runtime)

    async def describe_gateway_dns_async(
        self,
        request: main_models.DescribeGatewayDNSRequest,
    ) -> main_models.DescribeGatewayDNSResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_dnswith_options_async(request, runtime)

    def describe_gateway_file_shares_with_options(
        self,
        request: main_models.DescribeGatewayFileSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayFileSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.refresh):
            query['Refresh'] = request.refresh
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayFileShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayFileSharesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_file_shares_with_options_async(
        self,
        request: main_models.DescribeGatewayFileSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayFileSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.refresh):
            query['Refresh'] = request.refresh
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayFileShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayFileSharesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_file_shares(
        self,
        request: main_models.DescribeGatewayFileSharesRequest,
    ) -> main_models.DescribeGatewayFileSharesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_file_shares_with_options(request, runtime)

    async def describe_gateway_file_shares_async(
        self,
        request: main_models.DescribeGatewayFileSharesRequest,
    ) -> main_models.DescribeGatewayFileSharesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_file_shares_with_options_async(request, runtime)

    def describe_gateway_file_status_with_options(
        self,
        request: main_models.DescribeGatewayFileStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayFileStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_path):
            query['FilePath'] = request.file_path
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayFileStatus',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayFileStatusResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_file_status_with_options_async(
        self,
        request: main_models.DescribeGatewayFileStatusRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayFileStatusResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.file_path):
            query['FilePath'] = request.file_path
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayFileStatus',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayFileStatusResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_file_status(
        self,
        request: main_models.DescribeGatewayFileStatusRequest,
    ) -> main_models.DescribeGatewayFileStatusResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_file_status_with_options(request, runtime)

    async def describe_gateway_file_status_async(
        self,
        request: main_models.DescribeGatewayFileStatusRequest,
    ) -> main_models.DescribeGatewayFileStatusResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_file_status_with_options_async(request, runtime)

    def describe_gateway_images_with_options(
        self,
        request: main_models.DescribeGatewayImagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayImagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayImages',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayImagesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_images_with_options_async(
        self,
        request: main_models.DescribeGatewayImagesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayImagesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.type):
            query['Type'] = request.type
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayImages',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayImagesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_images(
        self,
        request: main_models.DescribeGatewayImagesRequest,
    ) -> main_models.DescribeGatewayImagesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_images_with_options(request, runtime)

    async def describe_gateway_images_async(
        self,
        request: main_models.DescribeGatewayImagesRequest,
    ) -> main_models.DescribeGatewayImagesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_images_with_options_async(request, runtime)

    def describe_gateway_locations_with_options(
        self,
        request: main_models.DescribeGatewayLocationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayLocationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayLocations',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayLocationsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_locations_with_options_async(
        self,
        request: main_models.DescribeGatewayLocationsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayLocationsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayLocations',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayLocationsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_locations(
        self,
        request: main_models.DescribeGatewayLocationsRequest,
    ) -> main_models.DescribeGatewayLocationsResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_locations_with_options(request, runtime)

    async def describe_gateway_locations_async(
        self,
        request: main_models.DescribeGatewayLocationsRequest,
    ) -> main_models.DescribeGatewayLocationsResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_locations_with_options_async(request, runtime)

    def describe_gateway_logging_with_options(
        self,
        request: main_models.DescribeGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayLoggingResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_logging_with_options_async(
        self,
        request: main_models.DescribeGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayLoggingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_logging(
        self,
        request: main_models.DescribeGatewayLoggingRequest,
    ) -> main_models.DescribeGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_logging_with_options(request, runtime)

    async def describe_gateway_logging_async(
        self,
        request: main_models.DescribeGatewayLoggingRequest,
    ) -> main_models.DescribeGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_logging_with_options_async(request, runtime)

    def describe_gateway_modification_classes_with_options(
        self,
        request: main_models.DescribeGatewayModificationClassesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayModificationClassesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayModificationClasses',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayModificationClassesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_modification_classes_with_options_async(
        self,
        request: main_models.DescribeGatewayModificationClassesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayModificationClassesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayModificationClasses',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayModificationClassesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_modification_classes(
        self,
        request: main_models.DescribeGatewayModificationClassesRequest,
    ) -> main_models.DescribeGatewayModificationClassesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_modification_classes_with_options(request, runtime)

    async def describe_gateway_modification_classes_async(
        self,
        request: main_models.DescribeGatewayModificationClassesRequest,
    ) -> main_models.DescribeGatewayModificationClassesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_modification_classes_with_options_async(request, runtime)

    def describe_gateway_nfsclients_with_options(
        self,
        request: main_models.DescribeGatewayNFSClientsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayNFSClientsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayNFSClients',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayNFSClientsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_nfsclients_with_options_async(
        self,
        request: main_models.DescribeGatewayNFSClientsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayNFSClientsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayNFSClients',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayNFSClientsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_nfsclients(
        self,
        request: main_models.DescribeGatewayNFSClientsRequest,
    ) -> main_models.DescribeGatewayNFSClientsResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_nfsclients_with_options(request, runtime)

    async def describe_gateway_nfsclients_async(
        self,
        request: main_models.DescribeGatewayNFSClientsRequest,
    ) -> main_models.DescribeGatewayNFSClientsResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_nfsclients_with_options_async(request, runtime)

    def describe_gateway_smbclients_with_options(
        self,
        request: main_models.DescribeGatewaySMBClientsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaySMBClientsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewaySMBClients',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaySMBClientsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_smbclients_with_options_async(
        self,
        request: main_models.DescribeGatewaySMBClientsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaySMBClientsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewaySMBClients',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaySMBClientsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_smbclients(
        self,
        request: main_models.DescribeGatewaySMBClientsRequest,
    ) -> main_models.DescribeGatewaySMBClientsResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_smbclients_with_options(request, runtime)

    async def describe_gateway_smbclients_async(
        self,
        request: main_models.DescribeGatewaySMBClientsRequest,
    ) -> main_models.DescribeGatewaySMBClientsResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_smbclients_with_options_async(request, runtime)

    def describe_gateway_smbsecurity_strategy_with_options(
        self,
        request: main_models.DescribeGatewaySMBSecurityStrategyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaySMBSecurityStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewaySMBSecurityStrategy',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaySMBSecurityStrategyResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_smbsecurity_strategy_with_options_async(
        self,
        request: main_models.DescribeGatewaySMBSecurityStrategyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaySMBSecurityStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewaySMBSecurityStrategy',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaySMBSecurityStrategyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_smbsecurity_strategy(
        self,
        request: main_models.DescribeGatewaySMBSecurityStrategyRequest,
    ) -> main_models.DescribeGatewaySMBSecurityStrategyResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_smbsecurity_strategy_with_options(request, runtime)

    async def describe_gateway_smbsecurity_strategy_async(
        self,
        request: main_models.DescribeGatewaySMBSecurityStrategyRequest,
    ) -> main_models.DescribeGatewaySMBSecurityStrategyResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_smbsecurity_strategy_with_options_async(request, runtime)

    def describe_gateway_smbusers_with_options(
        self,
        request: main_models.DescribeGatewaySMBUsersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaySMBUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewaySMBUsers',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaySMBUsersResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_smbusers_with_options_async(
        self,
        request: main_models.DescribeGatewaySMBUsersRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaySMBUsersResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewaySMBUsers',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaySMBUsersResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_smbusers(
        self,
        request: main_models.DescribeGatewaySMBUsersRequest,
    ) -> main_models.DescribeGatewaySMBUsersResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_smbusers_with_options(request, runtime)

    async def describe_gateway_smbusers_async(
        self,
        request: main_models.DescribeGatewaySMBUsersRequest,
    ) -> main_models.DescribeGatewaySMBUsersResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_smbusers_with_options_async(request, runtime)

    def describe_gateway_types_with_options(
        self,
        request: main_models.DescribeGatewayTypesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayTypesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_location):
            query['GatewayLocation'] = request.gateway_location
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayTypes',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayTypesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateway_types_with_options_async(
        self,
        request: main_models.DescribeGatewayTypesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewayTypesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_location):
            query['GatewayLocation'] = request.gateway_location
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGatewayTypes',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewayTypesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateway_types(
        self,
        request: main_models.DescribeGatewayTypesRequest,
    ) -> main_models.DescribeGatewayTypesResponse:
        runtime = RuntimeOptions()
        return self.describe_gateway_types_with_options(request, runtime)

    async def describe_gateway_types_async(
        self,
        request: main_models.DescribeGatewayTypesRequest,
    ) -> main_models.DescribeGatewayTypesResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateway_types_with_options_async(request, runtime)

    def describe_gateways_with_options(
        self,
        request: main_models.DescribeGatewaysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGateways',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaysResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_gateways_with_options_async(
        self,
        request: main_models.DescribeGatewaysRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeGatewaysResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeGateways',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeGatewaysResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_gateways(
        self,
        request: main_models.DescribeGatewaysRequest,
    ) -> main_models.DescribeGatewaysResponse:
        runtime = RuntimeOptions()
        return self.describe_gateways_with_options(request, runtime)

    async def describe_gateways_async(
        self,
        request: main_models.DescribeGatewaysRequest,
    ) -> main_models.DescribeGatewaysResponse:
        runtime = RuntimeOptions()
        return await self.describe_gateways_with_options_async(request, runtime)

    def describe_regions_with_options(
        self,
        request: main_models.DescribeRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_regions_with_options_async(
        self,
        request: main_models.DescribeRegionsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeRegionsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeRegions',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeRegionsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_regions(
        self,
        request: main_models.DescribeRegionsRequest,
    ) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        return self.describe_regions_with_options(request, runtime)

    async def describe_regions_async(
        self,
        request: main_models.DescribeRegionsRequest,
    ) -> main_models.DescribeRegionsResponse:
        runtime = RuntimeOptions()
        return await self.describe_regions_with_options_async(request, runtime)

    def describe_storage_bundle_with_options(
        self,
        request: main_models.DescribeStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeStorageBundleResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_storage_bundle_with_options_async(
        self,
        request: main_models.DescribeStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeStorageBundleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_storage_bundle(
        self,
        request: main_models.DescribeStorageBundleRequest,
    ) -> main_models.DescribeStorageBundleResponse:
        runtime = RuntimeOptions()
        return self.describe_storage_bundle_with_options(request, runtime)

    async def describe_storage_bundle_async(
        self,
        request: main_models.DescribeStorageBundleRequest,
    ) -> main_models.DescribeStorageBundleResponse:
        runtime = RuntimeOptions()
        return await self.describe_storage_bundle_with_options_async(request, runtime)

    def describe_storage_bundles_with_options(
        self,
        request: main_models.DescribeStorageBundlesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeStorageBundlesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backend_bucket_region_id):
            query['BackendBucketRegionId'] = request.backend_bucket_region_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeStorageBundles',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeStorageBundlesResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_storage_bundles_with_options_async(
        self,
        request: main_models.DescribeStorageBundlesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeStorageBundlesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.backend_bucket_region_id):
            query['BackendBucketRegionId'] = request.backend_bucket_region_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeStorageBundles',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeStorageBundlesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_storage_bundles(
        self,
        request: main_models.DescribeStorageBundlesRequest,
    ) -> main_models.DescribeStorageBundlesResponse:
        runtime = RuntimeOptions()
        return self.describe_storage_bundles_with_options(request, runtime)

    async def describe_storage_bundles_async(
        self,
        request: main_models.DescribeStorageBundlesRequest,
    ) -> main_models.DescribeStorageBundlesResponse:
        runtime = RuntimeOptions()
        return await self.describe_storage_bundles_with_options_async(request, runtime)

    def describe_tasks_with_options(
        self,
        request: main_models.DescribeTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTasks',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTasksResponse(),
            self.call_api(params, req, runtime)
        )

    async def describe_tasks_with_options_async(
        self,
        request: main_models.DescribeTasksRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DescribeTasksResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.target_id):
            query['TargetId'] = request.target_id
        if not DaraCore.is_null(request.task_id):
            query['TaskId'] = request.task_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DescribeTasks',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DescribeTasksResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def describe_tasks(
        self,
        request: main_models.DescribeTasksRequest,
    ) -> main_models.DescribeTasksResponse:
        runtime = RuntimeOptions()
        return self.describe_tasks_with_options(request, runtime)

    async def describe_tasks_async(
        self,
        request: main_models.DescribeTasksRequest,
    ) -> main_models.DescribeTasksResponse:
        runtime = RuntimeOptions()
        return await self.describe_tasks_with_options_async(request, runtime)

    def disable_gateway_logging_with_options(
        self,
        request: main_models.DisableGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableGatewayLoggingResponse(),
            self.call_api(params, req, runtime)
        )

    async def disable_gateway_logging_with_options_async(
        self,
        request: main_models.DisableGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.DisableGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'DisableGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.DisableGatewayLoggingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def disable_gateway_logging(
        self,
        request: main_models.DisableGatewayLoggingRequest,
    ) -> main_models.DisableGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return self.disable_gateway_logging_with_options(request, runtime)

    async def disable_gateway_logging_async(
        self,
        request: main_models.DisableGatewayLoggingRequest,
    ) -> main_models.DisableGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return await self.disable_gateway_logging_with_options_async(request, runtime)

    def enable_gateway_logging_with_options(
        self,
        request: main_models.EnableGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EnableGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableGatewayLoggingResponse(),
            self.call_api(params, req, runtime)
        )

    async def enable_gateway_logging_with_options_async(
        self,
        request: main_models.EnableGatewayLoggingRequest,
        runtime: RuntimeOptions,
    ) -> main_models.EnableGatewayLoggingResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'EnableGatewayLogging',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.EnableGatewayLoggingResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def enable_gateway_logging(
        self,
        request: main_models.EnableGatewayLoggingRequest,
    ) -> main_models.EnableGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return self.enable_gateway_logging_with_options(request, runtime)

    async def enable_gateway_logging_async(
        self,
        request: main_models.EnableGatewayLoggingRequest,
    ) -> main_models.EnableGatewayLoggingResponse:
        runtime = RuntimeOptions()
        return await self.enable_gateway_logging_with_options_async(request, runtime)

    def expand_cache_disk_with_options(
        self,
        request: main_models.ExpandCacheDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExpandCacheDiskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.new_size_in_gb):
            query['NewSizeInGB'] = request.new_size_in_gb
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ExpandCacheDisk',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExpandCacheDiskResponse(),
            self.call_api(params, req, runtime)
        )

    async def expand_cache_disk_with_options_async(
        self,
        request: main_models.ExpandCacheDiskRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExpandCacheDiskResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.local_file_path):
            query['LocalFilePath'] = request.local_file_path
        if not DaraCore.is_null(request.new_size_in_gb):
            query['NewSizeInGB'] = request.new_size_in_gb
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ExpandCacheDisk',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExpandCacheDiskResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def expand_cache_disk(
        self,
        request: main_models.ExpandCacheDiskRequest,
    ) -> main_models.ExpandCacheDiskResponse:
        runtime = RuntimeOptions()
        return self.expand_cache_disk_with_options(request, runtime)

    async def expand_cache_disk_async(
        self,
        request: main_models.ExpandCacheDiskRequest,
    ) -> main_models.ExpandCacheDiskResponse:
        runtime = RuntimeOptions()
        return await self.expand_cache_disk_with_options_async(request, runtime)

    def expand_gateway_file_share_with_options(
        self,
        request: main_models.ExpandGatewayFileShareRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExpandGatewayFileShareResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ExpandGatewayFileShare',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExpandGatewayFileShareResponse(),
            self.call_api(params, req, runtime)
        )

    async def expand_gateway_file_share_with_options_async(
        self,
        request: main_models.ExpandGatewayFileShareRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExpandGatewayFileShareResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ExpandGatewayFileShare',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExpandGatewayFileShareResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def expand_gateway_file_share(
        self,
        request: main_models.ExpandGatewayFileShareRequest,
    ) -> main_models.ExpandGatewayFileShareResponse:
        runtime = RuntimeOptions()
        return self.expand_gateway_file_share_with_options(request, runtime)

    async def expand_gateway_file_share_async(
        self,
        request: main_models.ExpandGatewayFileShareRequest,
    ) -> main_models.ExpandGatewayFileShareResponse:
        runtime = RuntimeOptions()
        return await self.expand_gateway_file_share_with_options_async(request, runtime)

    def expand_gateway_network_bandwidth_with_options(
        self,
        request: main_models.ExpandGatewayNetworkBandwidthRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExpandGatewayNetworkBandwidthResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.new_network_bandwidth):
            query['NewNetworkBandwidth'] = request.new_network_bandwidth
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ExpandGatewayNetworkBandwidth',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExpandGatewayNetworkBandwidthResponse(),
            self.call_api(params, req, runtime)
        )

    async def expand_gateway_network_bandwidth_with_options_async(
        self,
        request: main_models.ExpandGatewayNetworkBandwidthRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ExpandGatewayNetworkBandwidthResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.new_network_bandwidth):
            query['NewNetworkBandwidth'] = request.new_network_bandwidth
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ExpandGatewayNetworkBandwidth',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ExpandGatewayNetworkBandwidthResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def expand_gateway_network_bandwidth(
        self,
        request: main_models.ExpandGatewayNetworkBandwidthRequest,
    ) -> main_models.ExpandGatewayNetworkBandwidthResponse:
        runtime = RuntimeOptions()
        return self.expand_gateway_network_bandwidth_with_options(request, runtime)

    async def expand_gateway_network_bandwidth_async(
        self,
        request: main_models.ExpandGatewayNetworkBandwidthRequest,
    ) -> main_models.ExpandGatewayNetworkBandwidthResponse:
        runtime = RuntimeOptions()
        return await self.expand_gateway_network_bandwidth_with_options_async(request, runtime)

    def list_alert_events_with_options(
        self,
        request: main_models.ListAlertEventsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertEventsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.first_trigger_timestamp_end_time):
            query['FirstTriggerTimestampEndTime'] = request.first_trigger_timestamp_end_time
        if not DaraCore.is_null(request.first_trigger_timestamp_start_time):
            query['FirstTriggerTimestampStartTime'] = request.first_trigger_timestamp_start_time
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_region_id):
            query['GatewayRegionId'] = request.gateway_region_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.share_index_id):
            query['ShareIndexId'] = request.share_index_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertEvents',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertEventsResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_alert_events_with_options_async(
        self,
        request: main_models.ListAlertEventsRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListAlertEventsResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.first_trigger_timestamp_end_time):
            query['FirstTriggerTimestampEndTime'] = request.first_trigger_timestamp_end_time
        if not DaraCore.is_null(request.first_trigger_timestamp_start_time):
            query['FirstTriggerTimestampStartTime'] = request.first_trigger_timestamp_start_time
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.gateway_region_id):
            query['GatewayRegionId'] = request.gateway_region_id
        if not DaraCore.is_null(request.page_number):
            query['PageNumber'] = request.page_number
        if not DaraCore.is_null(request.page_size):
            query['PageSize'] = request.page_size
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.share_index_id):
            query['ShareIndexId'] = request.share_index_id
        if not DaraCore.is_null(request.status):
            query['Status'] = request.status
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListAlertEvents',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListAlertEventsResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def list_alert_events(
        self,
        request: main_models.ListAlertEventsRequest,
    ) -> main_models.ListAlertEventsResponse:
        runtime = RuntimeOptions()
        return self.list_alert_events_with_options(request, runtime)

    async def list_alert_events_async(
        self,
        request: main_models.ListAlertEventsRequest,
    ) -> main_models.ListAlertEventsResponse:
        runtime = RuntimeOptions()
        return await self.list_alert_events_with_options_async(request, runtime)

    def list_tag_resources_with_options(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ListTagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def list_tag_resources_with_options_async(
        self,
        request: main_models.ListTagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ListTagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.next_token):
            query['NextToken'] = request.next_token
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ListTagResources',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.list_tag_resources_with_options(request, runtime)

    async def list_tag_resources_async(
        self,
        request: main_models.ListTagResourcesRequest,
    ) -> main_models.ListTagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.list_tag_resources_with_options_async(request, runtime)

    def modify_gateway_with_options(
        self,
        request: main_models.ModifyGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_gateway_with_options_async(
        self,
        request: main_models.ModifyGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_gateway(
        self,
        request: main_models.ModifyGatewayRequest,
    ) -> main_models.ModifyGatewayResponse:
        runtime = RuntimeOptions()
        return self.modify_gateway_with_options(request, runtime)

    async def modify_gateway_async(
        self,
        request: main_models.ModifyGatewayRequest,
    ) -> main_models.ModifyGatewayResponse:
        runtime = RuntimeOptions()
        return await self.modify_gateway_with_options_async(request, runtime)

    def modify_gateway_class_with_options(
        self,
        request: main_models.ModifyGatewayClassRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayClassResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_class):
            query['GatewayClass'] = request.gateway_class
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGatewayClass',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayClassResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_gateway_class_with_options_async(
        self,
        request: main_models.ModifyGatewayClassRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayClassResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_class):
            query['GatewayClass'] = request.gateway_class
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGatewayClass',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayClassResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_gateway_class(
        self,
        request: main_models.ModifyGatewayClassRequest,
    ) -> main_models.ModifyGatewayClassResponse:
        runtime = RuntimeOptions()
        return self.modify_gateway_class_with_options(request, runtime)

    async def modify_gateway_class_async(
        self,
        request: main_models.ModifyGatewayClassRequest,
    ) -> main_models.ModifyGatewayClassResponse:
        runtime = RuntimeOptions()
        return await self.modify_gateway_class_with_options_async(request, runtime)

    def modify_gateway_file_share_watermark_with_options(
        self,
        request: main_models.ModifyGatewayFileShareWatermarkRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayFileShareWatermarkResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.watermark):
            query['Watermark'] = request.watermark
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGatewayFileShareWatermark',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayFileShareWatermarkResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_gateway_file_share_watermark_with_options_async(
        self,
        request: main_models.ModifyGatewayFileShareWatermarkRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyGatewayFileShareWatermarkResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.watermark):
            query['Watermark'] = request.watermark
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyGatewayFileShareWatermark',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyGatewayFileShareWatermarkResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_gateway_file_share_watermark(
        self,
        request: main_models.ModifyGatewayFileShareWatermarkRequest,
    ) -> main_models.ModifyGatewayFileShareWatermarkResponse:
        runtime = RuntimeOptions()
        return self.modify_gateway_file_share_watermark_with_options(request, runtime)

    async def modify_gateway_file_share_watermark_async(
        self,
        request: main_models.ModifyGatewayFileShareWatermarkRequest,
    ) -> main_models.ModifyGatewayFileShareWatermarkResponse:
        runtime = RuntimeOptions()
        return await self.modify_gateway_file_share_watermark_with_options_async(request, runtime)

    def modify_storage_bundle_with_options(
        self,
        request: main_models.ModifyStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyStorageBundleResponse(),
            self.call_api(params, req, runtime)
        )

    async def modify_storage_bundle_with_options_async(
        self,
        request: main_models.ModifyStorageBundleRequest,
        runtime: RuntimeOptions,
    ) -> main_models.ModifyStorageBundleResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.description):
            query['Description'] = request.description
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.storage_bundle_id):
            query['StorageBundleId'] = request.storage_bundle_id
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'ModifyStorageBundle',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.ModifyStorageBundleResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def modify_storage_bundle(
        self,
        request: main_models.ModifyStorageBundleRequest,
    ) -> main_models.ModifyStorageBundleResponse:
        runtime = RuntimeOptions()
        return self.modify_storage_bundle_with_options(request, runtime)

    async def modify_storage_bundle_async(
        self,
        request: main_models.ModifyStorageBundleRequest,
    ) -> main_models.ModifyStorageBundleResponse:
        runtime = RuntimeOptions()
        return await self.modify_storage_bundle_with_options_async(request, runtime)

    def open_sgw_service_with_options(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.OpenSgwServiceResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'OpenSgwService',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenSgwServiceResponse(),
            self.call_api(params, req, runtime)
        )

    async def open_sgw_service_with_options_async(
        self,
        runtime: RuntimeOptions,
    ) -> main_models.OpenSgwServiceResponse:
        req = open_api_util_models.OpenApiRequest()
        params = open_api_util_models.Params(
            action = 'OpenSgwService',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.OpenSgwServiceResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def open_sgw_service(self) -> main_models.OpenSgwServiceResponse:
        runtime = RuntimeOptions()
        return self.open_sgw_service_with_options(runtime)

    async def open_sgw_service_async(self) -> main_models.OpenSgwServiceResponse:
        runtime = RuntimeOptions()
        return await self.open_sgw_service_with_options_async(runtime)

    def remove_shares_from_express_sync_with_options(
        self,
        request: main_models.RemoveSharesFromExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveSharesFromExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_id):
            query['ExpressSyncId'] = request.express_sync_id
        if not DaraCore.is_null(request.gateway_shares):
            query['GatewayShares'] = request.gateway_shares
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveSharesFromExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveSharesFromExpressSyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def remove_shares_from_express_sync_with_options_async(
        self,
        request: main_models.RemoveSharesFromExpressSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RemoveSharesFromExpressSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.express_sync_id):
            query['ExpressSyncId'] = request.express_sync_id
        if not DaraCore.is_null(request.gateway_shares):
            query['GatewayShares'] = request.gateway_shares
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RemoveSharesFromExpressSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RemoveSharesFromExpressSyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def remove_shares_from_express_sync(
        self,
        request: main_models.RemoveSharesFromExpressSyncRequest,
    ) -> main_models.RemoveSharesFromExpressSyncResponse:
        runtime = RuntimeOptions()
        return self.remove_shares_from_express_sync_with_options(request, runtime)

    async def remove_shares_from_express_sync_async(
        self,
        request: main_models.RemoveSharesFromExpressSyncRequest,
    ) -> main_models.RemoveSharesFromExpressSyncResponse:
        runtime = RuntimeOptions()
        return await self.remove_shares_from_express_sync_with_options_async(request, runtime)

    def restart_file_shares_with_options(
        self,
        request: main_models.RestartFileSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartFileSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.share_protocol):
            query['ShareProtocol'] = request.share_protocol
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RestartFileShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartFileSharesResponse(),
            self.call_api(params, req, runtime)
        )

    async def restart_file_shares_with_options_async(
        self,
        request: main_models.RestartFileSharesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.RestartFileSharesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.share_protocol):
            query['ShareProtocol'] = request.share_protocol
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'RestartFileShares',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.RestartFileSharesResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def restart_file_shares(
        self,
        request: main_models.RestartFileSharesRequest,
    ) -> main_models.RestartFileSharesResponse:
        runtime = RuntimeOptions()
        return self.restart_file_shares_with_options(request, runtime)

    async def restart_file_shares_async(
        self,
        request: main_models.RestartFileSharesRequest,
    ) -> main_models.RestartFileSharesResponse:
        runtime = RuntimeOptions()
        return await self.restart_file_shares_with_options_async(request, runtime)

    def set_gateway_adinfo_with_options(
        self,
        request: main_models.SetGatewayADInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetGatewayADInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.is_enabled):
            query['IsEnabled'] = request.is_enabled
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_ip):
            query['ServerIp'] = request.server_ip
        if not DaraCore.is_null(request.username):
            query['Username'] = request.username
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetGatewayADInfo',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetGatewayADInfoResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_gateway_adinfo_with_options_async(
        self,
        request: main_models.SetGatewayADInfoRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetGatewayADInfoResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.is_enabled):
            query['IsEnabled'] = request.is_enabled
        if not DaraCore.is_null(request.password):
            query['Password'] = request.password
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_ip):
            query['ServerIp'] = request.server_ip
        if not DaraCore.is_null(request.username):
            query['Username'] = request.username
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetGatewayADInfo',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetGatewayADInfoResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_gateway_adinfo(
        self,
        request: main_models.SetGatewayADInfoRequest,
    ) -> main_models.SetGatewayADInfoResponse:
        runtime = RuntimeOptions()
        return self.set_gateway_adinfo_with_options(request, runtime)

    async def set_gateway_adinfo_async(
        self,
        request: main_models.SetGatewayADInfoRequest,
    ) -> main_models.SetGatewayADInfoResponse:
        runtime = RuntimeOptions()
        return await self.set_gateway_adinfo_with_options_async(request, runtime)

    def set_gateway_dnswith_options(
        self,
        request: main_models.SetGatewayDNSRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetGatewayDNSResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dns_server):
            query['DnsServer'] = request.dns_server
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetGatewayDNS',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetGatewayDNSResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_gateway_dnswith_options_async(
        self,
        request: main_models.SetGatewayDNSRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetGatewayDNSResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.dns_server):
            query['DnsServer'] = request.dns_server
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetGatewayDNS',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetGatewayDNSResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_gateway_dns(
        self,
        request: main_models.SetGatewayDNSRequest,
    ) -> main_models.SetGatewayDNSResponse:
        runtime = RuntimeOptions()
        return self.set_gateway_dnswith_options(request, runtime)

    async def set_gateway_dns_async(
        self,
        request: main_models.SetGatewayDNSRequest,
    ) -> main_models.SetGatewayDNSResponse:
        runtime = RuntimeOptions()
        return await self.set_gateway_dnswith_options_async(request, runtime)

    def set_gateway_smbsecurity_strategy_with_options(
        self,
        request: main_models.SetGatewaySMBSecurityStrategyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetGatewaySMBSecurityStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_strategy):
            query['SecurityStrategy'] = request.security_strategy
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.smb_encrypt_strategy):
            query['SmbEncryptStrategy'] = request.smb_encrypt_strategy
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetGatewaySMBSecurityStrategy',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetGatewaySMBSecurityStrategyResponse(),
            self.call_api(params, req, runtime)
        )

    async def set_gateway_smbsecurity_strategy_with_options_async(
        self,
        request: main_models.SetGatewaySMBSecurityStrategyRequest,
        runtime: RuntimeOptions,
    ) -> main_models.SetGatewaySMBSecurityStrategyResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_strategy):
            query['SecurityStrategy'] = request.security_strategy
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.smb_encrypt_strategy):
            query['SmbEncryptStrategy'] = request.smb_encrypt_strategy
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'SetGatewaySMBSecurityStrategy',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.SetGatewaySMBSecurityStrategyResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def set_gateway_smbsecurity_strategy(
        self,
        request: main_models.SetGatewaySMBSecurityStrategyRequest,
    ) -> main_models.SetGatewaySMBSecurityStrategyResponse:
        runtime = RuntimeOptions()
        return self.set_gateway_smbsecurity_strategy_with_options(request, runtime)

    async def set_gateway_smbsecurity_strategy_async(
        self,
        request: main_models.SetGatewaySMBSecurityStrategyRequest,
    ) -> main_models.SetGatewaySMBSecurityStrategyResponse:
        runtime = RuntimeOptions()
        return await self.set_gateway_smbsecurity_strategy_with_options_async(request, runtime)

    def tag_resources_with_options(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def tag_resources_with_options_async(
        self,
        request: main_models.TagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.tag):
            query['Tag'] = request.tag
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TagResources',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.tag_resources_with_options(request, runtime)

    async def tag_resources_async(
        self,
        request: main_models.TagResourcesRequest,
    ) -> main_models.TagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.tag_resources_with_options_async(request, runtime)

    def trigger_gateway_remote_sync_with_options(
        self,
        request: main_models.TriggerGatewayRemoteSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TriggerGatewayRemoteSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.path):
            query['Path'] = request.path
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TriggerGatewayRemoteSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerGatewayRemoteSyncResponse(),
            self.call_api(params, req, runtime)
        )

    async def trigger_gateway_remote_sync_with_options_async(
        self,
        request: main_models.TriggerGatewayRemoteSyncRequest,
        runtime: RuntimeOptions,
    ) -> main_models.TriggerGatewayRemoteSyncResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.path):
            query['Path'] = request.path
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'TriggerGatewayRemoteSync',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.TriggerGatewayRemoteSyncResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def trigger_gateway_remote_sync(
        self,
        request: main_models.TriggerGatewayRemoteSyncRequest,
    ) -> main_models.TriggerGatewayRemoteSyncResponse:
        runtime = RuntimeOptions()
        return self.trigger_gateway_remote_sync_with_options(request, runtime)

    async def trigger_gateway_remote_sync_async(
        self,
        request: main_models.TriggerGatewayRemoteSyncRequest,
    ) -> main_models.TriggerGatewayRemoteSyncResponse:
        runtime = RuntimeOptions()
        return await self.trigger_gateway_remote_sync_with_options_async(request, runtime)

    def untag_resources_with_options(
        self,
        request: main_models.UntagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.tag_key):
            query['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UntagResourcesResponse(),
            self.call_api(params, req, runtime)
        )

    async def untag_resources_with_options_async(
        self,
        request: main_models.UntagResourcesRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UntagResourcesResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.all):
            query['All'] = request.all
        if not DaraCore.is_null(request.region_id):
            query['RegionId'] = request.region_id
        if not DaraCore.is_null(request.resource_id):
            query['ResourceId'] = request.resource_id
        if not DaraCore.is_null(request.resource_region_id):
            query['ResourceRegionId'] = request.resource_region_id
        if not DaraCore.is_null(request.resource_type):
            query['ResourceType'] = request.resource_type
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.tag_key):
            query['TagKey'] = request.tag_key
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UntagResources',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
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
        return self.untag_resources_with_options(request, runtime)

    async def untag_resources_async(
        self,
        request: main_models.UntagResourcesRequest,
    ) -> main_models.UntagResourcesResponse:
        runtime = RuntimeOptions()
        return await self.untag_resources_with_options_async(request, runtime)

    def update_gateway_block_volume_with_options(
        self,
        request: main_models.UpdateGatewayBlockVolumeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateGatewayBlockVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.chap_enabled):
            query['ChapEnabled'] = request.chap_enabled
        if not DaraCore.is_null(request.chap_in_password):
            query['ChapInPassword'] = request.chap_in_password
        if not DaraCore.is_null(request.chap_in_user):
            query['ChapInUser'] = request.chap_in_user
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.size):
            query['Size'] = request.size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateGatewayBlockVolume',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateGatewayBlockVolumeResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_gateway_block_volume_with_options_async(
        self,
        request: main_models.UpdateGatewayBlockVolumeRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateGatewayBlockVolumeResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.chap_enabled):
            query['ChapEnabled'] = request.chap_enabled
        if not DaraCore.is_null(request.chap_in_password):
            query['ChapInPassword'] = request.chap_in_password
        if not DaraCore.is_null(request.chap_in_user):
            query['ChapInUser'] = request.chap_in_user
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.size):
            query['Size'] = request.size
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateGatewayBlockVolume',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateGatewayBlockVolumeResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_gateway_block_volume(
        self,
        request: main_models.UpdateGatewayBlockVolumeRequest,
    ) -> main_models.UpdateGatewayBlockVolumeResponse:
        runtime = RuntimeOptions()
        return self.update_gateway_block_volume_with_options(request, runtime)

    async def update_gateway_block_volume_async(
        self,
        request: main_models.UpdateGatewayBlockVolumeRequest,
    ) -> main_models.UpdateGatewayBlockVolumeResponse:
        runtime = RuntimeOptions()
        return await self.update_gateway_block_volume_with_options_async(request, runtime)

    def update_gateway_file_share_with_options(
        self,
        request: main_models.UpdateGatewayFileShareRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateGatewayFileShareResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_based_enumeration):
            query['AccessBasedEnumeration'] = request.access_based_enumeration
        if not DaraCore.is_null(request.backend_limit):
            query['BackendLimit'] = request.backend_limit
        if not DaraCore.is_null(request.browsable):
            query['Browsable'] = request.browsable
        if not DaraCore.is_null(request.bypass_cache_read):
            query['BypassCacheRead'] = request.bypass_cache_read
        if not DaraCore.is_null(request.cache_mode):
            query['CacheMode'] = request.cache_mode
        if not DaraCore.is_null(request.client_side_cmk):
            query['ClientSideCmk'] = request.client_side_cmk
        if not DaraCore.is_null(request.client_side_encryption):
            query['ClientSideEncryption'] = request.client_side_encryption
        if not DaraCore.is_null(request.direct_io):
            query['DirectIO'] = request.direct_io
        if not DaraCore.is_null(request.download_limit):
            query['DownloadLimit'] = request.download_limit
        if not DaraCore.is_null(request.fast_reclaim):
            query['FastReclaim'] = request.fast_reclaim
        if not DaraCore.is_null(request.frontend_limit):
            query['FrontendLimit'] = request.frontend_limit
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.ignore_delete):
            query['IgnoreDelete'] = request.ignore_delete
        if not DaraCore.is_null(request.in_place):
            query['InPlace'] = request.in_place
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.kms_rotate_period):
            query['KmsRotatePeriod'] = request.kms_rotate_period
        if not DaraCore.is_null(request.lag_period):
            query['LagPeriod'] = request.lag_period
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.nfs_v4optimization):
            query['NfsV4Optimization'] = request.nfs_v4optimization
        if not DaraCore.is_null(request.polling_interval):
            query['PollingInterval'] = request.polling_interval
        if not DaraCore.is_null(request.read_only_client_list):
            query['ReadOnlyClientList'] = request.read_only_client_list
        if not DaraCore.is_null(request.read_only_user_list):
            query['ReadOnlyUserList'] = request.read_only_user_list
        if not DaraCore.is_null(request.read_write_client_list):
            query['ReadWriteClientList'] = request.read_write_client_list
        if not DaraCore.is_null(request.read_write_user_list):
            query['ReadWriteUserList'] = request.read_write_user_list
        if not DaraCore.is_null(request.remote_sync):
            query['RemoteSync'] = request.remote_sync
        if not DaraCore.is_null(request.remote_sync_download):
            query['RemoteSyncDownload'] = request.remote_sync_download
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_side_algorithm):
            query['ServerSideAlgorithm'] = request.server_side_algorithm
        if not DaraCore.is_null(request.server_side_cmk):
            query['ServerSideCmk'] = request.server_side_cmk
        if not DaraCore.is_null(request.server_side_encryption):
            query['ServerSideEncryption'] = request.server_side_encryption
        if not DaraCore.is_null(request.squash):
            query['Squash'] = request.squash
        if not DaraCore.is_null(request.transfer_acceleration):
            query['TransferAcceleration'] = request.transfer_acceleration
        if not DaraCore.is_null(request.windows_acl):
            query['WindowsAcl'] = request.windows_acl
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateGatewayFileShare',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateGatewayFileShareResponse(),
            self.call_api(params, req, runtime)
        )

    async def update_gateway_file_share_with_options_async(
        self,
        request: main_models.UpdateGatewayFileShareRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpdateGatewayFileShareResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.access_based_enumeration):
            query['AccessBasedEnumeration'] = request.access_based_enumeration
        if not DaraCore.is_null(request.backend_limit):
            query['BackendLimit'] = request.backend_limit
        if not DaraCore.is_null(request.browsable):
            query['Browsable'] = request.browsable
        if not DaraCore.is_null(request.bypass_cache_read):
            query['BypassCacheRead'] = request.bypass_cache_read
        if not DaraCore.is_null(request.cache_mode):
            query['CacheMode'] = request.cache_mode
        if not DaraCore.is_null(request.client_side_cmk):
            query['ClientSideCmk'] = request.client_side_cmk
        if not DaraCore.is_null(request.client_side_encryption):
            query['ClientSideEncryption'] = request.client_side_encryption
        if not DaraCore.is_null(request.direct_io):
            query['DirectIO'] = request.direct_io
        if not DaraCore.is_null(request.download_limit):
            query['DownloadLimit'] = request.download_limit
        if not DaraCore.is_null(request.fast_reclaim):
            query['FastReclaim'] = request.fast_reclaim
        if not DaraCore.is_null(request.frontend_limit):
            query['FrontendLimit'] = request.frontend_limit
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.ignore_delete):
            query['IgnoreDelete'] = request.ignore_delete
        if not DaraCore.is_null(request.in_place):
            query['InPlace'] = request.in_place
        if not DaraCore.is_null(request.index_id):
            query['IndexId'] = request.index_id
        if not DaraCore.is_null(request.kms_rotate_period):
            query['KmsRotatePeriod'] = request.kms_rotate_period
        if not DaraCore.is_null(request.lag_period):
            query['LagPeriod'] = request.lag_period
        if not DaraCore.is_null(request.name):
            query['Name'] = request.name
        if not DaraCore.is_null(request.nfs_v4optimization):
            query['NfsV4Optimization'] = request.nfs_v4optimization
        if not DaraCore.is_null(request.polling_interval):
            query['PollingInterval'] = request.polling_interval
        if not DaraCore.is_null(request.read_only_client_list):
            query['ReadOnlyClientList'] = request.read_only_client_list
        if not DaraCore.is_null(request.read_only_user_list):
            query['ReadOnlyUserList'] = request.read_only_user_list
        if not DaraCore.is_null(request.read_write_client_list):
            query['ReadWriteClientList'] = request.read_write_client_list
        if not DaraCore.is_null(request.read_write_user_list):
            query['ReadWriteUserList'] = request.read_write_user_list
        if not DaraCore.is_null(request.remote_sync):
            query['RemoteSync'] = request.remote_sync
        if not DaraCore.is_null(request.remote_sync_download):
            query['RemoteSyncDownload'] = request.remote_sync_download
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        if not DaraCore.is_null(request.server_side_algorithm):
            query['ServerSideAlgorithm'] = request.server_side_algorithm
        if not DaraCore.is_null(request.server_side_cmk):
            query['ServerSideCmk'] = request.server_side_cmk
        if not DaraCore.is_null(request.server_side_encryption):
            query['ServerSideEncryption'] = request.server_side_encryption
        if not DaraCore.is_null(request.squash):
            query['Squash'] = request.squash
        if not DaraCore.is_null(request.transfer_acceleration):
            query['TransferAcceleration'] = request.transfer_acceleration
        if not DaraCore.is_null(request.windows_acl):
            query['WindowsAcl'] = request.windows_acl
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpdateGatewayFileShare',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpdateGatewayFileShareResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def update_gateway_file_share(
        self,
        request: main_models.UpdateGatewayFileShareRequest,
    ) -> main_models.UpdateGatewayFileShareResponse:
        runtime = RuntimeOptions()
        return self.update_gateway_file_share_with_options(request, runtime)

    async def update_gateway_file_share_async(
        self,
        request: main_models.UpdateGatewayFileShareRequest,
    ) -> main_models.UpdateGatewayFileShareResponse:
        runtime = RuntimeOptions()
        return await self.update_gateway_file_share_with_options_async(request, runtime)

    def upgrade_gateway_with_options(
        self,
        request: main_models.UpgradeGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpgradeGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpgradeGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpgradeGatewayResponse(),
            self.call_api(params, req, runtime)
        )

    async def upgrade_gateway_with_options_async(
        self,
        request: main_models.UpgradeGatewayRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UpgradeGatewayResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UpgradeGateway',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UpgradeGatewayResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upgrade_gateway(
        self,
        request: main_models.UpgradeGatewayRequest,
    ) -> main_models.UpgradeGatewayResponse:
        runtime = RuntimeOptions()
        return self.upgrade_gateway_with_options(request, runtime)

    async def upgrade_gateway_async(
        self,
        request: main_models.UpgradeGatewayRequest,
    ) -> main_models.UpgradeGatewayResponse:
        runtime = RuntimeOptions()
        return await self.upgrade_gateway_with_options_async(request, runtime)

    def upload_gateway_log_with_options(
        self,
        request: main_models.UploadGatewayLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UploadGatewayLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UploadGatewayLog',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UploadGatewayLogResponse(),
            self.call_api(params, req, runtime)
        )

    async def upload_gateway_log_with_options_async(
        self,
        request: main_models.UploadGatewayLogRequest,
        runtime: RuntimeOptions,
    ) -> main_models.UploadGatewayLogResponse:
        request.validate()
        query = {}
        if not DaraCore.is_null(request.gateway_id):
            query['GatewayId'] = request.gateway_id
        if not DaraCore.is_null(request.security_token):
            query['SecurityToken'] = request.security_token
        req = open_api_util_models.OpenApiRequest(
            query = Utils.query(query)
        )
        params = open_api_util_models.Params(
            action = 'UploadGatewayLog',
            version = '2018-05-11',
            protocol = 'HTTPS',
            pathname = '/',
            method = 'POST',
            auth_type = 'AK',
            style = 'RPC',
            req_body_type = 'formData',
            body_type = 'json'
        )
        return DaraCore.from_map(
            main_models.UploadGatewayLogResponse(),
            await self.call_api_async(params, req, runtime)
        )

    def upload_gateway_log(
        self,
        request: main_models.UploadGatewayLogRequest,
    ) -> main_models.UploadGatewayLogResponse:
        runtime = RuntimeOptions()
        return self.upload_gateway_log_with_options(request, runtime)

    async def upload_gateway_log_async(
        self,
        request: main_models.UploadGatewayLogRequest,
    ) -> main_models.UploadGatewayLogResponse:
        runtime = RuntimeOptions()
        return await self.upload_gateway_log_with_options_async(request, runtime)
