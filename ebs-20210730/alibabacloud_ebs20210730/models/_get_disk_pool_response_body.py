# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ebs20210730 import models as main_models
from darabonba.model import DaraModel

class GetDiskPoolResponseBody(DaraModel):
    def __init__(
        self,
        disk_pool: main_models.GetDiskPoolResponseBodyDiskPool = None,
        request_id: str = None,
    ):
        # The disk pool instances.
        self.disk_pool = disk_pool
        # The request ID. This ID is returned regardless of whether the API call is successful.
        self.request_id = request_id

    def validate(self):
        if self.disk_pool:
            self.disk_pool.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_pool is not None:
            result['DiskPool'] = self.disk_pool.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskPool') is not None:
            temp_model = main_models.GetDiskPoolResponseBodyDiskPool()
            self.disk_pool = temp_model.from_map(m.get('DiskPool'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetDiskPoolResponseBodyDiskPool(DaraModel):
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
        disk_category: str = None,
        disk_pool_id: str = None,
        disk_pool_name: str = None,
        enable_auto_expand: bool = None,
        enable_auto_shrink: bool = None,
        expand_target_threshold: float = None,
        expand_trigger_free_threshold: float = None,
        last_resize_at: int = None,
        modify_at: int = None,
        payment_type: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        status: str = None,
        tag: List[main_models.GetDiskPoolResponseBodyDiskPoolTag] = None,
        type: str = None,
        type_changed_at: int = None,
        zone_id: str = None,
    ):
        # The user ID.
        self.ali_uid = ali_uid
        # The automatic expansion policy.
        self.auto_resize_policy = auto_resize_policy
        # The performance density, which is the throughput delivered per GiB.
        self.bps_per_gb = bps_per_gb
        # The capacity of the disk pool in GiB.
        self.capacity_gb = capacity_gb
        # The creation timestamp.
        self.create_at = create_at
        # The release timestamp.
        self.delete_at = delete_at
        # The number of created cloud disks.
        self.device_created_count = device_created_count
        # The total capacity of the created cloud disks.
        self.device_created_size_gb = device_created_size_gb
        # The cloud disk category. Valid values:
        # 
        # - cloud_agentic_disk: Agentic Disk.
        self.disk_category = disk_category
        # The ID of the disk pool instance.
        self.disk_pool_id = disk_pool_id
        # The name of the disk pool.
        self.disk_pool_name = disk_pool_name
        # Specifies whether automatic capacity expansion is enabled. Default value: false.
        self.enable_auto_expand = enable_auto_expand
        # Specifies whether automatic scale-in is enabled for the cluster. Default value: false. This parameter cannot be modified.
        self.enable_auto_shrink = enable_auto_shrink
        # The automatic expansion capacity is calculated by multiplying the total capacity of the disk pool by the expansion step. Valid values for the expansion step range from 0.1 to 1, which corresponds to 10% to 100%. Default value: 0.1. This field is currently returned in the AutoResizePolicy field and is not returned separately.
        self.expand_target_threshold = expand_target_threshold
        # The percentage of remaining capacity in the disk pool that triggers expansion. Automatic expansion is triggered when the percentage of remaining capacity in the disk pool is less than or equal to this threshold. Valid values range from 0.1 to 0.5, which corresponds to 10% to 50%. Default value: 0.4. This field is currently returned in the AutoResizePolicy field and is not returned separately.
        self.expand_trigger_free_threshold = expand_trigger_free_threshold
        # The timestamp of the last expansion.
        self.last_resize_at = last_resize_at
        # The modification timestamp.
        self.modify_at = modify_at
        # The billing method. Only pay-as-you-go is currently supported. Default value: POSTPAY. This field is currently not returned.
        self.payment_type = payment_type
        # The region ID.
        self.region_id = region_id
        # The ID of the enterprise resource group to which the disk pool belongs.
        self.resource_group_id = resource_group_id
        # The status of the disk pool.
        self.status = status
        # The list of tags, which contains up to 20 sub-items.
        self.tag = tag
        # The disk pool type. Valid values:
        # - Standard: Basic.
        # Default value: Standard.
        self.type = type
        # The timestamp of the type change.
        self.type_changed_at = type_changed_at
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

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

        if self.expand_target_threshold is not None:
            result['ExpandTargetThreshold'] = self.expand_target_threshold

        if self.expand_trigger_free_threshold is not None:
            result['ExpandTriggerFreeThreshold'] = self.expand_trigger_free_threshold

        if self.last_resize_at is not None:
            result['LastResizeAt'] = self.last_resize_at

        if self.modify_at is not None:
            result['ModifyAt'] = self.modify_at

        if self.payment_type is not None:
            result['PaymentType'] = self.payment_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.status is not None:
            result['Status'] = self.status

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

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

        if m.get('ExpandTargetThreshold') is not None:
            self.expand_target_threshold = m.get('ExpandTargetThreshold')

        if m.get('ExpandTriggerFreeThreshold') is not None:
            self.expand_trigger_free_threshold = m.get('ExpandTriggerFreeThreshold')

        if m.get('LastResizeAt') is not None:
            self.last_resize_at = m.get('LastResizeAt')

        if m.get('ModifyAt') is not None:
            self.modify_at = m.get('ModifyAt')

        if m.get('PaymentType') is not None:
            self.payment_type = m.get('PaymentType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.GetDiskPoolResponseBodyDiskPoolTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('TypeChangedAt') is not None:
            self.type_changed_at = m.get('TypeChangedAt')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class GetDiskPoolResponseBodyDiskPoolTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the dedicated cluster.
        self.key = key
        # The tag value of the dedicated cluster.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

