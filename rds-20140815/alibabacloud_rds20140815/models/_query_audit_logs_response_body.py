# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class QueryAuditLogsResponseBody(DaraModel):
    def __init__(
        self,
        columns: List[main_models.QueryAuditLogsResponseBodyColumns] = None,
        data_completeness: main_models.QueryAuditLogsResponseBodyDataCompleteness = None,
        dry_run: bool = None,
        estimated_scanned_bytes: int = None,
        max_results: int = None,
        next_token: str = None,
        query_id: str = None,
        records: List[Dict[str, Any]] = None,
        request_id: str = None,
        schema_version: str = None,
        snapshot_id: str = None,
        statistics: main_models.QueryAuditLogsResponseBodyStatistics = None,
        truncated: bool = None,
        warnings: List[str] = None,
    ):
        # The returned column definitions.
        self.columns = columns
        # The data integrity information.
        self.data_completeness = data_completeness
        # Indicates whether the result is from a dry run.
        self.dry_run = dry_run
        # The estimated number of bytes to be scanned. This is returned during a dry run.
        self.estimated_scanned_bytes = estimated_scanned_bytes
        # The maximum number of records to return for this query.
        self.max_results = max_results
        # The cursor for the next page. An empty value indicates that no more data is available.
        self.next_token = next_token
        # The query ID.
        self.query_id = query_id
        # The list of SQL asset detail records. Each record is a dynamic key-value structure, and the field types are defined by the columns with the same names in Columns.
        self.records = records
        # Id of the request
        self.request_id = request_id
        # The schema version.
        self.schema_version = schema_version
        # The snapshot ID used for the detail pagination chain in this request. Subsequent pages maintain the same snapshot ID.
        self.snapshot_id = snapshot_id
        # The query statistics information.
        self.statistics = statistics
        # Indicates whether the result is truncated.
        self.truncated = truncated
        # The list of warning messages.
        self.warnings = warnings

    def validate(self):
        if self.columns:
            for v1 in self.columns:
                 if v1:
                    v1.validate()
        if self.data_completeness:
            self.data_completeness.validate()
        if self.statistics:
            self.statistics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Columns'] = []
        if self.columns is not None:
            for k1 in self.columns:
                result['Columns'].append(k1.to_map() if k1 else None)

        if self.data_completeness is not None:
            result['DataCompleteness'] = self.data_completeness.to_map()

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.estimated_scanned_bytes is not None:
            result['EstimatedScannedBytes'] = self.estimated_scanned_bytes

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.records is not None:
            result['Records'] = self.records

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.schema_version is not None:
            result['SchemaVersion'] = self.schema_version

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.statistics is not None:
            result['Statistics'] = self.statistics.to_map()

        if self.truncated is not None:
            result['Truncated'] = self.truncated

        if self.warnings is not None:
            result['Warnings'] = self.warnings

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('Columns') is not None:
            for k1 in m.get('Columns'):
                temp_model = main_models.QueryAuditLogsResponseBodyColumns()
                self.columns.append(temp_model.from_map(k1))

        if m.get('DataCompleteness') is not None:
            temp_model = main_models.QueryAuditLogsResponseBodyDataCompleteness()
            self.data_completeness = temp_model.from_map(m.get('DataCompleteness'))

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EstimatedScannedBytes') is not None:
            self.estimated_scanned_bytes = m.get('EstimatedScannedBytes')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('Records') is not None:
            self.records = m.get('Records')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SchemaVersion') is not None:
            self.schema_version = m.get('SchemaVersion')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('Statistics') is not None:
            temp_model = main_models.QueryAuditLogsResponseBodyStatistics()
            self.statistics = temp_model.from_map(m.get('Statistics'))

        if m.get('Truncated') is not None:
            self.truncated = m.get('Truncated')

        if m.get('Warnings') is not None:
            self.warnings = m.get('Warnings')

        return self

class QueryAuditLogsResponseBodyStatistics(DaraModel):
    def __init__(
        self,
        elapsed_millis: int = None,
        returned_rows: int = None,
        scanned_bytes: int = None,
        scanned_rows: int = None,
    ):
        # The query duration reported by the service for this request, in milliseconds.
        self.elapsed_millis = elapsed_millis
        # The number of rows returned in this response. This is not the total number of rows for the entire query or instance.
        self.returned_rows = returned_rows
        # The number of bytes scanned by this query. This is not equal to the number of bytes returned or downloaded.
        self.scanned_bytes = scanned_bytes
        # The number of rows scanned by this query. This is not equal to the number of rows returned.
        self.scanned_rows = scanned_rows

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.elapsed_millis is not None:
            result['ElapsedMillis'] = self.elapsed_millis

        if self.returned_rows is not None:
            result['ReturnedRows'] = self.returned_rows

        if self.scanned_bytes is not None:
            result['ScannedBytes'] = self.scanned_bytes

        if self.scanned_rows is not None:
            result['ScannedRows'] = self.scanned_rows

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ElapsedMillis') is not None:
            self.elapsed_millis = m.get('ElapsedMillis')

        if m.get('ReturnedRows') is not None:
            self.returned_rows = m.get('ReturnedRows')

        if m.get('ScannedBytes') is not None:
            self.scanned_bytes = m.get('ScannedBytes')

        if m.get('ScannedRows') is not None:
            self.scanned_rows = m.get('ScannedRows')

        return self

class QueryAuditLogsResponseBodyDataCompleteness(DaraModel):
    def __init__(
        self,
        complete_through: str = None,
        ingestion_lag_seconds: int = None,
        latest_event_time: str = None,
        status: str = None,
    ):
        # The committed data watermark in ISO 8601 format. If this is earlier than the request end time, the entire window cannot be claimed as complete.
        self.complete_through = complete_through
        # The estimated data ingestion lag in seconds. A missing value indicates that the lag is unknown and is not defaulted to 0.
        self.ingestion_lag_seconds = ingestion_lag_seconds
        # The time of the most recent event in the currently visible data, in ISO 8601 format. This value may be empty.
        self.latest_event_time = latest_event_time
        # The current data completeness status. Combine this with CompleteThrough to determine window coverage. The status itself does not prove end-to-end zero loss.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.complete_through is not None:
            result['CompleteThrough'] = self.complete_through

        if self.ingestion_lag_seconds is not None:
            result['IngestionLagSeconds'] = self.ingestion_lag_seconds

        if self.latest_event_time is not None:
            result['LatestEventTime'] = self.latest_event_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompleteThrough') is not None:
            self.complete_through = m.get('CompleteThrough')

        if m.get('IngestionLagSeconds') is not None:
            self.ingestion_lag_seconds = m.get('IngestionLagSeconds')

        if m.get('LatestEventTime') is not None:
            self.latest_event_time = m.get('LatestEventTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class QueryAuditLogsResponseBodyColumns(DaraModel):
    def __init__(
        self,
        aggregatable: bool = None,
        description: str = None,
        filterable: bool = None,
        name: str = None,
        nullable: bool = None,
        sortable: bool = None,
        supported_operators: List[str] = None,
        type: str = None,
    ):
        # The historical aggregation capability flag. Grouping is subject to Groupable, and aggregate functions are subject to the SupportedAggregateFunctions of the column.
        self.aggregatable = aggregatable
        # The description of the field.
        self.description = description
        # Indicates whether the column can be used as a filter field. This is also subject to the limitations of SupportedOperators.
        self.filterable = filterable
        # The name of the field. The original name returned by the current schema is used during the query.
        self.name = name
        # Indicates whether the column allows null values. Missing values cannot be forcibly converted to zero or empty strings.
        self.nullable = nullable
        # Indicates whether the column can be used as an OrderBy field.
        self.sortable = sortable
        # The filter operators supported by the field. Arbitrary operators cannot be used simply because the field is readable.
        self.supported_operators = supported_operators
        # The logical type of the field. Values such as numbers, booleans, timestamps, and nulls are processed based on this type.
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

        if self.name is not None:
            result['Name'] = self.name

        if self.nullable is not None:
            result['Nullable'] = self.nullable

        if self.sortable is not None:
            result['Sortable'] = self.sortable

        if self.supported_operators is not None:
            result['SupportedOperators'] = self.supported_operators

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

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Nullable') is not None:
            self.nullable = m.get('Nullable')

        if m.get('Sortable') is not None:
            self.sortable = m.get('Sortable')

        if m.get('SupportedOperators') is not None:
            self.supported_operators = m.get('SupportedOperators')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

