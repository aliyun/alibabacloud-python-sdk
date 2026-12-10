# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryAuditLogsShrinkRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        dry_run: bool = None,
        end_time: str = None,
        fields_shrink: str = None,
        filter_shrink: str = None,
        max_results: int = None,
        next_token: str = None,
        node_id: str = None,
        order_by_shrink: str = None,
        region_id: str = None,
        start_time: str = None,
    ):
        # The instance ID.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # Specifies whether to only perform validation and scan volume estimation without actual execution.
        self.dry_run = dry_run
        # The end time of the query in ISO 8601 format.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The list of fields to return.
        self.fields_shrink = fields_shrink
        # The filter conditions. Single conditions support all operators. AND, OR, and NOT support one-level scalar sub-conditions. For complex expressions, split them into multiple structured QueryAuditLogs or AggregateAuditLogs requests.
        self.filter_shrink = filter_shrink
        # The maximum number of records to return for a single query. Valid values: 1 to 10000. Default value: 100. The actual number of records that can be returned is limited by the response size.
        self.max_results = max_results
        # The pagination cursor returned by the previous request.
        self.next_token = next_token
        # The customer-facing node of the MySQL cluster, such as rn-xxx. Filters events within filtered query time window by the current node host and port, without tracing historical node ownership. If omitted, filtered query remains at the instance level.
        self.node_id = node_id
        # The list of sorting rules.
        self.order_by_shrink = order_by_shrink
        # The ID of the region where the instance resides. The request uses the RDS endpoint of this region.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The start time of the query in ISO 8601 format.
        # 
        # This parameter is required.
        self.start_time = start_time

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

        if self.fields_shrink is not None:
            result['Fields'] = self.fields_shrink

        if self.filter_shrink is not None:
            result['Filter'] = self.filter_shrink

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.order_by_shrink is not None:
            result['OrderBy'] = self.order_by_shrink

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Fields') is not None:
            self.fields_shrink = m.get('Fields')

        if m.get('Filter') is not None:
            self.filter_shrink = m.get('Filter')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('OrderBy') is not None:
            self.order_by_shrink = m.get('OrderBy')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

