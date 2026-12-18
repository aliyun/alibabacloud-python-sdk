# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ebs20210730 import models as main_models
from darabonba.model import DaraModel

class ListDiskPoolsResponseBody(DaraModel):
    def __init__(
        self,
        disk_pools: List[main_models.ListDiskPoolsResponseBodyDiskPools] = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of DiskPool instances.
        self.disk_pools = disk_pools
        # The maximum number of results returned for the current request.
        self.max_results = max_results
        # The query token. The value is the NextToken value returned by the previous API call.
        self.next_token = next_token
        # The page number.
        self.page_number = page_number
        # The number of entries returned per page.
        self.page_size = page_size
        # The request ID. This ID is returned regardless of whether the API call is successful.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.disk_pools:
            for v1 in self.disk_pools:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DiskPools'] = []
        if self.disk_pools is not None:
            for k1 in self.disk_pools:
                result['DiskPools'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.disk_pools = []
        if m.get('DiskPools') is not None:
            for k1 in m.get('DiskPools'):
                temp_model = main_models.ListDiskPoolsResponseBodyDiskPools()
                self.disk_pools.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListDiskPoolsResponseBodyDiskPools(DaraModel):
    def __init__(
        self,
        ali_uid: str = None,
        auto_resize_policy: str = None,
        bps_per_gb: float = None,
        capacity_gb: int = None,
        create_at: int = None,
        delete_at: int = None,
        device_created_count: int = None,
        device_created_size_gb: int = None,
        device_used_size_bytes: int = None,
        disk_category: str = None,
        disk_pool_id: str = None,
        disk_pool_name: str = None,
        enable_auto_expand: bool = None,
        enable_auto_shrink: bool = None,
        last_resize_at: int = None,
        modify_at: int = None,
        region_id: str = None,
        status: str = None,
        type: str = None,
        type_changed_at: int = None,
        zone_id: str = None,
    ):
        # The Alibaba Cloud account ID.
        self.ali_uid = ali_uid
        # The automatic expansion policy.
        self.auto_resize_policy = auto_resize_policy
        # The performance density, which is the throughput provisioned per GiB.
        self.bps_per_gb = bps_per_gb
        # The capacity of the DiskPool in GiB.
        self.capacity_gb = capacity_gb
        # The creation timestamp.
        self.create_at = create_at
        # The release timestamp.
        self.delete_at = delete_at
        # The number of created cloud disks.
        self.device_created_count = device_created_count
        # The total capacity of the created cloud disks.
        self.device_created_size_gb = device_created_size_gb
        # Currently unused.
        self.device_used_size_bytes = device_used_size_bytes
        # The cloud disk category. Valid values:
        # 
        # cloud_agentic_disk: Agentic Disk.
        self.disk_category = disk_category
        # The ID of the DiskPool instance.
        self.disk_pool_id = disk_pool_id
        # The name of the DiskPool.
        self.disk_pool_name = disk_pool_name
        # Specifies whether to enable automatic capacity expansion. Default value: true.
        self.enable_auto_expand = enable_auto_expand
        # Specifies whether to enable automatic scale-in for the cluster. Default value: false. This parameter cannot be modified.
        self.enable_auto_shrink = enable_auto_shrink
        # The timestamp of the last expansion.
        self.last_resize_at = last_resize_at
        # The modification timestamp.
        self.modify_at = modify_at
        # The region ID.
        self.region_id = region_id
        # The status of the DiskPool.
        self.status = status
        # The DiskPool type. Valid values:
        # 
        # Standard: Basic. Default value: Standard.
        self.type = type
        # The timestamp of the type change.
        self.type_changed_at = type_changed_at
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ali_uid is not None:
            result['AliUid'] = self.ali_uid

        if self.auto_resize_policy is not None:
            result['AutoResizePolicy'] = self.auto_resize_policy

        if self.bps_per_gb is not None:
            result['BpsPerGb'] = self.bps_per_gb

        if self.capacity_gb is not None:
            result['CapacityGb'] = self.capacity_gb

        if self.create_at is not None:
            result['CreateAt'] = self.create_at

        if self.delete_at is not None:
            result['DeleteAt'] = self.delete_at

        if self.device_created_count is not None:
            result['DeviceCreatedCount'] = self.device_created_count

        if self.device_created_size_gb is not None:
            result['DeviceCreatedSizeGb'] = self.device_created_size_gb

        if self.device_used_size_bytes is not None:
            result['DeviceUsedSizeBytes'] = self.device_used_size_bytes

        if self.disk_category is not None:
            result['DiskCategory'] = self.disk_category

        if self.disk_pool_id is not None:
            result['DiskPoolId'] = self.disk_pool_id

        if self.disk_pool_name is not None:
            result['DiskPoolName'] = self.disk_pool_name

        if self.enable_auto_expand is not None:
            result['EnableAutoExpand'] = self.enable_auto_expand

        if self.enable_auto_shrink is not None:
            result['EnableAutoShrink'] = self.enable_auto_shrink

        if self.last_resize_at is not None:
            result['LastResizeAt'] = self.last_resize_at

        if self.modify_at is not None:
            result['ModifyAt'] = self.modify_at

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        if self.type_changed_at is not None:
            result['TypeChangedAt'] = self.type_changed_at

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliUid') is not None:
            self.ali_uid = m.get('AliUid')

        if m.get('AutoResizePolicy') is not None:
            self.auto_resize_policy = m.get('AutoResizePolicy')

        if m.get('BpsPerGb') is not None:
            self.bps_per_gb = m.get('BpsPerGb')

        if m.get('CapacityGb') is not None:
            self.capacity_gb = m.get('CapacityGb')

        if m.get('CreateAt') is not None:
            self.create_at = m.get('CreateAt')

        if m.get('DeleteAt') is not None:
            self.delete_at = m.get('DeleteAt')

        if m.get('DeviceCreatedCount') is not None:
            self.device_created_count = m.get('DeviceCreatedCount')

        if m.get('DeviceCreatedSizeGb') is not None:
            self.device_created_size_gb = m.get('DeviceCreatedSizeGb')

        if m.get('DeviceUsedSizeBytes') is not None:
            self.device_used_size_bytes = m.get('DeviceUsedSizeBytes')

        if m.get('DiskCategory') is not None:
            self.disk_category = m.get('DiskCategory')

        if m.get('DiskPoolId') is not None:
            self.disk_pool_id = m.get('DiskPoolId')

        if m.get('DiskPoolName') is not None:
            self.disk_pool_name = m.get('DiskPoolName')

        if m.get('EnableAutoExpand') is not None:
            self.enable_auto_expand = m.get('EnableAutoExpand')

        if m.get('EnableAutoShrink') is not None:
            self.enable_auto_shrink = m.get('EnableAutoShrink')

        if m.get('LastResizeAt') is not None:
            self.last_resize_at = m.get('LastResizeAt')

        if m.get('ModifyAt') is not None:
            self.modify_at = m.get('ModifyAt')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('TypeChangedAt') is not None:
            self.type_changed_at = m.get('TypeChangedAt')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

