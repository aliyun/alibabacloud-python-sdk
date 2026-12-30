# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetLineageEvidenceRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        process_id: str = None,
        region_id: str = None,
    ):
        # The ID of the AnalyticDB for MySQL Data Lakehouse Edition cluster for which you want to query lineage information.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The process ID of the lineage evidence. You can obtain this ID from the Items returned by ListEdgeEvidence.
        # 
        # This parameter is required.
        self.process_id = process_id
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

        if self.process_id is not None:
            result['ProcessId'] = self.process_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('ProcessId') is not None:
            self.process_id = m.get('ProcessId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

