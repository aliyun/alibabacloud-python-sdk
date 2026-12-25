# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateGatewayBlockVolumeRequest(DaraModel):
    def __init__(
        self,
        cache_mode: str = None,
        chap_enabled: bool = None,
        chap_in_password: str = None,
        chap_in_user: str = None,
        chunk_size: int = None,
        gateway_id: str = None,
        local_file_path: str = None,
        name: str = None,
        oss_bucket_name: str = None,
        oss_bucket_region_id: str = None,
        oss_bucket_ssl: bool = None,
        oss_endpoint: str = None,
        recovery: bool = None,
        security_token: str = None,
        size: int = None,
        volume_protocol: str = None,
    ):
        # The cache mode of the block volume. Default value: Cache. Valid values:
        # 
        # - Cache: cache mode.
        # 
        # - WriteThrough: write-through mode.
        # 
        # > 
        # > - This parameter is required.
        # > - In cache mode, read and write operations preferentially access the local cache of the gateway. In write-through mode, read and write operations directly access the OSS bucket in the cloud. In most cases, the cache mode provides better read and write performance.
        self.cache_mode = cache_mode
        # Specifies whether to enable Challenge-Handshake Authentication Protocol (CHAP) authentication for iSCSI access to the block volume. Currently, only CHAP inbound authentication is supported.
        # 
        # Default value: false.
        self.chap_enabled = chap_enabled
        # The password for inbound authentication when CHAP authentication is enabled for iSCSI access to the block volume. The password must be 12 to 16 characters in length, and can contain letters, digits, and the following special characters: !, @, #, $, %, ^, &amp;, and *.
        # 
        # > This parameter does not take effect if CHAP authentication is disabled.
        self.chap_in_password = chap_in_password
        # The username for inbound authentication when CHAP authentication is enabled for iSCSI access to the block volume. The username must be 1 to 32 characters in length, and can contain letters and digits.
        # 
        # > This parameter does not take effect if CHAP authentication is disabled.
        self.chap_in_user = chap_in_user
        # The storage allocation unit of the block volume. This is the minimum allocation unit of the block volume. For optimal storage efficiency, we recommend that you set this parameter to the same value as the storage allocation unit of your application. Unit: bytes. Valid values:
        # 
        # - 8192
        # 
        # - 16384
        # 
        # - 32768
        # 
        # - 65536
        # 
        # - 131072
        # 
        # Default value: 32768.
        # 
        # > This parameter does not take effect if recovery is enabled.
        self.chunk_size = chunk_size
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The internal device name of the cache disk used by the block volume. You can obtain the name by calling the DescribeGatewayCaches operation.
        # 
        # > 
        # > - If CacheMode is set to Cache, LocalFilePath is required.
        # > - If CacheMode is set to WriteThrough, this parameter does not take effect.
        self.local_file_path = local_file_path
        # The name of the block volume. The name must be 1 to 32 characters in length, and can contain lowercase letters and digits. It must start with a lowercase letter.
        # 
        # This parameter is required.
        self.name = name
        # The name of the OSS bucket that corresponds to the block volume.
        # 
        # > Block volumes do not support OSS buckets with the back-to-origin feature.
        # 
        # This parameter is required.
        self.oss_bucket_name = oss_bucket_name
        # The ID of the region where the OSS bucket that corresponds to the block volume is located.
        self.oss_bucket_region_id = oss_bucket_region_id
        # Specifies whether to enable SSL access to the OSS bucket for the block volume.
        # 
        # Default value: true.
        self.oss_bucket_ssl = oss_bucket_ssl
        # The endpoint of the region where the OSS bucket that corresponds to the block volume is located.
        # 
        # > Endpoints are classified into internal endpoints and public endpoints. If the OSS bucket and the gateway are in the same region, we recommend that you use an internal endpoint, such as oss-cn-shanghai-internal.aliyuncs.com.
        # 
        # This parameter is required.
        self.oss_endpoint = oss_endpoint
        # Specifies whether to enable recovery for the block volume. If recovery is enabled and the OSS bucket was previously used as cloud storage for a block volume, the gateway attempts to use the metadata set in the bucket to recover the block volume.
        # 
        # Default value: false. A new block volume is created by using the OSS bucket.
        self.recovery = recovery
        self.security_token = security_token
        # The capacity of the block volume. Unit: GB. Valid values:
        # 
        # 1 to 262144.
        # 
        # Default value: 100.
        # 
        # > This parameter does not take effect if recovery is enabled.
        self.size = size
        # The protocol of the block volume. Valid value: iSCSI.
        # 
        # This parameter is required.
        self.volume_protocol = volume_protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache_mode is not None:
            result['CacheMode'] = self.cache_mode

        if self.chap_enabled is not None:
            result['ChapEnabled'] = self.chap_enabled

        if self.chap_in_password is not None:
            result['ChapInPassword'] = self.chap_in_password

        if self.chap_in_user is not None:
            result['ChapInUser'] = self.chap_in_user

        if self.chunk_size is not None:
            result['ChunkSize'] = self.chunk_size

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.local_file_path is not None:
            result['LocalFilePath'] = self.local_file_path

        if self.name is not None:
            result['Name'] = self.name

        if self.oss_bucket_name is not None:
            result['OssBucketName'] = self.oss_bucket_name

        if self.oss_bucket_region_id is not None:
            result['OssBucketRegionId'] = self.oss_bucket_region_id

        if self.oss_bucket_ssl is not None:
            result['OssBucketSsl'] = self.oss_bucket_ssl

        if self.oss_endpoint is not None:
            result['OssEndpoint'] = self.oss_endpoint

        if self.recovery is not None:
            result['Recovery'] = self.recovery

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.size is not None:
            result['Size'] = self.size

        if self.volume_protocol is not None:
            result['VolumeProtocol'] = self.volume_protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CacheMode') is not None:
            self.cache_mode = m.get('CacheMode')

        if m.get('ChapEnabled') is not None:
            self.chap_enabled = m.get('ChapEnabled')

        if m.get('ChapInPassword') is not None:
            self.chap_in_password = m.get('ChapInPassword')

        if m.get('ChapInUser') is not None:
            self.chap_in_user = m.get('ChapInUser')

        if m.get('ChunkSize') is not None:
            self.chunk_size = m.get('ChunkSize')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('LocalFilePath') is not None:
            self.local_file_path = m.get('LocalFilePath')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OssBucketName') is not None:
            self.oss_bucket_name = m.get('OssBucketName')

        if m.get('OssBucketRegionId') is not None:
            self.oss_bucket_region_id = m.get('OssBucketRegionId')

        if m.get('OssBucketSsl') is not None:
            self.oss_bucket_ssl = m.get('OssBucketSsl')

        if m.get('OssEndpoint') is not None:
            self.oss_endpoint = m.get('OssEndpoint')

        if m.get('Recovery') is not None:
            self.recovery = m.get('Recovery')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('VolumeProtocol') is not None:
            self.volume_protocol = m.get('VolumeProtocol')

        return self

