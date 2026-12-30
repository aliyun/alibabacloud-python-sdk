# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetLineageEdgesRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        direction: str = None,
        object_name: str = None,
        recent_seconds: int = None,
        region_id: str = None,
    ):
        # The ID of the AnalyticDB for MySQL Data Lakehouse Edition cluster for which you want to query lineage information.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The query direction. Default value: BOTH. This value queries both direct upstream and downstream relationships.
        self.direction = direction
        # The canonical physical identifier of the lineage object. You can call the GetLineageObjectName operation to obtain this identifier.
        # 
        # This parameter is required.
        self.object_name = object_name
        # The time range in seconds within which lineage events occurred. The value must be a positive integer, including the start time. If this parameter is not specified, all recorded direct relationships are queried.
        self.recent_seconds = recent_seconds
        # The ID of the region where the target cluster is deployed. You can call the DescribeRegions operation to query supported regions.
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
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.object_name is not None:
            result['ObjectName'] = self.object_name

        if self.recent_seconds is not None:
            result['RecentSeconds'] = self.recent_seconds

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('ObjectName') is not None:
            self.object_name = m.get('ObjectName')

        if m.get('RecentSeconds') is not None:
            self.recent_seconds = m.get('RecentSeconds')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

