# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AggregateAuditLogsShrinkRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        dry_run: bool = None,
        end_time: str = None,
        filter_shrink: str = None,
        group_by_shrink: str = None,
        limit: int = None,
        measures_shrink: str = None,
        next_token: str = None,
        node_id: str = None,
        order_by_shrink: str = None,
        region_id: str = None,
        require_committed: bool = None,
        start_time: str = None,
        time_bucket_shrink: str = None,
    ):
        # The instance ID.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # Specifies whether to perform only validation and scan volume estimation without actual execution.
        self.dry_run = dry_run
        # The end time of the query in ISO 8601 format.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The filter conditions. A single condition supports all operators. AND, OR, and NOT support one level of scalar subconditions. Split complex expressions into multiple structured QueryAuditLogs or AggregateAuditLogs requests.
        self.filter_shrink = filter_shrink
        # The list of dimensions for aggregation grouping.
        self.group_by_shrink = group_by_shrink
        # The maximum number of aggregation results to return.
        self.limit = limit
        # The list of measure definitions for aggregation.
        self.measures_shrink = measures_shrink
        # The cursor for the next page. This token is bound to the fixed snapshot selected in the initial request, along with its filter, group by, measure, and order by conditions. These conditions must remain unchanged during pagination.
        self.next_token = next_token
        # The client-facing node of the MySQL cluster, such as rn-xxx. Filters events within filtered query time window based on the host and port of the current node, without tracing historical node ownership. If omitted, filtered query remains at the instance level.
        self.node_id = node_id
        # The list of sorting rules.
        self.order_by_shrink = order_by_shrink
        # The ID of the region where the instance resides. The request uses the ApsaraDB RDS endpoint of this region.
        # 
        # This parameter is required.
        self.region_id = region_id
        # Specifies whether to read only committed and stable data. Set this parameter to true for tasks that require complete pagination, such as directory building.
        self.require_committed = require_committed
        # The start time of the query in ISO 8601 format.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The configuration for time bucket aggregation.
        self.time_bucket_shrink = time_bucket_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.filter_shrink is not None:
            result['Filter'] = self.filter_shrink

        if self.group_by_shrink is not None:
            result['GroupBy'] = self.group_by_shrink

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.measures_shrink is not None:
            result['Measures'] = self.measures_shrink

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.order_by_shrink is not None:
            result['OrderBy'] = self.order_by_shrink

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.require_committed is not None:
            result['RequireCommitted'] = self.require_committed

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.time_bucket_shrink is not None:
            result['TimeBucket'] = self.time_bucket_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Filter') is not None:
            self.filter_shrink = m.get('Filter')

        if m.get('GroupBy') is not None:
            self.group_by_shrink = m.get('GroupBy')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('Measures') is not None:
            self.measures_shrink = m.get('Measures')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('OrderBy') is not None:
            self.order_by_shrink = m.get('OrderBy')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequireCommitted') is not None:
            self.require_committed = m.get('RequireCommitted')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TimeBucket') is not None:
            self.time_bucket_shrink = m.get('TimeBucket')

        return self

