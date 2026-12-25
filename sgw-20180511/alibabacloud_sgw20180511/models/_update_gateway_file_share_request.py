# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateGatewayFileShareRequest(DaraModel):
    def __init__(
        self,
        access_based_enumeration: bool = None,
        backend_limit: int = None,
        browsable: bool = None,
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
        index_id: str = None,
        kms_rotate_period: int = None,
        lag_period: int = None,
        name: str = None,
        nfs_v4optimization: bool = None,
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
        squash: str = None,
        transfer_acceleration: bool = None,
        windows_acl: bool = None,
    ):
        # Specifies whether to enable Windows access-based enumeration (ABE) over the SMB protocol. This parameter takes effect only when the \`WindowsAcl\` parameter is set to \`true\`. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        # 
        # > * This parameter is available for file gateways that run version 1.0.45 or later.
        self.access_based_enumeration = access_based_enumeration
        # The maximum upload speed of the file share, in MB/s. Valid values: 0 to 1280. A value of 0 indicates no limit.
        # 
        # > If you also set FrontendLimit, the value of BackendLimit cannot be less than the value of FrontendLimit.
        self.backend_limit = backend_limit
        # Specifies whether the file share is browsable over the SMB protocol. A browsable file share can be discovered in Network Neighborhood. Valid values:
        # 
        # - true (default): Yes.
        # 
        # - false: No.
        # 
        # > * This parameter is invalid for the NFS protocol.
        self.browsable = browsable
        # Specifies whether to enable direct OSS reads for the file share. If enabled, data is read directly from OSS without passing through the gateway cache. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        # 
        # > * This feature is not recommended for most use cases.
        self.bypass_cache_read = bypass_cache_read
        # The cache mode of the file share. Call the DescribeGatewayFileShares operation to obtain the cache mode. This parameter cannot be modified.
        self.cache_mode = cache_mode
        # Deprecated.
        self.client_side_cmk = client_side_cmk
        # Deprecated.
        self.client_side_encryption = client_side_encryption
        # Specifies whether to enable Direct I/O (DirectIO) for data transfer on the file share. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        self.direct_io = direct_io
        # The maximum download speed of the file share, in MB/s. Valid values: 0 to 12800. A value of 0 indicates no limit. This parameter can be set only if the file share is in replication mode and file data download is enabled. This parameter is available for file gateways that run version 1.3.0 or later.
        # 
        # > This parameter is valid only when remote sync is enabled for the file share or the file share is added to an express synchronization group.
        self.download_limit = download_limit
        # Specifies whether to enable upload optimization for the file share. This feature is suitable for scenarios where data is only backed up to the cloud. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        # 
        # > This parameter is available for file gateways that run version 1.0.39 or later.
        self.fast_reclaim = fast_reclaim
        # The maximum write speed of the file share, in MB/s. Valid values: 0 to 1280. A value of 0 indicates no limit.
        self.frontend_limit = frontend_limit
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # Specifies whether to ignore file deletions. If this feature is enabled, deleting a file on the gateway does not delete the corresponding file in OSS. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        # 
        # > This parameter is available for file gateways that run version 1.0.40 or later.
        self.ignore_delete = ignore_delete
        # This parameter is deprecated. Do not set this parameter.
        self.in_place = in_place
        # The ID of the file share. Call the DescribeGatewayFileShares operation to obtain the ID.
        # 
        # This parameter is required.
        self.index_id = index_id
        # Deprecated.
        self.kms_rotate_period = kms_rotate_period
        # The synchronization latency, in seconds. This is the delay for synchronizing the gateway\"s local cache with OSS. Valid values: 5 to 120. The default value is 5.
        # 
        # > - This parameter is available for file gateways that run version 1.0.40 or later.
        self.lag_period = lag_period
        # The name of the file share. Call the DescribeGatewayFileShares operation to obtain the name. This parameter cannot be modified.
        # 
        # This parameter is required.
        self.name = name
        # Specifies whether to enable NFSv4 optimization to improve mount and upload efficiency over the NFS protocol. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        # 
        # > * After you enable this feature, you cannot mount the file share using NFSv3. This parameter is available for file gateways that run version 1.2.0 or later.
        self.nfs_v4optimization = nfs_v4optimization
        # The remote sync interval, in seconds. This parameter is required if you enable remote sync. Valid values: 15 to 36000.
        # 
        # > If the file share is in replication mode and remote sync is enabled to download file data, the valid values are 3600 to 36000.
        self.polling_interval = polling_interval
        # The list of clients that have read-only permissions on the file share over the NFS protocol. The clients can be IP addresses or IP address ranges. Separate multiple clients with commas (,).
        self.read_only_client_list = read_only_client_list
        # The list of users who have read-only permissions on the file share over the SMB protocol. Separate multiple users with commas (,).
        # 
        # > - This parameter is invalid for the NFS protocol.
        self.read_only_user_list = read_only_user_list
        # The list of clients that have read and write permissions on the file share over the NFS protocol. The clients can be IP addresses or IP address ranges. Separate multiple clients with commas (,).
        self.read_write_client_list = read_write_client_list
        # The list of users who have read and write permissions on the file share over the SMB protocol. Separate multiple users with commas (,).
        # 
        # > - This parameter is invalid for the NFS protocol.
        self.read_write_user_list = read_write_user_list
        # Specifies whether to enable remote sync for the file share. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        self.remote_sync = remote_sync
        # Specifies whether to download file data in replication mode. This parameter is available for file gateways that run version 1.2.0 or later. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        # 
        # > This parameter is valid only when remote sync is enabled for the file share or the file share is added to an express synchronization group.
        self.remote_sync_download = remote_sync_download
        self.security_token = security_token
        # Deprecated.
        self.server_side_algorithm = server_side_algorithm
        # Deprecated.
        self.server_side_cmk = server_side_cmk
        # Deprecated.
        self.server_side_encryption = server_side_encryption
        # The user mapping for the file share over the NFS protocol. The default value is none. Valid values:
        # 
        # - none
        # 
        # - root_squash
        # 
        # - all_squash
        # 
        # - all_anonymous
        self.squash = squash
        # Specifies whether to enable transfer acceleration for the file share. The corresponding OSS bucket must also have transfer acceleration enabled.
        # 
        # > - This parameter is available for file gateways that run version 1.3.0 or later.
        self.transfer_acceleration = transfer_acceleration
        # Specifies whether to enable access control through a Windows access control list (ACL) over the SMB protocol. This feature requires an Active Directory (AD) domain. Valid values:
        # 
        # - false (default): No.
        # 
        # - true: Yes.
        # 
        # > This parameter is available for file gateways that run version 1.0.45 or later.
        self.windows_acl = windows_acl

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_based_enumeration is not None:
            result['AccessBasedEnumeration'] = self.access_based_enumeration

        if self.backend_limit is not None:
            result['BackendLimit'] = self.backend_limit

        if self.browsable is not None:
            result['Browsable'] = self.browsable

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

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.kms_rotate_period is not None:
            result['KmsRotatePeriod'] = self.kms_rotate_period

        if self.lag_period is not None:
            result['LagPeriod'] = self.lag_period

        if self.name is not None:
            result['Name'] = self.name

        if self.nfs_v4optimization is not None:
            result['NfsV4Optimization'] = self.nfs_v4optimization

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

        if self.squash is not None:
            result['Squash'] = self.squash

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

        if m.get('Browsable') is not None:
            self.browsable = m.get('Browsable')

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

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('KmsRotatePeriod') is not None:
            self.kms_rotate_period = m.get('KmsRotatePeriod')

        if m.get('LagPeriod') is not None:
            self.lag_period = m.get('LagPeriod')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NfsV4Optimization') is not None:
            self.nfs_v4optimization = m.get('NfsV4Optimization')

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

        if m.get('Squash') is not None:
            self.squash = m.get('Squash')

        if m.get('TransferAcceleration') is not None:
            self.transfer_acceleration = m.get('TransferAcceleration')

        if m.get('WindowsAcl') is not None:
            self.windows_acl = m.get('WindowsAcl')

        return self

