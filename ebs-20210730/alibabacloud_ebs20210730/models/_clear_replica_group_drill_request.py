# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ClearReplicaGroupDrillRequest(DaraModel):
    def __init__(
        self,
        drill_id: str = None,
        group_id: str = None,
        region_id: str = None,
    ):
        # The drill ID. You can call the [DescribeReplicaGroupDrills](https://help.aliyun.com/document_detail/2584481.html) operation to query the disaster recovery drills of replication pairs in the current region. A drill is created by calling the StartReplicaGroupDrill operation, which returns the drill ID in the response.
        # 
        # This parameter is required.
        self.drill_id = drill_id
        # The replication group ID. You can call the [DescribeDiskReplicaGroups](https://help.aliyun.com/document_detail/426614.html) operation to query the list of asynchronous replication groups and obtain the replication group ID.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The region ID. You can call [DescribeRegions](https://help.aliyun.com/document_detail/354276.html) to query the regions that support asynchronous replication.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.drill_id is not None:
            result['DrillId'] = self.drill_id

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DrillId') is not None:
            self.drill_id = m.get('DrillId')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

