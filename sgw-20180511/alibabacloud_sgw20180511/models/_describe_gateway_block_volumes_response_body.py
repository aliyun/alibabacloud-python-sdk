# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeGatewayBlockVolumesResponseBody(DaraModel):
    def __init__(
        self,
        block_volumes: main_models.DescribeGatewayBlockVolumesResponseBodyBlockVolumes = None,
        code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.block_volumes = block_volumes
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.block_volumes:
            self.block_volumes.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block_volumes is not None:
            result['BlockVolumes'] = self.block_volumes.to_map()

        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BlockVolumes') is not None:
            temp_model = main_models.DescribeGatewayBlockVolumesResponseBodyBlockVolumes()
            self.block_volumes = temp_model.from_map(m.get('BlockVolumes'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeGatewayBlockVolumesResponseBodyBlockVolumes(DaraModel):
    def __init__(
        self,
        block_volume: List[main_models.DescribeGatewayBlockVolumesResponseBodyBlockVolumesBlockVolume] = None,
    ):
        self.block_volume = block_volume

    def validate(self):
        if self.block_volume:
            for v1 in self.block_volume:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['BlockVolume'] = []
        if self.block_volume is not None:
            for k1 in self.block_volume:
                result['BlockVolume'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.block_volume = []
        if m.get('BlockVolume') is not None:
            for k1 in m.get('BlockVolume'):
                temp_model = main_models.DescribeGatewayBlockVolumesResponseBodyBlockVolumesBlockVolume()
                self.block_volume.append(temp_model.from_map(k1))

        return self

class DescribeGatewayBlockVolumesResponseBodyBlockVolumesBlockVolume(DaraModel):
    def __init__(
        self,
        address: str = None,
        cache_mode: str = None,
        chap_enabled: bool = None,
        chap_in_user: str = None,
        chunk_size: int = None,
        disk_id: str = None,
        disk_type: str = None,
        enabled: bool = None,
        index_id: str = None,
        local_path: str = None,
        lun_id: int = None,
        name: str = None,
        oss_bucket_name: str = None,
        oss_bucket_region_id: str = None,
        oss_bucket_ssl: bool = None,
        oss_endpoint: str = None,
        port: int = None,
        protocol: str = None,
        size: int = None,
        state: str = None,
        status: int = None,
        target: str = None,
        total_download: int = None,
        total_upload: int = None,
        volume_state: int = None,
    ):
        self.address = address
        self.cache_mode = cache_mode
        self.chap_enabled = chap_enabled
        self.chap_in_user = chap_in_user
        self.chunk_size = chunk_size
        self.disk_id = disk_id
        self.disk_type = disk_type
        self.enabled = enabled
        self.index_id = index_id
        self.local_path = local_path
        self.lun_id = lun_id
        self.name = name
        self.oss_bucket_name = oss_bucket_name
        self.oss_bucket_region_id = oss_bucket_region_id
        self.oss_bucket_ssl = oss_bucket_ssl
        self.oss_endpoint = oss_endpoint
        self.port = port
        self.protocol = protocol
        self.size = size
        self.state = state
        self.status = status
        self.target = target
        self.total_download = total_download
        self.total_upload = total_upload
        self.volume_state = volume_state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.cache_mode is not None:
            result['CacheMode'] = self.cache_mode

        if self.chap_enabled is not None:
            result['ChapEnabled'] = self.chap_enabled

        if self.chap_in_user is not None:
            result['ChapInUser'] = self.chap_in_user

        if self.chunk_size is not None:
            result['ChunkSize'] = self.chunk_size

        if self.disk_id is not None:
            result['DiskId'] = self.disk_id

        if self.disk_type is not None:
            result['DiskType'] = self.disk_type

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.local_path is not None:
            result['LocalPath'] = self.local_path

        if self.lun_id is not None:
            result['LunId'] = self.lun_id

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

        if self.port is not None:
            result['Port'] = self.port

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.size is not None:
            result['Size'] = self.size

        if self.state is not None:
            result['State'] = self.state

        if self.status is not None:
            result['Status'] = self.status

        if self.target is not None:
            result['Target'] = self.target

        if self.total_download is not None:
            result['TotalDownload'] = self.total_download

        if self.total_upload is not None:
            result['TotalUpload'] = self.total_upload

        if self.volume_state is not None:
            result['VolumeState'] = self.volume_state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('CacheMode') is not None:
            self.cache_mode = m.get('CacheMode')

        if m.get('ChapEnabled') is not None:
            self.chap_enabled = m.get('ChapEnabled')

        if m.get('ChapInUser') is not None:
            self.chap_in_user = m.get('ChapInUser')

        if m.get('ChunkSize') is not None:
            self.chunk_size = m.get('ChunkSize')

        if m.get('DiskId') is not None:
            self.disk_id = m.get('DiskId')

        if m.get('DiskType') is not None:
            self.disk_type = m.get('DiskType')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('LocalPath') is not None:
            self.local_path = m.get('LocalPath')

        if m.get('LunId') is not None:
            self.lun_id = m.get('LunId')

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

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('TotalDownload') is not None:
            self.total_download = m.get('TotalDownload')

        if m.get('TotalUpload') is not None:
            self.total_upload = m.get('TotalUpload')

        if m.get('VolumeState') is not None:
            self.volume_state = m.get('VolumeState')

        return self

