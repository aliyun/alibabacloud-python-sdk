# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyLogAutoScalePolicyRequest(DaraModel):
    def __init__(
        self,
        expand_enabled: bool = None,
        expand_max_capacity_tb: float = None,
        expand_step_tb: float = None,
        expand_threshold_percent: int = None,
        instance_id: str = None,
        region_id: str = None,
        resource_manager_resource_group_id: str = None,
    ):
        # Specifies whether to enable automatic scaling for log storage capacity. Valid values:
        # 
        # - **true**: enables automatic scaling.
        # - **false**: disables automatic scaling.
        # 
        # This parameter is required.
        self.expand_enabled = expand_enabled
        # The maximum log storage capacity for automatic scaling. Unit: TB. Valid values: 0.1 to 500. The value can be rounded to one decimal place. This parameter is required when **ExpandEnabled** is set to **true**.
        # 
        # > Automatic scaling stops when the capacity of the Logstore reaches or exceeds the specified upper limit.
        self.expand_max_capacity_tb = expand_max_capacity_tb
        # The log storage capacity increment for each scaling event. Unit: TB. Valid values: 0.1 to 10. The value can be rounded to one decimal place. This parameter is required when **ExpandEnabled** is set to **true**.
        self.expand_step_tb = expand_step_tb
        # The log usage threshold that triggers automatic scaling. Unit: percentage. Valid values: 50 to 95. This parameter is required when **ExpandEnabled** is set to **true**.
        self.expand_threshold_percent = expand_threshold_percent
        # Instance ID of the WAF instance.
        # 
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query instance ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the Alibaba Cloud resource group.
        self.resource_manager_resource_group_id = resource_manager_resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expand_enabled is not None:
            result['ExpandEnabled'] = self.expand_enabled

        if self.expand_max_capacity_tb is not None:
            result['ExpandMaxCapacityTB'] = self.expand_max_capacity_tb

        if self.expand_step_tb is not None:
            result['ExpandStepTB'] = self.expand_step_tb

        if self.expand_threshold_percent is not None:
            result['ExpandThresholdPercent'] = self.expand_threshold_percent

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_manager_resource_group_id is not None:
            result['ResourceManagerResourceGroupId'] = self.resource_manager_resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpandEnabled') is not None:
            self.expand_enabled = m.get('ExpandEnabled')

        if m.get('ExpandMaxCapacityTB') is not None:
            self.expand_max_capacity_tb = m.get('ExpandMaxCapacityTB')

        if m.get('ExpandStepTB') is not None:
            self.expand_step_tb = m.get('ExpandStepTB')

        if m.get('ExpandThresholdPercent') is not None:
            self.expand_threshold_percent = m.get('ExpandThresholdPercent')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceManagerResourceGroupId') is not None:
            self.resource_manager_resource_group_id = m.get('ResourceManagerResourceGroupId')

        return self

