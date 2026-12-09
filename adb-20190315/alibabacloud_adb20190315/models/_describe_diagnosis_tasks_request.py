# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDiagnosisTasksRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        host: str = None,
        order: str = None,
        page_number: int = None,
        page_size: int = None,
        process_id: str = None,
        region_id: str = None,
        stage_id: str = None,
        state: str = None,
    ):
        # The cluster ID.
        # 
        # > You can call the [DescribeDBClusters](https://help.aliyun.com/document_detail/129857.html) operation to query the cluster ID of an AnalyticDB for MySQL Data Warehouse Edition cluster in your account.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The IP address from which the query is initiated.
        self.host = host
        # Sorts tasks in ascending or descending order based on a specified field. The parameter value must be a JSON string. Example: `[{"Field":"CreateTime", "Type":"desc"}]`
        # 
        # > * `Field`: the name of the field to sort by. Valid fields: `State`, `CreateTime`, `DBName`, `ProcessID`, `UpdateTime`, `JobName`, and `ProcessRows`.
        # > * `Type`: the sort order. Valid values: `Desc` (descending order) and `Asc` (ascending order). The value is case-insensitive.
        self.order = order
        # The page number.
        self.page_number = page_number
        # The number of entries per page. Valid values:
        # - 30 (default).
        # - 50.
        # - 100.
        self.page_size = page_size
        # The task ID.
        # > You can call the [DescribeProcessList](https://help.aliyun.com/document_detail/190092.html) operation to query the task ID of the target SQL query.
        # 
        # This parameter is required.
        self.process_id = process_id
        # The region ID.
        # > You can call the [DescribeRegions](https://help.aliyun.com/document_detail/143074.html) operation to query the region IDs supported by AnalyticDB for MySQL Data Warehouse Edition.
        self.region_id = region_id
        # The ID of a stage in the query that corresponds to the specified ProcessId.
        # 
        # This parameter is required.
        self.stage_id = stage_id
        # The status of the asynchronous import or export task to query. Valid values:
        # * **RUNNING**: The task is running.
        # * **FINISHED**: The task is successful.
        # * **FAILED**: The task failed.
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.host is not None:
            result['Host'] = self.host

        if self.order is not None:
            result['Order'] = self.order

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.process_id is not None:
            result['ProcessId'] = self.process_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.stage_id is not None:
            result['StageId'] = self.stage_id

        if self.state is not None:
            result['State'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProcessId') is not None:
            self.process_id = m.get('ProcessId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StageId') is not None:
            self.stage_id = m.get('StageId')

        if m.get('State') is not None:
            self.state = m.get('State')

        return self

