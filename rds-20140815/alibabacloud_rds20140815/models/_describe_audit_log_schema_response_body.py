# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class DescribeAuditLogSchemaResponseBody(DaraModel):
    def __init__(
        self,
        capability_version: str = None,
        columns: List[main_models.DescribeAuditLogSchemaResponseBodyColumns] = None,
        logical_table: str = None,
        max_aggregate_measures: int = None,
        max_aggregate_rows: int = None,
        max_filter_depth: int = None,
        max_filter_nodes: int = None,
        max_in_values: int = None,
        max_page_size: int = None,
        max_query_range_days: int = None,
        max_query_range_seconds: int = None,
        node_query_semantics: str = None,
        request_id: str = None,
        schema_version: str = None,
        supported_aggregate_functions: List[str] = None,
        supported_filtered_aggregate_functions: List[str] = None,
        supported_time_buckets: List[str] = None,
        supports_dry_run: bool = None,
        supports_node_id: bool = None,
    ):
        # The summary of the service field policy and the current data lake capability version. Re-obtain this value after it changes.
        self.capability_version = capability_version
        # The list of audit fields.
        self.columns = columns
        # The logical table name for SQL analysis details.
        self.logical_table = logical_table
        # The maximum number of aggregate measures.
        self.max_aggregate_measures = max_aggregate_measures
        # The maximum number of aggregate result rows.
        self.max_aggregate_rows = max_aggregate_rows
        # The maximum depth of the filter tree.
        self.max_filter_depth = max_filter_depth
        # The maximum number of nodes in the filter tree.
        self.max_filter_nodes = max_filter_nodes
        # The maximum total number of filter values in the IN list for the entire request.
        self.max_in_values = max_in_values
        # The maximum page size.
        self.max_page_size = max_page_size
        # The maximum query time span in days.
        self.max_query_range_days = max_query_range_days
        # The maximum query time span in seconds.
        self.max_query_range_seconds = max_query_range_seconds
        # The node attribution time and historical unknown semantics.
        self.node_query_semantics = node_query_semantics
        # Id of the request
        self.request_id = request_id
        # The schema version.
        self.schema_version = schema_version
        # The list of supported aggregate functions.
        self.supported_aggregate_functions = supported_aggregate_functions
        # The aggregate functions that allow an attached filter.
        self.supported_filtered_aggregate_functions = supported_filtered_aggregate_functions
        # The list of supported time bucket granularities.
        self.supported_time_buckets = supported_time_buckets
        # Indicates whether dry-run query estimation is supported.
        self.supports_dry_run = supports_dry_run
        # Indicates whether the source fields required for MySQL cluster NodeId queries are available. This applies only to QueryAuditLogs and AggregateAuditLogs.
        self.supports_node_id = supports_node_id

    def validate(self):
        if self.columns:
            for v1 in self.columns:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.capability_version is not None:
            result['CapabilityVersion'] = self.capability_version

        result['Columns'] = []
        if self.columns is not None:
            for k1 in self.columns:
                result['Columns'].append(k1.to_map() if k1 else None)

        if self.logical_table is not None:
            result['LogicalTable'] = self.logical_table

        if self.max_aggregate_measures is not None:
            result['MaxAggregateMeasures'] = self.max_aggregate_measures

        if self.max_aggregate_rows is not None:
            result['MaxAggregateRows'] = self.max_aggregate_rows

        if self.max_filter_depth is not None:
            result['MaxFilterDepth'] = self.max_filter_depth

        if self.max_filter_nodes is not None:
            result['MaxFilterNodes'] = self.max_filter_nodes

        if self.max_in_values is not None:
            result['MaxInValues'] = self.max_in_values

        if self.max_page_size is not None:
            result['MaxPageSize'] = self.max_page_size

        if self.max_query_range_days is not None:
            result['MaxQueryRangeDays'] = self.max_query_range_days

        if self.max_query_range_seconds is not None:
            result['MaxQueryRangeSeconds'] = self.max_query_range_seconds

        if self.node_query_semantics is not None:
            result['NodeQuerySemantics'] = self.node_query_semantics

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.schema_version is not None:
            result['SchemaVersion'] = self.schema_version

        if self.supported_aggregate_functions is not None:
            result['SupportedAggregateFunctions'] = self.supported_aggregate_functions

        if self.supported_filtered_aggregate_functions is not None:
            result['SupportedFilteredAggregateFunctions'] = self.supported_filtered_aggregate_functions

        if self.supported_time_buckets is not None:
            result['SupportedTimeBuckets'] = self.supported_time_buckets

        if self.supports_dry_run is not None:
            result['SupportsDryRun'] = self.supports_dry_run

        if self.supports_node_id is not None:
            result['SupportsNodeId'] = self.supports_node_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CapabilityVersion') is not None:
            self.capability_version = m.get('CapabilityVersion')

        self.columns = []
        if m.get('Columns') is not None:
            for k1 in m.get('Columns'):
                temp_model = main_models.DescribeAuditLogSchemaResponseBodyColumns()
                self.columns.append(temp_model.from_map(k1))

        if m.get('LogicalTable') is not None:
            self.logical_table = m.get('LogicalTable')

        if m.get('MaxAggregateMeasures') is not None:
            self.max_aggregate_measures = m.get('MaxAggregateMeasures')

        if m.get('MaxAggregateRows') is not None:
            self.max_aggregate_rows = m.get('MaxAggregateRows')

        if m.get('MaxFilterDepth') is not None:
            self.max_filter_depth = m.get('MaxFilterDepth')

        if m.get('MaxFilterNodes') is not None:
            self.max_filter_nodes = m.get('MaxFilterNodes')

        if m.get('MaxInValues') is not None:
            self.max_in_values = m.get('MaxInValues')

        if m.get('MaxPageSize') is not None:
            self.max_page_size = m.get('MaxPageSize')

        if m.get('MaxQueryRangeDays') is not None:
            self.max_query_range_days = m.get('MaxQueryRangeDays')

        if m.get('MaxQueryRangeSeconds') is not None:
            self.max_query_range_seconds = m.get('MaxQueryRangeSeconds')

        if m.get('NodeQuerySemantics') is not None:
            self.node_query_semantics = m.get('NodeQuerySemantics')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SchemaVersion') is not None:
            self.schema_version = m.get('SchemaVersion')

        if m.get('SupportedAggregateFunctions') is not None:
            self.supported_aggregate_functions = m.get('SupportedAggregateFunctions')

        if m.get('SupportedFilteredAggregateFunctions') is not None:
            self.supported_filtered_aggregate_functions = m.get('SupportedFilteredAggregateFunctions')

        if m.get('SupportedTimeBuckets') is not None:
            self.supported_time_buckets = m.get('SupportedTimeBuckets')

        if m.get('SupportsDryRun') is not None:
            self.supports_dry_run = m.get('SupportsDryRun')

        if m.get('SupportsNodeId') is not None:
            self.supports_node_id = m.get('SupportsNodeId')

        return self

class DescribeAuditLogSchemaResponseBodyColumns(DaraModel):
    def __init__(
        self,
        aggregatable: bool = None,
        description: str = None,
        filterable: bool = None,
        groupable: bool = None,
        max_keyword_bytes: int = None,
        name: str = None,
        nullable: bool = None,
        selectable: bool = None,
        sensitive: bool = None,
        sortable: bool = None,
        supported_aggregate_functions: List[str] = None,
        supported_operators: List[str] = None,
        text_match_mode: str = None,
        type: str = None,
    ):
        # The historical aggregation capability marker. For grouping, refer to Groupable. For aggregate functions, refer to the SupportedAggregateFunctions of the column.
        self.aggregatable = aggregatable
        # The description of the field meaning.
        self.description = description
        # Indicates whether the column can be used as a filter field. This is also subject to the limits of SupportedOperators.
        self.filterable = filterable
        # Indicates whether the column can be used as a grouping dimension. You cannot infer this from Aggregatable.
        self.groupable = groupable
        # The maximum number of UTF-8 bytes for a single text keyword.
        self.max_keyword_bytes = max_keyword_bytes
        # The field name. Use the original name returned by the current schema when querying.
        self.name = name
        # Indicates whether the column allows null values. Missing values cannot be forcibly converted to zero or empty strings.
        self.nullable = nullable
        # Indicates whether detail selection and export are allowed.
        self.selectable = selectable
        # Indicates whether the field contains sensitive content.
        self.sensitive = sensitive
        # Indicates whether the column can be used as an OrderBy field.
        self.sortable = sortable
        # The aggregate functions allowed for the field. You cannot infer this from the global function list.
        self.supported_aggregate_functions = supported_aggregate_functions
        # The filter operators supported by the field. You cannot use arbitrary operators just because the field is readable.
        self.supported_operators = supported_operators
        # The text match semantics.
        self.text_match_mode = text_match_mode
        # The logical type of the field. Process numeric, Boolean, time, and null values based on the type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aggregatable is not None:
            result['Aggregatable'] = self.aggregatable

        if self.description is not None:
            result['Description'] = self.description

        if self.filterable is not None:
            result['Filterable'] = self.filterable

        if self.groupable is not None:
            result['Groupable'] = self.groupable

        if self.max_keyword_bytes is not None:
            result['MaxKeywordBytes'] = self.max_keyword_bytes

        if self.name is not None:
            result['Name'] = self.name

        if self.nullable is not None:
            result['Nullable'] = self.nullable

        if self.selectable is not None:
            result['Selectable'] = self.selectable

        if self.sensitive is not None:
            result['Sensitive'] = self.sensitive

        if self.sortable is not None:
            result['Sortable'] = self.sortable

        if self.supported_aggregate_functions is not None:
            result['SupportedAggregateFunctions'] = self.supported_aggregate_functions

        if self.supported_operators is not None:
            result['SupportedOperators'] = self.supported_operators

        if self.text_match_mode is not None:
            result['TextMatchMode'] = self.text_match_mode

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Aggregatable') is not None:
            self.aggregatable = m.get('Aggregatable')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Filterable') is not None:
            self.filterable = m.get('Filterable')

        if m.get('Groupable') is not None:
            self.groupable = m.get('Groupable')

        if m.get('MaxKeywordBytes') is not None:
            self.max_keyword_bytes = m.get('MaxKeywordBytes')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Nullable') is not None:
            self.nullable = m.get('Nullable')

        if m.get('Selectable') is not None:
            self.selectable = m.get('Selectable')

        if m.get('Sensitive') is not None:
            self.sensitive = m.get('Sensitive')

        if m.get('Sortable') is not None:
            self.sortable = m.get('Sortable')

        if m.get('SupportedAggregateFunctions') is not None:
            self.supported_aggregate_functions = m.get('SupportedAggregateFunctions')

        if m.get('SupportedOperators') is not None:
            self.supported_operators = m.get('SupportedOperators')

        if m.get('TextMatchMode') is not None:
            self.text_match_mode = m.get('TextMatchMode')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

