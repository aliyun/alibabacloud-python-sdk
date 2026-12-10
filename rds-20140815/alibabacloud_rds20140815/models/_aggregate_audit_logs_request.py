# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class AggregateAuditLogsRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        dry_run: bool = None,
        end_time: str = None,
        filter: main_models.AggregateAuditLogsRequestFilter = None,
        group_by: List[str] = None,
        limit: int = None,
        measures: List[main_models.AggregateAuditLogsRequestMeasures] = None,
        next_token: str = None,
        node_id: str = None,
        order_by: List[main_models.AggregateAuditLogsRequestOrderBy] = None,
        region_id: str = None,
        require_committed: bool = None,
        start_time: str = None,
        time_bucket: main_models.AggregateAuditLogsRequestTimeBucket = None,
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
        self.filter = filter
        # The list of dimensions for aggregation grouping.
        self.group_by = group_by
        # The maximum number of aggregation results to return.
        self.limit = limit
        # The list of measure definitions for aggregation.
        self.measures = measures
        # The cursor for the next page. This token is bound to the fixed snapshot selected in the initial request, along with its filter, group by, measure, and order by conditions. These conditions must remain unchanged during pagination.
        self.next_token = next_token
        # The client-facing node of the MySQL cluster, such as rn-xxx. Filters events within filtered query time window based on the host and port of the current node, without tracing historical node ownership. If omitted, filtered query remains at the instance level.
        self.node_id = node_id
        # The list of sorting rules.
        self.order_by = order_by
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
        self.time_bucket = time_bucket

    def validate(self):
        if self.filter:
            self.filter.validate()
        if self.measures:
            for v1 in self.measures:
                 if v1:
                    v1.validate()
        if self.order_by:
            for v1 in self.order_by:
                 if v1:
                    v1.validate()
        if self.time_bucket:
            self.time_bucket.validate()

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

        if self.filter is not None:
            result['Filter'] = self.filter.to_map()

        if self.group_by is not None:
            result['GroupBy'] = self.group_by

        if self.limit is not None:
            result['Limit'] = self.limit

        result['Measures'] = []
        if self.measures is not None:
            for k1 in self.measures:
                result['Measures'].append(k1.to_map() if k1 else None)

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

        if self.require_committed is not None:
            result['RequireCommitted'] = self.require_committed

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.time_bucket is not None:
            result['TimeBucket'] = self.time_bucket.to_map()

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
            temp_model = main_models.AggregateAuditLogsRequestFilter()
            self.filter = temp_model.from_map(m.get('Filter'))

        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        self.measures = []
        if m.get('Measures') is not None:
            for k1 in m.get('Measures'):
                temp_model = main_models.AggregateAuditLogsRequestMeasures()
                self.measures.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        self.order_by = []
        if m.get('OrderBy') is not None:
            for k1 in m.get('OrderBy'):
                temp_model = main_models.AggregateAuditLogsRequestOrderBy()
                self.order_by.append(temp_model.from_map(k1))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequireCommitted') is not None:
            self.require_committed = m.get('RequireCommitted')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TimeBucket') is not None:
            temp_model = main_models.AggregateAuditLogsRequestTimeBucket()
            self.time_bucket = temp_model.from_map(m.get('TimeBucket'))

        return self

class AggregateAuditLogsRequestTimeBucket(DaraModel):
    def __init__(
        self,
        alias: str = None,
        field: str = None,
        interval: str = None,
    ):
        # The alias for the time bucket result. Default value: time_bucket.
        self.alias = alias
        # The time bucket field. Default value: event_time.
        self.field = field
        # The time bucket interval. Valid values: 1m, 5m, 15m, 1h, 6h, and 1d.
        self.interval = interval

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['Alias'] = self.alias

        if self.field is not None:
            result['Field'] = self.field

        if self.interval is not None:
            result['Interval'] = self.interval

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Alias') is not None:
            self.alias = m.get('Alias')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        return self

class AggregateAuditLogsRequestOrderBy(DaraModel):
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

class AggregateAuditLogsRequestMeasures(DaraModel):
    def __init__(
        self,
        alias: str = None,
        field: str = None,
        filter: main_models.AggregateAuditLogsRequestMeasuresFilter = None,
        function: str = None,
        percentile: float = None,
    ):
        # The alias for the result.
        self.alias = alias
        # The field to aggregate.
        self.field = field
        # The filter condition for the current measure. In the first phase, only COUNT is supported, which is used to calculate the total number of executions and the number of errors simultaneously within the same group.
        self.filter = filter
        # The aggregation functions, such as count, sum, avg, max, min, and percentile.
        self.function = function
        # The percentile value used for the percentile function. The value must be greater than 0 and less than 100. For example, 95 indicates P95.
        self.percentile = percentile

    def validate(self):
        if self.filter:
            self.filter.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['Alias'] = self.alias

        if self.field is not None:
            result['Field'] = self.field

        if self.filter is not None:
            result['Filter'] = self.filter.to_map()

        if self.function is not None:
            result['Function'] = self.function

        if self.percentile is not None:
            result['Percentile'] = self.percentile

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Alias') is not None:
            self.alias = m.get('Alias')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('Filter') is not None:
            temp_model = main_models.AggregateAuditLogsRequestMeasuresFilter()
            self.filter = temp_model.from_map(m.get('Filter'))

        if m.get('Function') is not None:
            self.function = m.get('Function')

        if m.get('Percentile') is not None:
            self.percentile = m.get('Percentile')

        return self

class AggregateAuditLogsRequestMeasuresFilter(DaraModel):
    def __init__(
        self,
        field: str = None,
        filters: List[main_models.AggregateAuditLogsRequestMeasuresFilterFilters] = None,
        operator: str = None,
        value: str = None,
        values: List[str] = None,
    ):
        # The name of the filter field. This field is not used for logical operators.
        self.field = field
        # The list of sub-filter conditions used for AND, OR, and NOT operators. Subconditions support scalar operators and do not nest Values or Filters.
        self.filters = filters
        # The operator. Valid values: EQ, NE, GT, GTE, LT, LTE, IN, NOT_IN, LIKE, PREFIX, IS_NULL, IS_NOT_NULL, BETWEEN, AND, OR, and NOT.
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
                temp_model = main_models.AggregateAuditLogsRequestMeasuresFilterFilters()
                self.filters.append(temp_model.from_map(k1))

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class AggregateAuditLogsRequestMeasuresFilterFilters(DaraModel):
    def __init__(
        self,
        field: str = None,
        operator: str = None,
        value: str = None,
    ):
        # The field name allowed by the current schema. This field is not used for logical Filter operators.
        self.field = field
        # The filter operator. Use the SupportedOperators of the field in the current schema. Logical conditions support only one level of scalar subconditions.
        self.operator = operator
        # The value used for single-value filtering, encoded as a string based on the field type. This is not used for IN, NOT_IN, or BETWEEN.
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

class AggregateAuditLogsRequestFilter(DaraModel):
    def __init__(
        self,
        field: str = None,
        filters: List[main_models.AggregateAuditLogsRequestFilterFilters] = None,
        operator: str = None,
        value: str = None,
        values: List[str] = None,
    ):
        # The name of the filter field. This field is not used for logical operators.
        self.field = field
        # The list of sub-filter conditions used for AND, OR, and NOT operators. Subconditions support scalar operators and do not nest Values or Filters.
        self.filters = filters
        # The operator. Valid values: EQ, NE, GT, GTE, LT, LTE, IN, NOT_IN, LIKE, PREFIX, IS_NULL, IS_NOT_NULL, BETWEEN, AND, OR, and NOT.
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
                temp_model = main_models.AggregateAuditLogsRequestFilterFilters()
                self.filters.append(temp_model.from_map(k1))

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class AggregateAuditLogsRequestFilterFilters(DaraModel):
    def __init__(
        self,
        field: str = None,
        operator: str = None,
        value: str = None,
    ):
        # The field name allowed by the current schema. This field is not used for logical Filter operators.
        self.field = field
        # The filter operator. Use the SupportedOperators of the field in the current schema. Logical conditions support only one level of scalar subconditions.
        self.operator = operator
        # The value used for single-value filtering, encoded as a string based on the field type. This is not used for IN, NOT_IN, or BETWEEN.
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

