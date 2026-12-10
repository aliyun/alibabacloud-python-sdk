# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteMultiModalKnowledgeBaseRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        mmkb_name: str = None,
        region_id: str = None,
    ):
        # The cluster ID.
        self.dbcluster_id = dbcluster_id
        # The name of the AnalyticDB for MySQL multimodal knowledge base to delete.
        self.mmkb_name = mmkb_name
        # The region ID.
        # 
        # > You can call the DescribeRegions operation to query the region ID of a specified Data Lakehouse Edition cluster.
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

        if self.mmkb_name is not None:
            result['MmkbName'] = self.mmkb_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('MmkbName') is not None:
            self.mmkb_name = m.get('MmkbName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

