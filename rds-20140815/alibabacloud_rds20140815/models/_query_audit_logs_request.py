# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class QueryAuditLogsRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        dry_run: bool = None,
        end_time: str = None,
        fields: List[str] = None,
        filter: main_models.QueryAuditLogsRequestFilter = None,
        max_results: int = None,
        next_token: str = None,
        node_id: str = None,
        order_by: List[main_models.QueryAuditLogsRequestOrderBy] = None,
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
        self.fields = fields
        # The filter conditions. Single conditions support all operators. AND, OR, and NOT support one-level scalar sub-conditions. For complex expressions, split them into multiple structured QueryAuditLogs or AggregateAuditLogs requests.
        self.filter = filter
        # The maximum number of records to return for a single query. Valid values: 1 to 10000. Default value: 100. The actual number of records that can be returned is limited by the response size.
        self.max_results = max_results
        # The pagination cursor returned by the previous request.
        self.next_token = next_token
        # The customer-facing node of the MySQL cluster, such as rn-xxx. Filters events within filtered query time window by the current node host and port, without tracing historical node ownership. If omitted, filtered query remains at the instance level.
        self.node_id = node_id
        # The list of sorting rules.
        self.order_by = order_by
        # The ID of the region where the instance resides. The request uses the RDS endpoint of this region.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The start time of the query in ISO 8601 format.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        if self.filter:
            self.filter.validate()
        if self.order_by:
            for v1 in self.order_by:
                 if v1:
                    v1.validate()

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

        if self.fields is not None:
            result['Fields'] = self.fields

        if self.filter is not None:
            result['Filter'] = self.filter.to_map()

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        result['OrderBy'] = []
        if self.order_by is not None:
            for k1 in self.order_by:
                result['OrderBy'].append(k1.to_map() if k1 else None)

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
            self.fields = m.get('Fields')

        if m.get('Filter') is not None:
            temp_model = main_models.QueryAuditLogsRequestFilter()
            self.filter = temp_model.from_map(m.get('Filter'))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        self.order_by = []
        if m.get('OrderBy') is not None:
            for k1 in m.get('OrderBy'):
                temp_model = main_models.QueryAuditLogsRequestOrderBy()
                self.order_by.append(temp_model.from_map(k1))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class QueryAuditLogsRequestOrderBy(DaraModel):
    def __init__(
        self,
        direction: str = None,
        field: str = None,
    ):
        # The sort direction. Valid values: asc and desc.
        self.direction = direction
        # The field to sort by.
        self.field = field

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['Direction'] = self.direction

        if self.field is not None:
            result['Field'] = self.field

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        return self

class QueryAuditLogsRequestFilter(DaraModel):
    def __init__(
        self,
        field: str = None,
        filters: List[main_models.QueryAuditLogsRequestFilterFilters] = None,
        operator: str = None,
        value: str = None,
        values: List[str] = None,
    ):
        # The name of the filter field. This field is not used for logical operators.
        self.field = field
        # The list of sub-filter conditions used for AND, OR, and NOT operators. Sub-conditions support scalar operators and do not nest Values or Filters.
        self.filters = filters
        # The operator. Supported values include EQ, NE, GT, GTE, LT, LTE, IN, NOT_IN, LIKE, PREFIX, IS_NULL, IS_NOT_NULL, BETWEEN, AND, OR, and NOT.
        self.operator = operator
        # The filter value used for single-value operators.
        self.value = value
        # The list of filter values used for IN, NOT_IN, and BETWEEN operators.
        self.values = values

    def validate(self):
        if self.filters:
            for v1 in self.filters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field is not None:
            result['Field'] = self.field

        result['Filters'] = []
        if self.filters is not None:
            for k1 in self.filters:
                result['Filters'].append(k1.to_map() if k1 else None)

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.value is not None:
            result['Value'] = self.value

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Field') is not None:
            self.field = m.get('Field')

        self.filters = []
        if m.get('Filters') is not None:
            for k1 in m.get('Filters'):
                temp_model = main_models.QueryAuditLogsRequestFilterFilters()
                self.filters.append(temp_model.from_map(k1))

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class QueryAuditLogsRequestFilterFilters(DaraModel):
    def __init__(
        self,
        field: str = None,
        operator: str = None,
        value: str = None,
    ):
        # The field name allowed by the current schema. This field is not used for logical filter operators.
        self.field = field
        # The filter operator. Use the SupportedOperators of the field in the current schema. Logical conditions only support one-level scalar sub-conditions.
        self.operator = operator
        # The value used for single-value filtering, encoded as a string according to the field type. This is not used for IN, NOT_IN, or BETWEEN.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field is not None:
            result['Field'] = self.field

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

