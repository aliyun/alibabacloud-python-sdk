# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ebs20210730 import models as main_models
from darabonba.model import DaraModel

class CreateDiskPoolRequest(DaraModel):
    def __init__(
        self,
        capacity_gb: int = None,
        client_token: str = None,
        disk_pool_name: str = None,
        enable_auto_expand: bool = None,
        expand_target_threshold: float = None,
        expand_trigger_free_threshold: float = None,
        payment_type: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        tag: List[main_models.CreateDiskPoolRequestTag] = None,
        type: str = None,
        zone_id: str = None,
    ):
        # The capacity of the disk pool in GiB.
        # 
        # This parameter is required.
        self.capacity_gb = capacity_gb
        # The client token that is used to identify the request.
        self.client_token = client_token
        # The name of the disk pool.
        self.disk_pool_name = disk_pool_name
        # Specifies whether to enable automatic capacity expansion. Default value: false.
        self.enable_auto_expand = enable_auto_expand
        # The expansion step used to calculate the automatically expanded capacity. The expanded capacity equals the total capacity of the disk pool multiplied by the expansion step. Valid values: 0.1 to 1, which corresponds to 10% to 100%. Default value: 0.1.
        self.expand_target_threshold = expand_target_threshold
        # The percentage of remaining capacity in the disk pool that triggers capacity expansion. When the percentage of remaining capacity in the disk pool is less than or equal to the trigger threshold, automatic capacity expansion is triggered. Valid values: 0.1 to 0.5, which corresponds to 10% to 50%. Default value: 0.4.
        self.expand_trigger_free_threshold = expand_trigger_free_threshold
        # The billing method. Only pay-as-you-go is supported. Default value: POSTPAY.
        self.payment_type = payment_type
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the resource group. This parameter is not supported.
        self.resource_group_id = resource_group_id
        # The tag key-value pairs of the resource. This parameter is not supported.
        self.tag = tag
        # The type of the disk pool. Valid values:
        # - Standard: Basic.
        # 
        # This parameter is required.
        self.type = type
        # The zone ID.
        # 
        # This parameter is required.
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
        if self.capacity_gb is not None:
            result['CapacityGb'] = self.capacity_gb

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.disk_pool_name is not None:
            result['DiskPoolName'] = self.disk_pool_name

        if self.enable_auto_expand is not None:
            result['EnableAutoExpand'] = self.enable_auto_expand

        if self.expand_target_threshold is not None:
            result['ExpandTargetThreshold'] = self.expand_target_threshold

        if self.expand_trigger_free_threshold is not None:
            result['ExpandTriggerFreeThreshold'] = self.expand_trigger_free_threshold

        if self.payment_type is not None:
            result['PaymentType'] = self.payment_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['Type'] = self.type

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CapacityGb') is not None:
            self.capacity_gb = m.get('CapacityGb')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DiskPoolName') is not None:
            self.disk_pool_name = m.get('DiskPoolName')

        if m.get('EnableAutoExpand') is not None:
            self.enable_auto_expand = m.get('EnableAutoExpand')

        if m.get('ExpandTargetThreshold') is not None:
            self.expand_target_threshold = m.get('ExpandTargetThreshold')

        if m.get('ExpandTriggerFreeThreshold') is not None:
            self.expand_trigger_free_threshold = m.get('ExpandTriggerFreeThreshold')

        if m.get('PaymentType') is not None:
            self.payment_type = m.get('PaymentType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateDiskPoolRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateDiskPoolRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the resource. Valid values of N: 1 to 20. The tag key cannot be an empty string. It can be up to 128 characters in length and cannot start with aliyun or acs:. It cannot contain http:// or https://.
        self.key = key
        # The tag value of the resource. Valid values of N: 1 to 20. The tag value can be an empty string. It can be up to 128 characters in length and cannot start with acs:. It cannot contain http:// or https://.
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

