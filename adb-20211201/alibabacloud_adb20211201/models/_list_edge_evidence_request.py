# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEdgeEvidenceRequest(DaraModel):
    def __init__(
        self,
        after_process_id: str = None,
        dbcluster_id: str = None,
        page_size: int = None,
        region_id: str = None,
        source_object_name: str = None,
        target_object_name: str = None,
    ):
        # The pagination cursor. Do not specify this parameter for the first query. For subsequent queries, specify the NextProcessId returned from the previous page. The result does not include the evidence corresponding to the cursor.
        self.after_process_id = after_process_id
        # The ID of the AnalyticDB for MySQL Data Lakehouse Edition cluster for which you want to query lineage information.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The maximum number of evidence records to return per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The ID of the region where the target cluster resides. You can call DescribeRegions to query supported regions.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The canonical physical identifier of the source object. Use the SourceObjectName and TargetObjectName of the same relationship returned by GetLineageEdges.
        # 
        # This parameter is required.
        self.source_object_name = source_object_name
        # The canonical physical identifier of the target object. The source object points to the target object. Keep the direction consistent when you query the lineage.
        # 
        # This parameter is required.
        self.target_object_name = target_object_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.after_process_id is not None:
            result['AfterProcessId'] = self.after_process_id

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.source_object_name is not None:
            result['SourceObjectName'] = self.source_object_name

        if self.target_object_name is not None:
            result['TargetObjectName'] = self.target_object_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AfterProcessId') is not None:
            self.after_process_id = m.get('AfterProcessId')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SourceObjectName') is not None:
            self.source_object_name = m.get('SourceObjectName')

        if m.get('TargetObjectName') is not None:
            self.target_object_name = m.get('TargetObjectName')

        return self

