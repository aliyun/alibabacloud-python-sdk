# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeGatewayFileSharesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        file_shares: main_models.DescribeGatewayFileSharesResponseBodyFileShares = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        self.file_shares = file_shares
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The request result. Valid values:
        # - true: The request is successful.                                
        # - false: The request fails.
        self.success = success

    def validate(self):
        if self.file_shares:
            self.file_shares.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.file_shares is not None:
            result['FileShares'] = self.file_shares.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('FileShares') is not None:
            temp_model = main_models.DescribeGatewayFileSharesResponseBodyFileShares()
            self.file_shares = temp_model.from_map(m.get('FileShares'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeGatewayFileSharesResponseBodyFileShares(DaraModel):
    def __init__(
        self,
        file_share: List[main_models.DescribeGatewayFileSharesResponseBodyFileSharesFileShare] = None,
    ):
        self.file_share = file_share

    def validate(self):
        if self.file_share:
            for v1 in self.file_share:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['FileShare'] = []
        if self.file_share is not None:
            for k1 in self.file_share:
                result['FileShare'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.file_share = []
        if m.get('FileShare') is not None:
            for k1 in m.get('FileShare'):
                temp_model = main_models.DescribeGatewayFileSharesResponseBodyFileSharesFileShare()
                self.file_share.append(temp_model.from_map(k1))

        return self

class DescribeGatewayFileSharesResponseBodyFileSharesFileShare(DaraModel):
    def __init__(
        self,
        access_based_enumeration: bool = None,
        active_messages: int = None,
        address: str = None,
        be_limit: int = None,
        bind_ipaddr: str = None,
        browsable: bool = None,
        bucket_infos: str = None,
        buckets_stub: bool = None,
        bypass_cache_read: bool = None,
        cache_mode: str = None,
        client_side_cmk: str = None,
        client_side_encryption: bool = None,
        direct_io: bool = None,
        disk_id: str = None,
        disk_type: str = None,
        download_limit: int = None,
        download_queue: int = None,
        download_rate: int = None,
        enabled: bool = None,
        express_sync_id: str = None,
        fast_reclaim: bool = None,
        fe_limit: int = None,
        file_num_limit: int = None,
        fs_size_limit: int = None,
        high_watermark: int = None,
        ignore_delete: bool = None,
        in_place: bool = None,
        in_rate: int = None,
        index_id: str = None,
        kms_rotate_period: str = None,
        lag_period: int = None,
        local_path: str = None,
        low_watermark: int = None,
        mns_health: str = None,
        name: str = None,
        nfs_v4optimization: bool = None,
        no_partition: bool = None,
        obsolete_buckets: str = None,
        oss_bucket_name: str = None,
        oss_bucket_region_id: str = None,
        oss_bucket_ssl: bool = None,
        oss_endpoint: str = None,
        oss_health: str = None,
        oss_used: int = None,
        out_rate: int = None,
        partial_sync_paths: str = None,
        path_prefix: str = None,
        polling_interval: int = None,
        protocol: str = None,
        remaining_meta_space: int = None,
        remote_sync: bool = None,
        remote_sync_download: bool = None,
        ro_client_list: str = None,
        ro_user_list: str = None,
        rw_client_list: str = None,
        rw_user_list: str = None,
        server_side_algorithm: str = None,
        server_side_cmk: str = None,
        server_side_encryption: bool = None,
        size: int = None,
        squash: str = None,
        state: str = None,
        status: str = None,
        support_archive: bool = None,
        sync_progress: int = None,
        throttling: bool = None,
        total_download: int = None,
        total_upload: int = None,
        transfer_acceleration: bool = None,
        upload_queue: int = None,
        used: int = None,
        windows_acl: bool = None,
    ):
        self.access_based_enumeration = access_based_enumeration
        self.active_messages = active_messages
        self.address = address
        self.be_limit = be_limit
        self.bind_ipaddr = bind_ipaddr
        self.browsable = browsable
        self.bucket_infos = bucket_infos
        self.buckets_stub = buckets_stub
        self.bypass_cache_read = bypass_cache_read
        self.cache_mode = cache_mode
        self.client_side_cmk = client_side_cmk
        self.client_side_encryption = client_side_encryption
        self.direct_io = direct_io
        self.disk_id = disk_id
        self.disk_type = disk_type
        self.download_limit = download_limit
        self.download_queue = download_queue
        self.download_rate = download_rate
        self.enabled = enabled
        self.express_sync_id = express_sync_id
        self.fast_reclaim = fast_reclaim
        self.fe_limit = fe_limit
        self.file_num_limit = file_num_limit
        self.fs_size_limit = fs_size_limit
        self.high_watermark = high_watermark
        self.ignore_delete = ignore_delete
        self.in_place = in_place
        self.in_rate = in_rate
        self.index_id = index_id
        self.kms_rotate_period = kms_rotate_period
        self.lag_period = lag_period
        self.local_path = local_path
        self.low_watermark = low_watermark
        self.mns_health = mns_health
        self.name = name
        self.nfs_v4optimization = nfs_v4optimization
        self.no_partition = no_partition
        self.obsolete_buckets = obsolete_buckets
        self.oss_bucket_name = oss_bucket_name
        self.oss_bucket_region_id = oss_bucket_region_id
        self.oss_bucket_ssl = oss_bucket_ssl
        self.oss_endpoint = oss_endpoint
        self.oss_health = oss_health
        self.oss_used = oss_used
        self.out_rate = out_rate
        self.partial_sync_paths = partial_sync_paths
        self.path_prefix = path_prefix
        self.polling_interval = polling_interval
        self.protocol = protocol
        self.remaining_meta_space = remaining_meta_space
        self.remote_sync = remote_sync
        self.remote_sync_download = remote_sync_download
        self.ro_client_list = ro_client_list
        self.ro_user_list = ro_user_list
        self.rw_client_list = rw_client_list
        self.rw_user_list = rw_user_list
        self.server_side_algorithm = server_side_algorithm
        self.server_side_cmk = server_side_cmk
        self.server_side_encryption = server_side_encryption
        self.size = size
        self.squash = squash
        self.state = state
        self.status = status
        self.support_archive = support_archive
        self.sync_progress = sync_progress
        self.throttling = throttling
        self.total_download = total_download
        self.total_upload = total_upload
        self.transfer_acceleration = transfer_acceleration
        self.upload_queue = upload_queue
        self.used = used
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

        if self.active_messages is not None:
            result['ActiveMessages'] = self.active_messages

        if self.address is not None:
            result['Address'] = self.address

        if self.be_limit is not None:
            result['BeLimit'] = self.be_limit

        if self.bind_ipaddr is not None:
            result['BindIPAddr'] = self.bind_ipaddr

        if self.browsable is not None:
            result['Browsable'] = self.browsable

        if self.bucket_infos is not None:
            result['BucketInfos'] = self.bucket_infos

        if self.buckets_stub is not None:
            result['BucketsStub'] = self.buckets_stub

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

        if self.disk_id is not None:
            result['DiskId'] = self.disk_id

        if self.disk_type is not None:
            result['DiskType'] = self.disk_type

        if self.download_limit is not None:
            result['DownloadLimit'] = self.download_limit

        if self.download_queue is not None:
            result['DownloadQueue'] = self.download_queue

        if self.download_rate is not None:
            result['DownloadRate'] = self.download_rate

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.express_sync_id is not None:
            result['ExpressSyncId'] = self.express_sync_id

        if self.fast_reclaim is not None:
            result['FastReclaim'] = self.fast_reclaim

        if self.fe_limit is not None:
            result['FeLimit'] = self.fe_limit

        if self.file_num_limit is not None:
            result['FileNumLimit'] = self.file_num_limit

        if self.fs_size_limit is not None:
            result['FsSizeLimit'] = self.fs_size_limit

        if self.high_watermark is not None:
            result['HighWatermark'] = self.high_watermark

        if self.ignore_delete is not None:
            result['IgnoreDelete'] = self.ignore_delete

        if self.in_place is not None:
            result['InPlace'] = self.in_place

        if self.in_rate is not None:
            result['InRate'] = self.in_rate

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.kms_rotate_period is not None:
            result['KmsRotatePeriod'] = self.kms_rotate_period

        if self.lag_period is not None:
            result['LagPeriod'] = self.lag_period

        if self.local_path is not None:
            result['LocalPath'] = self.local_path

        if self.low_watermark is not None:
            result['LowWatermark'] = self.low_watermark

        if self.mns_health is not None:
            result['MnsHealth'] = self.mns_health

        if self.name is not None:
            result['Name'] = self.name

        if self.nfs_v4optimization is not None:
            result['NfsV4Optimization'] = self.nfs_v4optimization

        if self.no_partition is not None:
            result['NoPartition'] = self.no_partition

        if self.obsolete_buckets is not None:
            result['ObsoleteBuckets'] = self.obsolete_buckets

        if self.oss_bucket_name is not None:
            result['OssBucketName'] = self.oss_bucket_name

        if self.oss_bucket_region_id is not None:
            result['OssBucketRegionId'] = self.oss_bucket_region_id

        if self.oss_bucket_ssl is not None:
            result['OssBucketSsl'] = self.oss_bucket_ssl

        if self.oss_endpoint is not None:
            result['OssEndpoint'] = self.oss_endpoint

        if self.oss_health is not None:
            result['OssHealth'] = self.oss_health

        if self.oss_used is not None:
            result['OssUsed'] = self.oss_used

        if self.out_rate is not None:
            result['OutRate'] = self.out_rate

        if self.partial_sync_paths is not None:
            result['PartialSyncPaths'] = self.partial_sync_paths

        if self.path_prefix is not None:
            result['PathPrefix'] = self.path_prefix

        if self.polling_interval is not None:
            result['PollingInterval'] = self.polling_interval

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.remaining_meta_space is not None:
            result['RemainingMetaSpace'] = self.remaining_meta_space

        if self.remote_sync is not None:
            result['RemoteSync'] = self.remote_sync

        if self.remote_sync_download is not None:
            result['RemoteSyncDownload'] = self.remote_sync_download

        if self.ro_client_list is not None:
            result['RoClientList'] = self.ro_client_list

        if self.ro_user_list is not None:
            result['RoUserList'] = self.ro_user_list

        if self.rw_client_list is not None:
            result['RwClientList'] = self.rw_client_list

        if self.rw_user_list is not None:
            result['RwUserList'] = self.rw_user_list

        if self.server_side_algorithm is not None:
            result['ServerSideAlgorithm'] = self.server_side_algorithm

        if self.server_side_cmk is not None:
            result['ServerSideCmk'] = self.server_side_cmk

        if self.server_side_encryption is not None:
            result['ServerSideEncryption'] = self.server_side_encryption

        if self.size is not None:
            result['Size'] = self.size

        if self.squash is not None:
            result['Squash'] = self.squash

        if self.state is not None:
            result['State'] = self.state

        if self.status is not None:
            result['Status'] = self.status

        if self.support_archive is not None:
            result['SupportArchive'] = self.support_archive

        if self.sync_progress is not None:
            result['SyncProgress'] = self.sync_progress

        if self.throttling is not None:
            result['Throttling'] = self.throttling

        if self.total_download is not None:
            result['TotalDownload'] = self.total_download

        if self.total_upload is not None:
            result['TotalUpload'] = self.total_upload

        if self.transfer_acceleration is not None:
            result['TransferAcceleration'] = self.transfer_acceleration

        if self.upload_queue is not None:
            result['UploadQueue'] = self.upload_queue

        if self.used is not None:
            result['Used'] = self.used

        if self.windows_acl is not None:
            result['WindowsAcl'] = self.windows_acl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessBasedEnumeration') is not None:
            self.access_based_enumeration = m.get('AccessBasedEnumeration')

        if m.get('ActiveMessages') is not None:
            self.active_messages = m.get('ActiveMessages')

        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('BeLimit') is not None:
            self.be_limit = m.get('BeLimit')

        if m.get('BindIPAddr') is not None:
            self.bind_ipaddr = m.get('BindIPAddr')

        if m.get('Browsable') is not None:
            self.browsable = m.get('Browsable')

        if m.get('BucketInfos') is not None:
            self.bucket_infos = m.get('BucketInfos')

        if m.get('BucketsStub') is not None:
            self.buckets_stub = m.get('BucketsStub')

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

        if m.get('DiskId') is not None:
            self.disk_id = m.get('DiskId')

        if m.get('DiskType') is not None:
            self.disk_type = m.get('DiskType')

        if m.get('DownloadLimit') is not None:
            self.download_limit = m.get('DownloadLimit')

        if m.get('DownloadQueue') is not None:
            self.download_queue = m.get('DownloadQueue')

        if m.get('DownloadRate') is not None:
            self.download_rate = m.get('DownloadRate')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('ExpressSyncId') is not None:
            self.express_sync_id = m.get('ExpressSyncId')

        if m.get('FastReclaim') is not None:
            self.fast_reclaim = m.get('FastReclaim')

        if m.get('FeLimit') is not None:
            self.fe_limit = m.get('FeLimit')

        if m.get('FileNumLimit') is not None:
            self.file_num_limit = m.get('FileNumLimit')

        if m.get('FsSizeLimit') is not None:
            self.fs_size_limit = m.get('FsSizeLimit')

        if m.get('HighWatermark') is not None:
            self.high_watermark = m.get('HighWatermark')

        if m.get('IgnoreDelete') is not None:
            self.ignore_delete = m.get('IgnoreDelete')

        if m.get('InPlace') is not None:
            self.in_place = m.get('InPlace')

        if m.get('InRate') is not None:
            self.in_rate = m.get('InRate')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('KmsRotatePeriod') is not None:
            self.kms_rotate_period = m.get('KmsRotatePeriod')

        if m.get('LagPeriod') is not None:
            self.lag_period = m.get('LagPeriod')

        if m.get('LocalPath') is not None:
            self.local_path = m.get('LocalPath')

        if m.get('LowWatermark') is not None:
            self.low_watermark = m.get('LowWatermark')

        if m.get('MnsHealth') is not None:
            self.mns_health = m.get('MnsHealth')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NfsV4Optimization') is not None:
            self.nfs_v4optimization = m.get('NfsV4Optimization')

        if m.get('NoPartition') is not None:
            self.no_partition = m.get('NoPartition')

        if m.get('ObsoleteBuckets') is not None:
            self.obsolete_buckets = m.get('ObsoleteBuckets')

        if m.get('OssBucketName') is not None:
            self.oss_bucket_name = m.get('OssBucketName')

        if m.get('OssBucketRegionId') is not None:
            self.oss_bucket_region_id = m.get('OssBucketRegionId')

        if m.get('OssBucketSsl') is not None:
            self.oss_bucket_ssl = m.get('OssBucketSsl')

        if m.get('OssEndpoint') is not None:
            self.oss_endpoint = m.get('OssEndpoint')

        if m.get('OssHealth') is not None:
            self.oss_health = m.get('OssHealth')

        if m.get('OssUsed') is not None:
            self.oss_used = m.get('OssUsed')

        if m.get('OutRate') is not None:
            self.out_rate = m.get('OutRate')

        if m.get('PartialSyncPaths') is not None:
            self.partial_sync_paths = m.get('PartialSyncPaths')

        if m.get('PathPrefix') is not None:
            self.path_prefix = m.get('PathPrefix')

        if m.get('PollingInterval') is not None:
            self.polling_interval = m.get('PollingInterval')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('RemainingMetaSpace') is not None:
            self.remaining_meta_space = m.get('RemainingMetaSpace')

        if m.get('RemoteSync') is not None:
            self.remote_sync = m.get('RemoteSync')

        if m.get('RemoteSyncDownload') is not None:
            self.remote_sync_download = m.get('RemoteSyncDownload')

        if m.get('RoClientList') is not None:
            self.ro_client_list = m.get('RoClientList')

        if m.get('RoUserList') is not None:
            self.ro_user_list = m.get('RoUserList')

        if m.get('RwClientList') is not None:
            self.rw_client_list = m.get('RwClientList')

        if m.get('RwUserList') is not None:
            self.rw_user_list = m.get('RwUserList')

        if m.get('ServerSideAlgorithm') is not None:
            self.server_side_algorithm = m.get('ServerSideAlgorithm')

        if m.get('ServerSideCmk') is not None:
            self.server_side_cmk = m.get('ServerSideCmk')

        if m.get('ServerSideEncryption') is not None:
            self.server_side_encryption = m.get('ServerSideEncryption')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('Squash') is not None:
            self.squash = m.get('Squash')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SupportArchive') is not None:
            self.support_archive = m.get('SupportArchive')

        if m.get('SyncProgress') is not None:
            self.sync_progress = m.get('SyncProgress')

        if m.get('Throttling') is not None:
            self.throttling = m.get('Throttling')

        if m.get('TotalDownload') is not None:
            self.total_download = m.get('TotalDownload')

        if m.get('TotalUpload') is not None:
            self.total_upload = m.get('TotalUpload')

        if m.get('TransferAcceleration') is not None:
            self.transfer_acceleration = m.get('TransferAcceleration')

        if m.get('UploadQueue') is not None:
            self.upload_queue = m.get('UploadQueue')

        if m.get('Used') is not None:
            self.used = m.get('Used')

        if m.get('WindowsAcl') is not None:
            self.windows_acl = m.get('WindowsAcl')

        return self

