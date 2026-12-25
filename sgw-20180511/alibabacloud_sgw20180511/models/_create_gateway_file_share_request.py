# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class CreateGatewayFileShareRequest(DaraModel):
    def __init__(
        self,
        access_based_enumeration: bool = None,
        backend_limit: int = None,
        bind_ipaddr: str = None,
        browsable: bool = None,
        bucket_infos: List[main_models.CreateGatewayFileShareRequestBucketInfos] = None,
        bucket_stub: bool = None,
        bypass_cache_read: bool = None,
        cache_mode: str = None,
        client_side_cmk: str = None,
        client_side_encryption: bool = None,
        direct_io: bool = None,
        download_limit: int = None,
        fast_reclaim: bool = None,
        frontend_limit: int = None,
        gateway_id: str = None,
        ignore_delete: bool = None,
        in_place: bool = None,
        kms_rotate_period: int = None,
        lag_period: int = None,
        local_file_path: str = None,
        name: str = None,
        nfs_v4optimization: bool = None,
        oss_bucket_name: str = None,
        oss_bucket_region_id: str = None,
        oss_bucket_ssl: bool = None,
        oss_endpoint: str = None,
        partial_sync_paths: str = None,
        path_prefix: str = None,
        polling_interval: int = None,
        read_only_client_list: str = None,
        read_only_user_list: str = None,
        read_write_client_list: str = None,
        read_write_user_list: str = None,
        remote_sync: bool = None,
        remote_sync_download: bool = None,
        security_token: str = None,
        server_side_algorithm: str = None,
        server_side_cmk: str = None,
        server_side_encryption: bool = None,
        share_protocol: str = None,
        squash: str = None,
        support_archive: bool = None,
        transfer_acceleration: bool = None,
        windows_acl: bool = None,
    ):
        # Specifies whether Windows access-based enumeration (ABE) is enabled for the file share over the SMB protocol. This feature takes effect only when the WindowsAcl parameter is set to true. Valid values:
        # 
        # - false (default): no
        # - true: yes
        # 
        # > This parameter is supported by gateways of version 1.0.45 or later.
        self.access_based_enumeration = access_based_enumeration
        # The maximum upload speed of the file share. Unit: MB/s. Valid values: 0 to 1280. Default value: 0, which indicates no limit.
        # > If the maximum write speed is limited, the maximum upload speed cannot be less than the maximum write speed.
        self.backend_limit = backend_limit
        # The virtual mount IP address bound to the share. This parameter is used only for high-availability gateways.
        self.bind_ipaddr = bind_ipaddr
        # Specifies whether the file share is browsable over the SMB protocol, which means whether it can be discovered in Network Neighborhood. Valid values:
        # 
        # - true (default): yes
        # 
        # - false: no
        # 
        # > 
        # > - This parameter is invalid for the NFS protocol.
        self.browsable = browsable
        # **[Deprecated]** This parameter is deprecated.
        self.bucket_infos = bucket_infos
        # Specifies whether to enable multi-bucket aggregation. A value of false indicates that multi-bucket aggregation is disabled.
        self.bucket_stub = bucket_stub
        # Specifies whether to read data directly from OSS. Valid values:
        # 
        # - true: yes
        # 
        # - false (default): no
        self.bypass_cache_read = bypass_cache_read
        # The cache mode of the file share. Valid values:
        # 
        # - Cache: cache mode
        # 
        # - Sync: replication mode
        self.cache_mode = cache_mode
        # **[Deprecated]** This parameter is deprecated.
        self.client_side_cmk = client_side_cmk
        # **[Deprecated]** This parameter is deprecated.
        self.client_side_encryption = client_side_encryption
        # **[Deprecated]** This parameter is deprecated.
        self.direct_io = direct_io
        # The maximum download speed of the file share. Unit: MB/s. Valid values: 0 to 1280. A value of 0 indicates no limit.
        # >- This parameter can be configured only in replication mode when file data download is enabled. - This parameter takes effect only when reverse synchronization is enabled for the file share or the file share is added to an express synchronization group. - This parameter is supported by gateways of version 1.3.0 or later.
        self.download_limit = download_limit
        # Specifies whether upload optimization is enabled for the file share. This feature is suitable for scenarios where data is used for pure backup to the cloud. Valid values:
        # 
        # - false (default): no
        # - true: yes
        # 
        # > This parameter is supported by gateways of version 1.0.39 or later.
        self.fast_reclaim = fast_reclaim
        # The maximum write speed of the file share. Unit: MB/s. Valid values: 0 to 1280. Default value: 0, which indicates no limit.
        self.frontend_limit = frontend_limit
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # Specifies whether delete operations are ignored for the file share. If this feature is enabled, deleting a file on the gateway does not delete the corresponding file in OSS. Valid values:
        # 
        # - false (default): no
        # - true: yes
        # 
        # > This parameter is supported by gateways of version 1.0.40 or later.
        self.ignore_delete = ignore_delete
        # **[Deprecated]** This parameter is deprecated. Do not set this parameter.
        self.in_place = in_place
        # **[Deprecated]** This parameter is deprecated.
        self.kms_rotate_period = kms_rotate_period
        # The synchronization latency, which is the delay for synchronizing data from the local cache of the gateway to OSS. Unit: seconds. Valid values: 5 to 120. Default value: 5.
        # > This parameter is supported by gateways of version 1.0.40 or later.
        self.lag_period = lag_period
        # The internal device name of the cache disk used by the file share. You can call the DescribeGatewayCaches operation to obtain the device name.
        # 
        # This parameter is required.
        self.local_file_path = local_file_path
        # The name of the file share. The name must be 1 to 255 characters in length and can contain uppercase and lowercase letters, digits, periods (.), underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.name = name
        # Specifies whether NFS v4 optimization is enabled for the file share over the NFS protocol to improve the efficiency of mounting and uploading. Valid values:
        # 
        # - false (default): no
        # 
        # - true: yes
        # 
        # > After this feature is enabled, mounting over NFS v3 is not supported. This parameter is supported by gateways of version 1.2.0 or later.
        self.nfs_v4optimization = nfs_v4optimization
        # The name of the OSS bucket that corresponds to the file share.
        # 
        # >
        # > - File shares do not support OSS buckets of the Cold Archive storage class or OSS buckets that have the back-to-origin feature enabled.
        # > - If the multi-bucket aggregation feature is enabled, separate multiple bucket names with commas (,).
        # 
        # This parameter is required.
        self.oss_bucket_name = oss_bucket_name
        # The region where the OSS bucket that corresponds to the file share is located.
        # > 
        # > - If the gateway version is 2.0.0 or later and this parameter is correctly specified, the gateway uses the OSS v4 signature algorithm to access data in the OSS bucket.
        # > - If the gateway version is earlier than 2.0.0 or this parameter is not correctly specified, the gateway uses the OSS v1 signature algorithm to access data in the OSS bucket.
        self.oss_bucket_region_id = oss_bucket_region_id
        # Specifies whether SSL access to the OSS bucket is enabled for the file share. Valid values:
        # 
        # - true (default): yes
        # 
        # - false: no
        self.oss_bucket_ssl = oss_bucket_ssl
        # The endpoint of the region where the OSS bucket that corresponds to the file share is located.
        # > You can use an internal network or public endpoint. If the OSS bucket and the gateway are in the same region, use an internal network endpoint, such as oss-cn-hangzhou-internal.aliyuncs.com.
        # 
        # This parameter is required.
        self.oss_endpoint = oss_endpoint
        # The collection of directory paths that use replication mode. Only the specified directories use replication mode.
        # > To configure this parameter, contact Alibaba Cloud to apply for whitelist access.
        self.partial_sync_paths = partial_sync_paths
        # The subdirectory path in the OSS bucket that corresponds to the file share. If this parameter is left empty, the root directory of the bucket is used.
        self.path_prefix = path_prefix
        # The reverse synchronization interval for the file share. Valid values: 15 to 36000.
        # 
        # > If replication mode and reverse synchronization with file data download are enabled, the valid values are 3600 to 36000.
        self.polling_interval = polling_interval
        # The list of clients that have read-only permissions on the file share over the NFS protocol. You can specify IP addresses or IP address ranges. Separate multiple clients with commas (,).
        self.read_only_client_list = read_only_client_list
        # The list of users who have read-only permissions on the file share over the SMB protocol. Separate multiple users with commas (,).
        # 
        # > 
        # > - This parameter is invalid for the NFS protocol.
        self.read_only_user_list = read_only_user_list
        # The list of clients that have read and write permissions on the file share over the NFS protocol. You can specify IP addresses or IP address ranges. Separate multiple clients with commas (,).
        self.read_write_client_list = read_write_client_list
        # The list of users who have read and write permissions on the file share over the SMB protocol. Separate multiple users with commas (,).
        # >
        # > - This parameter is invalid for the NFS protocol.
        self.read_write_user_list = read_write_user_list
        # Specifies whether reverse synchronization is enabled for the file share. Valid values:
        # 
        # - false (default): no
        # 
        # - true: yes
        self.remote_sync = remote_sync
        # Specifies whether to download file data in replication mode. Valid values:
        # 
        # - false (default): no
        # - true: yes
        # 
        # > This parameter takes effect only when reverse synchronization is enabled for the share or the share is added to an express synchronization group.
        self.remote_sync_download = remote_sync_download
        self.security_token = security_token
        # **[Deprecated]** This parameter is deprecated.
        self.server_side_algorithm = server_side_algorithm
        # **[Deprecated]** This parameter is deprecated.
        self.server_side_cmk = server_side_cmk
        # **[Deprecated]** This parameter is deprecated.
        self.server_side_encryption = server_side_encryption
        # The file share protocol. Valid values:
        # 
        # - NFS
        # 
        # - SMB
        # 
        # This parameter is required.
        self.share_protocol = share_protocol
        # The user mapping for the file share over the NFS protocol. Valid values:
        # 
        # - none (default)
        # 
        # - root_squash
        # 
        # - all_squash
        # 
        # - all_anonymous
        self.squash = squash
        # **[Deprecated]** This parameter is deprecated. Do not set this parameter.
        self.support_archive = support_archive
        # Specifies whether the transfer acceleration feature is enabled for the file share. This feature requires that transfer acceleration is enabled for the corresponding OSS bucket.
        # > This parameter is supported by gateways of version 1.3.0 or later.
        self.transfer_acceleration = transfer_acceleration
        # Specifies whether permission control by using Windows access control lists (ACLs) is enabled for the file share over the SMB protocol. This feature requires an Active Directory (AD) domain. Valid values:
        # 
        # - false (default): no
        # - true: yes
        # 
        # > This parameter is supported by gateways of version 1.0.45 or later.
        self.windows_acl = windows_acl

    def validate(self):
        if self.bucket_infos:
            for v1 in self.bucket_infos:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_based_enumeration is not None:
            result['AccessBasedEnumeration'] = self.access_based_enumeration

        if self.backend_limit is not None:
            result['BackendLimit'] = self.backend_limit

        if self.bind_ipaddr is not None:
            result['BindIPAddr'] = self.bind_ipaddr

        if self.browsable is not None:
            result['Browsable'] = self.browsable

        result['BucketInfos'] = []
        if self.bucket_infos is not None:
            for k1 in self.bucket_infos:
                result['BucketInfos'].append(k1.to_map() if k1 else None)

        if self.bucket_stub is not None:
            result['BucketStub'] = self.bucket_stub

        if self.bypass_cache_read is not None:
            result['BypassCacheRead'] = self.bypass_cache_read

        if self.cache_mode is not None:
            result['CacheMode'] = self.cache_mode

        if self.client_side_cmk is not None:
            result['ClientSideCmk'] = self.client_side_cmk

        if self.client_side_encryption is not None:
            result['ClientSideEncryption'] = self.client_side_encryption

        if self.direct_io is not None:
            result['DirectIO'] = self.direct_io

        if self.download_limit is not None:
            result['DownloadLimit'] = self.download_limit

        if self.fast_reclaim is not None:
            result['FastReclaim'] = self.fast_reclaim

        if self.frontend_limit is not None:
            result['FrontendLimit'] = self.frontend_limit

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.ignore_delete is not None:
            result['IgnoreDelete'] = self.ignore_delete

        if self.in_place is not None:
            result['InPlace'] = self.in_place

        if self.kms_rotate_period is not None:
            result['KmsRotatePeriod'] = self.kms_rotate_period

        if self.lag_period is not None:
            result['LagPeriod'] = self.lag_period

        if self.local_file_path is not None:
            result['LocalFilePath'] = self.local_file_path

        if self.name is not None:
            result['Name'] = self.name

        if self.nfs_v4optimization is not None:
            result['NfsV4Optimization'] = self.nfs_v4optimization

        if self.oss_bucket_name is not None:
            result['OssBucketName'] = self.oss_bucket_name

        if self.oss_bucket_region_id is not None:
            result['OssBucketRegionId'] = self.oss_bucket_region_id

        if self.oss_bucket_ssl is not None:
            result['OssBucketSsl'] = self.oss_bucket_ssl

        if self.oss_endpoint is not None:
            result['OssEndpoint'] = self.oss_endpoint

        if self.partial_sync_paths is not None:
            result['PartialSyncPaths'] = self.partial_sync_paths

        if self.path_prefix is not None:
            result['PathPrefix'] = self.path_prefix

        if self.polling_interval is not None:
            result['PollingInterval'] = self.polling_interval

        if self.read_only_client_list is not None:
            result['ReadOnlyClientList'] = self.read_only_client_list

        if self.read_only_user_list is not None:
            result['ReadOnlyUserList'] = self.read_only_user_list

        if self.read_write_client_list is not None:
            result['ReadWriteClientList'] = self.read_write_client_list

        if self.read_write_user_list is not None:
            result['ReadWriteUserList'] = self.read_write_user_list

        if self.remote_sync is not None:
            result['RemoteSync'] = self.remote_sync

        if self.remote_sync_download is not None:
            result['RemoteSyncDownload'] = self.remote_sync_download

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.server_side_algorithm is not None:
            result['ServerSideAlgorithm'] = self.server_side_algorithm

        if self.server_side_cmk is not None:
            result['ServerSideCmk'] = self.server_side_cmk

        if self.server_side_encryption is not None:
            result['ServerSideEncryption'] = self.server_side_encryption

        if self.share_protocol is not None:
            result['ShareProtocol'] = self.share_protocol

        if self.squash is not None:
            result['Squash'] = self.squash

        if self.support_archive is not None:
            result['SupportArchive'] = self.support_archive

        if self.transfer_acceleration is not None:
            result['TransferAcceleration'] = self.transfer_acceleration

        if self.windows_acl is not None:
            result['WindowsAcl'] = self.windows_acl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessBasedEnumeration') is not None:
            self.access_based_enumeration = m.get('AccessBasedEnumeration')

        if m.get('BackendLimit') is not None:
            self.backend_limit = m.get('BackendLimit')

        if m.get('BindIPAddr') is not None:
            self.bind_ipaddr = m.get('BindIPAddr')

        if m.get('Browsable') is not None:
            self.browsable = m.get('Browsable')

        self.bucket_infos = []
        if m.get('BucketInfos') is not None:
            for k1 in m.get('BucketInfos'):
                temp_model = main_models.CreateGatewayFileShareRequestBucketInfos()
                self.bucket_infos.append(temp_model.from_map(k1))

        if m.get('BucketStub') is not None:
            self.bucket_stub = m.get('BucketStub')

        if m.get('BypassCacheRead') is not None:
            self.bypass_cache_read = m.get('BypassCacheRead')

        if m.get('CacheMode') is not None:
            self.cache_mode = m.get('CacheMode')

        if m.get('ClientSideCmk') is not None:
            self.client_side_cmk = m.get('ClientSideCmk')

        if m.get('ClientSideEncryption') is not None:
            self.client_side_encryption = m.get('ClientSideEncryption')

        if m.get('DirectIO') is not None:
            self.direct_io = m.get('DirectIO')

        if m.get('DownloadLimit') is not None:
            self.download_limit = m.get('DownloadLimit')

        if m.get('FastReclaim') is not None:
            self.fast_reclaim = m.get('FastReclaim')

        if m.get('FrontendLimit') is not None:
            self.frontend_limit = m.get('FrontendLimit')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('IgnoreDelete') is not None:
            self.ignore_delete = m.get('IgnoreDelete')

        if m.get('InPlace') is not None:
            self.in_place = m.get('InPlace')

        if m.get('KmsRotatePeriod') is not None:
            self.kms_rotate_period = m.get('KmsRotatePeriod')

        if m.get('LagPeriod') is not None:
            self.lag_period = m.get('LagPeriod')

        if m.get('LocalFilePath') is not None:
            self.local_file_path = m.get('LocalFilePath')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NfsV4Optimization') is not None:
            self.nfs_v4optimization = m.get('NfsV4Optimization')

        if m.get('OssBucketName') is not None:
            self.oss_bucket_name = m.get('OssBucketName')

        if m.get('OssBucketRegionId') is not None:
            self.oss_bucket_region_id = m.get('OssBucketRegionId')

        if m.get('OssBucketSsl') is not None:
            self.oss_bucket_ssl = m.get('OssBucketSsl')

        if m.get('OssEndpoint') is not None:
            self.oss_endpoint = m.get('OssEndpoint')

        if m.get('PartialSyncPaths') is not None:
            self.partial_sync_paths = m.get('PartialSyncPaths')

        if m.get('PathPrefix') is not None:
            self.path_prefix = m.get('PathPrefix')

        if m.get('PollingInterval') is not None:
            self.polling_interval = m.get('PollingInterval')

        if m.get('ReadOnlyClientList') is not None:
            self.read_only_client_list = m.get('ReadOnlyClientList')

        if m.get('ReadOnlyUserList') is not None:
            self.read_only_user_list = m.get('ReadOnlyUserList')

        if m.get('ReadWriteClientList') is not None:
            self.read_write_client_list = m.get('ReadWriteClientList')

        if m.get('ReadWriteUserList') is not None:
            self.read_write_user_list = m.get('ReadWriteUserList')

        if m.get('RemoteSync') is not None:
            self.remote_sync = m.get('RemoteSync')

        if m.get('RemoteSyncDownload') is not None:
            self.remote_sync_download = m.get('RemoteSyncDownload')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ServerSideAlgorithm') is not None:
            self.server_side_algorithm = m.get('ServerSideAlgorithm')

        if m.get('ServerSideCmk') is not None:
            self.server_side_cmk = m.get('ServerSideCmk')

        if m.get('ServerSideEncryption') is not None:
            self.server_side_encryption = m.get('ServerSideEncryption')

        if m.get('ShareProtocol') is not None:
            self.share_protocol = m.get('ShareProtocol')

        if m.get('Squash') is not None:
            self.squash = m.get('Squash')

        if m.get('SupportArchive') is not None:
            self.support_archive = m.get('SupportArchive')

        if m.get('TransferAcceleration') is not None:
            self.transfer_acceleration = m.get('TransferAcceleration')

        if m.get('WindowsAcl') is not None:
            self.windows_acl = m.get('WindowsAcl')

        return self



class CreateGatewayFileShareRequestBucketInfos(DaraModel):
    def __init__(
        self,
        endpoint: str = None,
        name: str = None,
        path_prefix: str = None,
    ):
        # **[Deprecated]** This parameter is deprecated.
        self.endpoint = endpoint
        # **[Deprecated]** This parameter is deprecated.
        self.name = name
        # **[Deprecated]** This parameter is deprecated.
        self.path_prefix = path_prefix

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.name is not None:
            result['Name'] = self.name

        if self.path_prefix is not None:
            result['PathPrefix'] = self.path_prefix

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PathPrefix') is not None:
            self.path_prefix = m.get('PathPrefix')

        return self

