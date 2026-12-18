# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TransferInstanceClassRequest(DaraModel):
    def __init__(
        self,
        database_count: int = None,
        dts_job_id: str = None,
        instance_class: str = None,
        order_type: str = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The number of subtasks for the destination ApsaraDB for Redis Cluster Edition instance. This parameter is used only to upgrade or downgrade the number of Redis subtasks. Valid values: 1 to 64. When you upgrade the configuration, the value must be greater than the current number and cannot exceed the number of shards in the source. When you downgrade the configuration, the value must be less than the current number.
        self.database_count = database_count
        # The ID of the data migration or synchronization task. You can call the [DescribeDtsJobs](https://help.aliyun.com/document_detail/209702.html) operation to query the ID.
        # 
        # This parameter is required.
        self.dts_job_id = dts_job_id
        # The instance specifications after the upgrade. You can call the [DescribeDtsJobDetail](https://help.aliyun.com/document_detail/208925.html) operation to query the instance specifications before the upgrade.
        # 
        # > For more information about the supported specifications and the upper limit of performance (RPS), see [Specifications of data migration links](https://help.aliyun.com/document_detail/26606.html) and [Specifications of data synchronization links](https://help.aliyun.com/document_detail/26605.html).
        # 
        # This parameter is required.
        self.instance_class = instance_class
        # The order type. Set the value to **UPGRADE**.
        # 
        # This parameter is required.
        self.order_type = order_type
        # The region ID of the DTS instance. For more information, see [Supported regions](https://help.aliyun.com/document_detail/141033.html).
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.database_count is not None:
            result['DatabaseCount'] = self.database_count

        if self.dts_job_id is not None:
            result['DtsJobId'] = self.dts_job_id

        if self.instance_class is not None:
            result['InstanceClass'] = self.instance_class

        if self.order_type is not None:
            result['OrderType'] = self.order_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatabaseCount') is not None:
            self.database_count = m.get('DatabaseCount')

        if m.get('DtsJobId') is not None:
            self.dts_job_id = m.get('DtsJobId')

        if m.get('InstanceClass') is not None:
            self.instance_class = m.get('InstanceClass')

        if m.get('OrderType') is not None:
            self.order_type = m.get('OrderType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

