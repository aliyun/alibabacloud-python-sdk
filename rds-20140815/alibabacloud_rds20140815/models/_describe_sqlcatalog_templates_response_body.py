# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class DescribeSQLCatalogTemplatesResponseBody(DaraModel):
    def __init__(
        self,
        data_completeness: main_models.DescribeSQLCatalogTemplatesResponseBodyDataCompleteness = None,
        generation: int = None,
        latest_source_complete_through: str = None,
        latest_source_snapshot_id: str = None,
        next_token: str = None,
        normalizer_version: str = None,
        request_id: str = None,
        statistics_window: str = None,
        templates: List[main_models.DescribeSQLCatalogTemplatesResponseBodyTemplates] = None,
        time_bucket_interval: str = None,
        trend_points: List[main_models.DescribeSQLCatalogTemplatesResponseBodyTrendPoints] = None,
        trend_templates: List[main_models.DescribeSQLCatalogTemplatesResponseBodyTrendTemplates] = None,
        window_end_time: str = None,
        window_start_time: str = None,
    ):
        # The data watermark and completeness status for this read operation. This only describes the visible commit range and does not prove zero data loss at the source.
        self.data_completeness = data_completeness
        # The catalog release version for this read operation, which is used to interpret the version and pagination consistency of template facts.
        self.generation = generation
        # The source commit watermark for the template facts in ISO 8601 format. This is not a proof of end-to-end zero data loss from the source to the data lake.
        self.latest_source_complete_through = latest_source_complete_through
        # The source snapshot identifier corresponding to the currently published template facts. This identifier cannot be parsed by the client.
        self.latest_source_snapshot_id = latest_source_snapshot_id
        # The opaque cursor for the next page. To retrieve the next page, keep all other parameters identical and replace only this value. An empty value indicates that the read view is fully consumed. If the cursor expires, restart the query from the first page.
        self.next_token = next_token
        # The SQL template normalization rule version. Template identifiers or text may change after an upgrade.
        self.normalizer_version = normalizer_version
        # The request ID used for troubleshooting. This is not an asynchronous task ID.
        self.request_id = request_id
        # The statistics mode. ROLLING_7_DAYS represents the catalog fact window, and QUERY_RANGE represents the user-specified time window. Do not mix metrics between modes.
        self.statistics_window = statistics_window
        # The list of SQL template profiles. The list does not return the template text or anomaly evidence.
        self.templates = templates
        # The window trend granularity. Valid values: 1m, 5m, 15m, 1h, 6h, and 1d. If this parameter is omitted, the service selects a granularity that meets the data point budget.
        self.time_bucket_interval = time_bucket_interval
        # The trend time buckets for the template. The standard mode uses existing calendar-day facts, and the window mode uses the specified time window. Missing coverage cannot be filled with zeros.
        self.trend_points = trend_points
        # The fixed top 5 members selected by total execution count across the full window, independent of ranking metrics.
        self.trend_templates = trend_templates
        # The end time of the current analysis window in ISO 8601 format. This end time is exclusive.
        self.window_end_time = window_end_time
        # The start time of the current analysis window in ISO 8601 format. This field can be empty.
        self.window_start_time = window_start_time

    def validate(self):
        if self.data_completeness:
            self.data_completeness.validate()
        if self.templates:
            for v1 in self.templates:
                 if v1:
                    v1.validate()
        if self.trend_points:
            for v1 in self.trend_points:
                 if v1:
                    v1.validate()
        if self.trend_templates:
            for v1 in self.trend_templates:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_completeness is not None:
            result['DataCompleteness'] = self.data_completeness.to_map()

        if self.generation is not None:
            result['Generation'] = self.generation

        if self.latest_source_complete_through is not None:
            result['LatestSourceCompleteThrough'] = self.latest_source_complete_through

        if self.latest_source_snapshot_id is not None:
            result['LatestSourceSnapshotId'] = self.latest_source_snapshot_id

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.normalizer_version is not None:
            result['NormalizerVersion'] = self.normalizer_version

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.statistics_window is not None:
            result['StatisticsWindow'] = self.statistics_window

        result['Templates'] = []
        if self.templates is not None:
            for k1 in self.templates:
                result['Templates'].append(k1.to_map() if k1 else None)

        if self.time_bucket_interval is not None:
            result['TimeBucketInterval'] = self.time_bucket_interval

        result['TrendPoints'] = []
        if self.trend_points is not None:
            for k1 in self.trend_points:
                result['TrendPoints'].append(k1.to_map() if k1 else None)

        result['TrendTemplates'] = []
        if self.trend_templates is not None:
            for k1 in self.trend_templates:
                result['TrendTemplates'].append(k1.to_map() if k1 else None)

        if self.window_end_time is not None:
            result['WindowEndTime'] = self.window_end_time

        if self.window_start_time is not None:
            result['WindowStartTime'] = self.window_start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataCompleteness') is not None:
            temp_model = main_models.DescribeSQLCatalogTemplatesResponseBodyDataCompleteness()
            self.data_completeness = temp_model.from_map(m.get('DataCompleteness'))

        if m.get('Generation') is not None:
            self.generation = m.get('Generation')

        if m.get('LatestSourceCompleteThrough') is not None:
            self.latest_source_complete_through = m.get('LatestSourceCompleteThrough')

        if m.get('LatestSourceSnapshotId') is not None:
            self.latest_source_snapshot_id = m.get('LatestSourceSnapshotId')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('NormalizerVersion') is not None:
            self.normalizer_version = m.get('NormalizerVersion')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('StatisticsWindow') is not None:
            self.statistics_window = m.get('StatisticsWindow')

        self.templates = []
        if m.get('Templates') is not None:
            for k1 in m.get('Templates'):
                temp_model = main_models.DescribeSQLCatalogTemplatesResponseBodyTemplates()
                self.templates.append(temp_model.from_map(k1))

        if m.get('TimeBucketInterval') is not None:
            self.time_bucket_interval = m.get('TimeBucketInterval')

        self.trend_points = []
        if m.get('TrendPoints') is not None:
            for k1 in m.get('TrendPoints'):
                temp_model = main_models.DescribeSQLCatalogTemplatesResponseBodyTrendPoints()
                self.trend_points.append(temp_model.from_map(k1))

        self.trend_templates = []
        if m.get('TrendTemplates') is not None:
            for k1 in m.get('TrendTemplates'):
                temp_model = main_models.DescribeSQLCatalogTemplatesResponseBodyTrendTemplates()
                self.trend_templates.append(temp_model.from_map(k1))

        if m.get('WindowEndTime') is not None:
            self.window_end_time = m.get('WindowEndTime')

        if m.get('WindowStartTime') is not None:
            self.window_start_time = m.get('WindowStartTime')

        return self

class DescribeSQLCatalogTemplatesResponseBodyTrendTemplates(DaraModel):
    def __init__(
        self,
        affected_rows_30days: int = None,
        affected_rows_7days: int = None,
        alert_rule_references: List[Dict[str, Any]] = None,
        anomaly_flags: List[str] = None,
        average_latency_microseconds_30days: int = None,
        average_latency_microseconds_7days: int = None,
        catalog_available: bool = None,
        coverage_mode: str = None,
        coverage_start: str = None,
        current_top: bool = None,
        database_name: str = None,
        error_count_30days: int = None,
        error_count_7days: int = None,
        error_rate_30days: str = None,
        error_rate_7days: str = None,
        execution_count_30days: int = None,
        execution_count_7days: int = None,
        execution_count_total: int = None,
        facts_as_of: str = None,
        first_seen_at: str = None,
        last_seen_at: str = None,
        latency_sample_count_7days: int = None,
        manual_profile: Dict[str, Any] = None,
        maximum_latency_microseconds_30days: int = None,
        maximum_latency_microseconds_7days: int = None,
        p_95latency_microseconds_30days: int = None,
        p_95latency_microseconds_7days: int = None,
        p_99latency_microseconds_7days: int = None,
        parameter_hash: str = None,
        parameter_version: str = None,
        profile: Dict[str, Any] = None,
        profile_status: str = None,
        profile_task_id: str = None,
        profile_version: int = None,
        rows_examined_30days: int = None,
        rows_examined_7days: int = None,
        sqldigest: str = None,
        sqltype: str = None,
        source_complete_through: str = None,
        source_snapshot_id: str = None,
        table_names: List[str] = None,
        tags: List[str] = None,
        template_id: str = None,
        template_sql: str = None,
        template_sqlfull_bytes: int = None,
        template_sqlsha256: str = None,
        template_sqlstored_bytes: int = None,
        template_sqltruncated: bool = None,
        throttle_rule_references: List[Dict[str, Any]] = None,
        updated_generation: int = None,
        usage_window_end: str = None,
        usage_window_start: str = None,
        window_metrics: main_models.DescribeSQLCatalogTemplatesResponseBodyTrendTemplatesWindowMetrics = None,
    ):
        # The reserved 30-day total affected rows field. The current implementation may not return this field.
        self.affected_rows_30days = affected_rows_30days
        # The total number of affected rows in the current 7-day window.
        self.affected_rows_7days = affected_rows_7days
        # The references to associated alert rules. The absence of this field or an empty list only indicates that no associated items are returned in this request.
        self.alert_rule_references = alert_rule_references
        # The reserved list of template anomaly flags. The absence of this list does not prove that there are no anomalies.
        self.anomaly_flags = anomaly_flags
        # The reserved 30-day average latency of executed SQL statements in microseconds. The current implementation may not return this field.
        self.average_latency_microseconds_30days = average_latency_microseconds_30days
        # The average latency of executed SQL statements in microseconds for the current 7-calendar-day window. This field can be null if no latency samples are available.
        self.average_latency_microseconds_7days = average_latency_microseconds_7days
        # Indicates whether catalog metadata is available for the window statistics item. A value of false does not negate the window execution metrics for this item.
        self.catalog_available = catalog_available
        # The fact coverage mode identifier, which is used to interpret the current data coverage. This does not equate to end-to-end integrity certification.
        self.coverage_mode = coverage_mode
        # The earliest time actually covered by the current facts. You cannot fill the previously uncovered time with zeros.
        self.coverage_start = coverage_start
        # Indicates whether the template belongs to the top set maintained by the current service. This is not a ranking of all templates in the instance.
        self.current_top = current_top
        # The primary database name. The request uses equality filtering. If the returned value is empty, you cannot substitute it with another database.
        self.database_name = database_name
        # The reserved 30-day error count field. The current implementation may not return this field.
        self.error_count_30days = error_count_30days
        # The number of failed SQL executions within the current 7-day fact window.
        self.error_count_7days = error_count_7days
        # The reserved 30-day error rate field. The current implementation may not return this field.
        self.error_rate_30days = error_rate_30days
        # The decimal string ratio of the error count to the count of executed SQL statements, not a percentage. Multiply by 100 to display as a percentage.
        self.error_rate_7days = error_rate_7days
        # The reserved 30-day count of executed SQL statements. The current standard catalog relies on the 7-day field and does not treat missing values as zero.
        self.execution_count_30days = execution_count_30days
        # The number of SQL executions within the current 7-day fact window. For actual coverage, see UsageWindowStart, UsageWindowEnd, CoverageStart, and FactsAsOf.
        self.execution_count_7days = execution_count_7days
        # The reserved cumulative count of executed SQL statements. The current standard catalog does not guarantee the return of cumulative values.
        self.execution_count_total = execution_count_total
        # The statistical cutoff time for the current template facts in ISO 8601 format. The absence of this field indicates that the statistical watermark is unknown.
        self.facts_as_of = facts_as_of
        # The time when the catalog first observed this template in ISO 8601 format. This is not guaranteed to be the historical first execution time.
        self.first_seen_at = first_seen_at
        # The time when the catalog last observed this template in ISO 8601 format.
        self.last_seen_at = last_seen_at
        # The number of samples used for latency statistics in the current 7-day window. This does not necessarily equal the total number of executions.
        self.latency_sample_count_7days = latency_sample_count_7days
        # The user-confirmed or revised profile object. Pass an empty object to clear the manual profile. Dynamic members may be JSON strings, and consumers must process them according to their value types.
        self.manual_profile = manual_profile
        # The reserved 30-day maximum latency of executed SQL statements in microseconds. The current implementation may not return this field.
        self.maximum_latency_microseconds_30days = maximum_latency_microseconds_30days
        # The maximum latency of executed SQL statements in microseconds for the current 7-calendar-day window.
        self.maximum_latency_microseconds_7days = maximum_latency_microseconds_7days
        # The reserved 30-day P95 latency field in microseconds. The current implementation may not return this field.
        self.p_95latency_microseconds_30days = p_95latency_microseconds_30days
        # The reserved 7-day P95 latency field in microseconds. This field is empty when there is no valid percentile and is not replaced by the average or maximum value.
        self.p_95latency_microseconds_7days = p_95latency_microseconds_7days
        # The reserved 7-day P99 latency field in microseconds. This field is empty when there is no valid percentile.
        self.p_99latency_microseconds_7days = p_99latency_microseconds_7days
        # The reserved parameter profile digest field. The current implementation may not return this field.
        self.parameter_hash = parameter_hash
        # The reserved parameter profile version field. The current implementation may not return this field.
        self.parameter_version = parameter_version
        # The AI-generated profile object. This field can be empty when no profile is available. The object members have a dynamic structure and must not be treated as verified business or execution plan facts.
        self.profile = profile
        # The profile status, such as NONE, PENDING, PROCESSING, READY, or FAILED. NONE indicates that no profile is available. READY does not mean that the SQL statement is optimized.
        self.profile_status = profile_status
        # The identifier of the currently visible profile task. This field may be empty and does not equate to the instance switch task ID.
        self.profile_task_id = profile_task_id
        # The current version of the profile and user edits. During modifications, use the recently read version as ExpectedProfileVersion.
        self.profile_version = profile_version
        # The reserved 30-day total rows examined field. The current implementation may not return this field.
        self.rows_examined_30days = rows_examined_30days
        # The total number of rows examined in the current 7-day window. This is not the average number of rows examined.
        self.rows_examined_7days = rows_examined_7days
        # The available native SQL digest. This field may be empty. You must not reverse-engineer this value from the TemplateId.
        self.sqldigest = sqldigest
        # The SQL type, such as SELECT. In the standard catalog mode, this is used for equality filtering. The window mode does not accept this filter condition.
        self.sqltype = sqltype
        # The source watermark for the current template facts in ISO 8601 format. The absence of this field indicates that the watermark is unknown.
        self.source_complete_through = source_complete_through
        # The source snapshot identifier corresponding to the template facts.
        self.source_snapshot_id = source_snapshot_id
        # The list of table names referenced by historical SQL statements. This does not prove that the tables currently exist, nor is it a complete list of tables in the instance.
        self.table_names = table_names
        # The list of user tags. This field must be provided during modifications. A maximum of 20 tags are allowed. Each tag must be 1 to 64 UTF-8 bytes after leading and trailing whitespaces are removed. Pass an empty array to clear the tags.
        self.tags = tags
        # The SQL template identifier, in the format of t2_ followed by 64 lowercase hexadecimal characters. It is obtained from the template list of the current instance.
        self.template_id = template_id
        # The parameterized SQL template text. This is returned only when IncludeSQL is explicitly enabled in an allowed request mode. This field may contain business-sensitive information.
        self.template_sql = template_sql
        # The reserved full template text UTF-8 byte array field. The current implementation may not return this field.
        self.template_sqlfull_bytes = template_sqlfull_bytes
        # The reserved template text digest field. The current implementation may not return this field. The client must not fabricate this value.
        self.template_sqlsha256 = template_sqlsha256
        # The reserved stored template text UTF-8 byte array field. The current implementation may not return this field.
        self.template_sqlstored_bytes = template_sqlstored_bytes
        # The reserved template text truncation flag. The absence of this field does not equate to false.
        self.template_sqltruncated = template_sqltruncated
        # The references to associated SQL throttling rules. The dynamic object is not an authorization or parameter for creating throttling rules.
        self.throttle_rule_references = throttle_rule_references
        # The reserved template update version field. The current implementation may not return this field. You cannot infer that the template is not updated based on the absence of this field.
        self.updated_generation = updated_generation
        # The end time of the template statistics fact window in ISO 8601 format. This end time is exclusive.
        self.usage_window_end = usage_window_end
        # The start time of the template statistics fact window in ISO 8601 format.
        self.usage_window_start = usage_window_start
        # The metrics for the user-specified query time window. Interpret these metrics separately from the 7-day catalog fact fields.
        self.window_metrics = window_metrics

    def validate(self):
        if self.window_metrics:
            self.window_metrics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.affected_rows_30days is not None:
            result['AffectedRows30Days'] = self.affected_rows_30days

        if self.affected_rows_7days is not None:
            result['AffectedRows7Days'] = self.affected_rows_7days

        if self.alert_rule_references is not None:
            result['AlertRuleReferences'] = self.alert_rule_references

        if self.anomaly_flags is not None:
            result['AnomalyFlags'] = self.anomaly_flags

        if self.average_latency_microseconds_30days is not None:
            result['AverageLatencyMicroseconds30Days'] = self.average_latency_microseconds_30days

        if self.average_latency_microseconds_7days is not None:
            result['AverageLatencyMicroseconds7Days'] = self.average_latency_microseconds_7days

        if self.catalog_available is not None:
            result['CatalogAvailable'] = self.catalog_available

        if self.coverage_mode is not None:
            result['CoverageMode'] = self.coverage_mode

        if self.coverage_start is not None:
            result['CoverageStart'] = self.coverage_start

        if self.current_top is not None:
            result['CurrentTop'] = self.current_top

        if self.database_name is not None:
            result['DatabaseName'] = self.database_name

        if self.error_count_30days is not None:
            result['ErrorCount30Days'] = self.error_count_30days

        if self.error_count_7days is not None:
            result['ErrorCount7Days'] = self.error_count_7days

        if self.error_rate_30days is not None:
            result['ErrorRate30Days'] = self.error_rate_30days

        if self.error_rate_7days is not None:
            result['ErrorRate7Days'] = self.error_rate_7days

        if self.execution_count_30days is not None:
            result['ExecutionCount30Days'] = self.execution_count_30days

        if self.execution_count_7days is not None:
            result['ExecutionCount7Days'] = self.execution_count_7days

        if self.execution_count_total is not None:
            result['ExecutionCountTotal'] = self.execution_count_total

        if self.facts_as_of is not None:
            result['FactsAsOf'] = self.facts_as_of

        if self.first_seen_at is not None:
            result['FirstSeenAt'] = self.first_seen_at

        if self.last_seen_at is not None:
            result['LastSeenAt'] = self.last_seen_at

        if self.latency_sample_count_7days is not None:
            result['LatencySampleCount7Days'] = self.latency_sample_count_7days

        if self.manual_profile is not None:
            result['ManualProfile'] = self.manual_profile

        if self.maximum_latency_microseconds_30days is not None:
            result['MaximumLatencyMicroseconds30Days'] = self.maximum_latency_microseconds_30days

        if self.maximum_latency_microseconds_7days is not None:
            result['MaximumLatencyMicroseconds7Days'] = self.maximum_latency_microseconds_7days

        if self.p_95latency_microseconds_30days is not None:
            result['P95LatencyMicroseconds30Days'] = self.p_95latency_microseconds_30days

        if self.p_95latency_microseconds_7days is not None:
            result['P95LatencyMicroseconds7Days'] = self.p_95latency_microseconds_7days

        if self.p_99latency_microseconds_7days is not None:
            result['P99LatencyMicroseconds7Days'] = self.p_99latency_microseconds_7days

        if self.parameter_hash is not None:
            result['ParameterHash'] = self.parameter_hash

        if self.parameter_version is not None:
            result['ParameterVersion'] = self.parameter_version

        if self.profile is not None:
            result['Profile'] = self.profile

        if self.profile_status is not None:
            result['ProfileStatus'] = self.profile_status

        if self.profile_task_id is not None:
            result['ProfileTaskId'] = self.profile_task_id

        if self.profile_version is not None:
            result['ProfileVersion'] = self.profile_version

        if self.rows_examined_30days is not None:
            result['RowsExamined30Days'] = self.rows_examined_30days

        if self.rows_examined_7days is not None:
            result['RowsExamined7Days'] = self.rows_examined_7days

        if self.sqldigest is not None:
            result['SQLDigest'] = self.sqldigest

        if self.sqltype is not None:
            result['SQLType'] = self.sqltype

        if self.source_complete_through is not None:
            result['SourceCompleteThrough'] = self.source_complete_through

        if self.source_snapshot_id is not None:
            result['SourceSnapshotId'] = self.source_snapshot_id

        if self.table_names is not None:
            result['TableNames'] = self.table_names

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.template_sql is not None:
            result['TemplateSQL'] = self.template_sql

        if self.template_sqlfull_bytes is not None:
            result['TemplateSQLFullBytes'] = self.template_sqlfull_bytes

        if self.template_sqlsha256 is not None:
            result['TemplateSQLSHA256'] = self.template_sqlsha256

        if self.template_sqlstored_bytes is not None:
            result['TemplateSQLStoredBytes'] = self.template_sqlstored_bytes

        if self.template_sqltruncated is not None:
            result['TemplateSQLTruncated'] = self.template_sqltruncated

        if self.throttle_rule_references is not None:
            result['ThrottleRuleReferences'] = self.throttle_rule_references

        if self.updated_generation is not None:
            result['UpdatedGeneration'] = self.updated_generation

        if self.usage_window_end is not None:
            result['UsageWindowEnd'] = self.usage_window_end

        if self.usage_window_start is not None:
            result['UsageWindowStart'] = self.usage_window_start

        if self.window_metrics is not None:
            result['WindowMetrics'] = self.window_metrics.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AffectedRows30Days') is not None:
            self.affected_rows_30days = m.get('AffectedRows30Days')

        if m.get('AffectedRows7Days') is not None:
            self.affected_rows_7days = m.get('AffectedRows7Days')

        if m.get('AlertRuleReferences') is not None:
            self.alert_rule_references = m.get('AlertRuleReferences')

        if m.get('AnomalyFlags') is not None:
            self.anomaly_flags = m.get('AnomalyFlags')

        if m.get('AverageLatencyMicroseconds30Days') is not None:
            self.average_latency_microseconds_30days = m.get('AverageLatencyMicroseconds30Days')

        if m.get('AverageLatencyMicroseconds7Days') is not None:
            self.average_latency_microseconds_7days = m.get('AverageLatencyMicroseconds7Days')

        if m.get('CatalogAvailable') is not None:
            self.catalog_available = m.get('CatalogAvailable')

        if m.get('CoverageMode') is not None:
            self.coverage_mode = m.get('CoverageMode')

        if m.get('CoverageStart') is not None:
            self.coverage_start = m.get('CoverageStart')

        if m.get('CurrentTop') is not None:
            self.current_top = m.get('CurrentTop')

        if m.get('DatabaseName') is not None:
            self.database_name = m.get('DatabaseName')

        if m.get('ErrorCount30Days') is not None:
            self.error_count_30days = m.get('ErrorCount30Days')

        if m.get('ErrorCount7Days') is not None:
            self.error_count_7days = m.get('ErrorCount7Days')

        if m.get('ErrorRate30Days') is not None:
            self.error_rate_30days = m.get('ErrorRate30Days')

        if m.get('ErrorRate7Days') is not None:
            self.error_rate_7days = m.get('ErrorRate7Days')

        if m.get('ExecutionCount30Days') is not None:
            self.execution_count_30days = m.get('ExecutionCount30Days')

        if m.get('ExecutionCount7Days') is not None:
            self.execution_count_7days = m.get('ExecutionCount7Days')

        if m.get('ExecutionCountTotal') is not None:
            self.execution_count_total = m.get('ExecutionCountTotal')

        if m.get('FactsAsOf') is not None:
            self.facts_as_of = m.get('FactsAsOf')

        if m.get('FirstSeenAt') is not None:
            self.first_seen_at = m.get('FirstSeenAt')

        if m.get('LastSeenAt') is not None:
            self.last_seen_at = m.get('LastSeenAt')

        if m.get('LatencySampleCount7Days') is not None:
            self.latency_sample_count_7days = m.get('LatencySampleCount7Days')

        if m.get('ManualProfile') is not None:
            self.manual_profile = m.get('ManualProfile')

        if m.get('MaximumLatencyMicroseconds30Days') is not None:
            self.maximum_latency_microseconds_30days = m.get('MaximumLatencyMicroseconds30Days')

        if m.get('MaximumLatencyMicroseconds7Days') is not None:
            self.maximum_latency_microseconds_7days = m.get('MaximumLatencyMicroseconds7Days')

        if m.get('P95LatencyMicroseconds30Days') is not None:
            self.p_95latency_microseconds_30days = m.get('P95LatencyMicroseconds30Days')

        if m.get('P95LatencyMicroseconds7Days') is not None:
            self.p_95latency_microseconds_7days = m.get('P95LatencyMicroseconds7Days')

        if m.get('P99LatencyMicroseconds7Days') is not None:
            self.p_99latency_microseconds_7days = m.get('P99LatencyMicroseconds7Days')

        if m.get('ParameterHash') is not None:
            self.parameter_hash = m.get('ParameterHash')

        if m.get('ParameterVersion') is not None:
            self.parameter_version = m.get('ParameterVersion')

        if m.get('Profile') is not None:
            self.profile = m.get('Profile')

        if m.get('ProfileStatus') is not None:
            self.profile_status = m.get('ProfileStatus')

        if m.get('ProfileTaskId') is not None:
            self.profile_task_id = m.get('ProfileTaskId')

        if m.get('ProfileVersion') is not None:
            self.profile_version = m.get('ProfileVersion')

        if m.get('RowsExamined30Days') is not None:
            self.rows_examined_30days = m.get('RowsExamined30Days')

        if m.get('RowsExamined7Days') is not None:
            self.rows_examined_7days = m.get('RowsExamined7Days')

        if m.get('SQLDigest') is not None:
            self.sqldigest = m.get('SQLDigest')

        if m.get('SQLType') is not None:
            self.sqltype = m.get('SQLType')

        if m.get('SourceCompleteThrough') is not None:
            self.source_complete_through = m.get('SourceCompleteThrough')

        if m.get('SourceSnapshotId') is not None:
            self.source_snapshot_id = m.get('SourceSnapshotId')

        if m.get('TableNames') is not None:
            self.table_names = m.get('TableNames')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateSQL') is not None:
            self.template_sql = m.get('TemplateSQL')

        if m.get('TemplateSQLFullBytes') is not None:
            self.template_sqlfull_bytes = m.get('TemplateSQLFullBytes')

        if m.get('TemplateSQLSHA256') is not None:
            self.template_sqlsha256 = m.get('TemplateSQLSHA256')

        if m.get('TemplateSQLStoredBytes') is not None:
            self.template_sqlstored_bytes = m.get('TemplateSQLStoredBytes')

        if m.get('TemplateSQLTruncated') is not None:
            self.template_sqltruncated = m.get('TemplateSQLTruncated')

        if m.get('ThrottleRuleReferences') is not None:
            self.throttle_rule_references = m.get('ThrottleRuleReferences')

        if m.get('UpdatedGeneration') is not None:
            self.updated_generation = m.get('UpdatedGeneration')

        if m.get('UsageWindowEnd') is not None:
            self.usage_window_end = m.get('UsageWindowEnd')

        if m.get('UsageWindowStart') is not None:
            self.usage_window_start = m.get('UsageWindowStart')

        if m.get('WindowMetrics') is not None:
            temp_model = main_models.DescribeSQLCatalogTemplatesResponseBodyTrendTemplatesWindowMetrics()
            self.window_metrics = temp_model.from_map(m.get('WindowMetrics'))

        return self

class DescribeSQLCatalogTemplatesResponseBodyTrendTemplatesWindowMetrics(DaraModel):
    def __init__(
        self,
        average_latency_microseconds: float = None,
        error_count: int = None,
        execution_count: int = None,
        maximum_latency_microseconds: int = None,
        rows_examined: int = None,
    ):
        # The average latency of executed SQL statements in microseconds for the specified window. The value can be a decimal.
        self.average_latency_microseconds = average_latency_microseconds
        # The number of failed executions in the specified window.
        self.error_count = error_count
        # The number of executions in the current time bucket or specified window.
        self.execution_count = execution_count
        # The maximum latency of executed SQL statements in microseconds for the specified window.
        self.maximum_latency_microseconds = maximum_latency_microseconds
        # The total number of rows examined in the specified window. This is not an average value.
        self.rows_examined = rows_examined

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.average_latency_microseconds is not None:
            result['AverageLatencyMicroseconds'] = self.average_latency_microseconds

        if self.error_count is not None:
            result['ErrorCount'] = self.error_count

        if self.execution_count is not None:
            result['ExecutionCount'] = self.execution_count

        if self.maximum_latency_microseconds is not None:
            result['MaximumLatencyMicroseconds'] = self.maximum_latency_microseconds

        if self.rows_examined is not None:
            result['RowsExamined'] = self.rows_examined

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AverageLatencyMicroseconds') is not None:
            self.average_latency_microseconds = m.get('AverageLatencyMicroseconds')

        if m.get('ErrorCount') is not None:
            self.error_count = m.get('ErrorCount')

        if m.get('ExecutionCount') is not None:
            self.execution_count = m.get('ExecutionCount')

        if m.get('MaximumLatencyMicroseconds') is not None:
            self.maximum_latency_microseconds = m.get('MaximumLatencyMicroseconds')

        if m.get('RowsExamined') is not None:
            self.rows_examined = m.get('RowsExamined')

        return self

class DescribeSQLCatalogTemplatesResponseBodyTrendPoints(DaraModel):
    def __init__(
        self,
        bucket_start: str = None,
        execution_count: int = None,
        template_id: str = None,
    ):
        # The start time of the current time bucket in ISO 8601 format.
        self.bucket_start = bucket_start
        # The number of executions in the current time bucket or specified window.
        self.execution_count = execution_count
        # The SQL template identifier, in the format of t2_ followed by 64 lowercase hexadecimal characters. It is obtained from the template list of the current instance.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_start is not None:
            result['BucketStart'] = self.bucket_start

        if self.execution_count is not None:
            result['ExecutionCount'] = self.execution_count

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketStart') is not None:
            self.bucket_start = m.get('BucketStart')

        if m.get('ExecutionCount') is not None:
            self.execution_count = m.get('ExecutionCount')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

class DescribeSQLCatalogTemplatesResponseBodyTemplates(DaraModel):
    def __init__(
        self,
        affected_rows_30days: int = None,
        affected_rows_7days: int = None,
        alert_rule_references: List[Dict[str, Any]] = None,
        anomaly_flags: List[str] = None,
        average_latency_microseconds_30days: int = None,
        average_latency_microseconds_7days: int = None,
        catalog_available: bool = None,
        coverage_mode: str = None,
        coverage_start: str = None,
        current_top: bool = None,
        database_name: str = None,
        error_count_30days: int = None,
        error_count_7days: int = None,
        error_rate_30days: str = None,
        error_rate_7days: str = None,
        execution_count_30days: int = None,
        execution_count_7days: int = None,
        execution_count_total: int = None,
        facts_as_of: str = None,
        first_seen_at: str = None,
        last_seen_at: str = None,
        latency_sample_count_7days: int = None,
        manual_profile: Dict[str, Any] = None,
        maximum_latency_microseconds_30days: int = None,
        maximum_latency_microseconds_7days: int = None,
        p_95latency_microseconds_30days: int = None,
        p_95latency_microseconds_7days: int = None,
        p_99latency_microseconds_7days: int = None,
        parameter_hash: str = None,
        parameter_version: str = None,
        profile: Dict[str, Any] = None,
        profile_status: str = None,
        profile_task_id: str = None,
        profile_version: int = None,
        rows_examined_30days: int = None,
        rows_examined_7days: int = None,
        sqldigest: str = None,
        sqltype: str = None,
        source_complete_through: str = None,
        source_snapshot_id: str = None,
        table_list: str = None,
        table_names: List[str] = None,
        tags: List[str] = None,
        template_id: str = None,
        template_sql: str = None,
        template_sqlfull_bytes: int = None,
        template_sqlsha256: str = None,
        template_sqlstored_bytes: int = None,
        template_sqltruncated: bool = None,
        throttle_rule_references: List[Dict[str, Any]] = None,
        updated_generation: int = None,
        usage_window_end: str = None,
        usage_window_start: str = None,
        window_metrics: main_models.DescribeSQLCatalogTemplatesResponseBodyTemplatesWindowMetrics = None,
    ):
        # The reserved 30-day total affected rows field. The current implementation may not return this field.
        self.affected_rows_30days = affected_rows_30days
        # The total number of affected rows in the current 7-day window.
        self.affected_rows_7days = affected_rows_7days
        # The references to associated alert rules. The absence of this field or an empty list only indicates that no associated items are returned in this request.
        self.alert_rule_references = alert_rule_references
        # The reserved list of template anomaly flags. The absence of this list does not prove that there are no anomalies.
        self.anomaly_flags = anomaly_flags
        # The reserved 30-day average execution duration field in microseconds. The current implementation may not return this field.
        self.average_latency_microseconds_30days = average_latency_microseconds_30days
        # The average execution duration in the current 7-day window in microseconds. This field can be empty when there are no duration samples.
        self.average_latency_microseconds_7days = average_latency_microseconds_7days
        # Indicates whether catalog metadata is available for the window statistics item. A value of false does not negate the window execution metrics for this item.
        self.catalog_available = catalog_available
        # The fact coverage mode identifier, which is used to interpret the current data coverage. This does not equate to end-to-end integrity certification.
        self.coverage_mode = coverage_mode
        # The earliest time actually covered by the current facts. You cannot fill the previously uncovered time with zeros.
        self.coverage_start = coverage_start
        # Indicates whether the template belongs to the top set maintained by the current service. This is not a ranking of all templates in the instance.
        self.current_top = current_top
        # The primary database name. The request uses equality filtering. If the returned value is empty, you cannot substitute it with another database.
        self.database_name = database_name
        # The reserved 30-day error count field. The current implementation may not return this field.
        self.error_count_30days = error_count_30days
        # The number of failed SQL executions within the current 7-day fact window.
        self.error_count_7days = error_count_7days
        # The reserved 30-day error rate field. The current implementation may not return this field.
        self.error_rate_30days = error_rate_30days
        # The decimal string ratio of the error count to the execution count. This is not a percentage. Multiply by 100 to display it as a percentage.
        self.error_rate_7days = error_rate_7days
        # The reserved 30-day execution count field. The current standard catalog relies on the 7-day field and does not treat the absence of this field as 0.
        self.execution_count_30days = execution_count_30days
        # The number of SQL executions within the current 7-day fact window. For actual coverage, see UsageWindowStart, UsageWindowEnd, CoverageStart, and FactsAsOf.
        self.execution_count_7days = execution_count_7days
        # The reserved cumulative execution count field. The current standard catalog does not guarantee the return of cumulative values.
        self.execution_count_total = execution_count_total
        # The statistical cutoff time for the current template facts in ISO 8601 format. The absence of this field indicates that the statistical watermark is unknown.
        self.facts_as_of = facts_as_of
        # The time when the catalog first observed this template in ISO 8601 format. This is not guaranteed to be the historical first execution time.
        self.first_seen_at = first_seen_at
        # The time when the catalog last observed this template in ISO 8601 format.
        self.last_seen_at = last_seen_at
        # The number of samples used for latency statistics in the current 7-day window. This does not necessarily equal the total number of executions.
        self.latency_sample_count_7days = latency_sample_count_7days
        # The user-confirmed or revised profile object. Pass an empty object to clear the manual profile. Dynamic members may be JSON strings, and consumers must process them according to their value types.
        self.manual_profile = manual_profile
        # The reserved 30-day maximum execution duration field in microseconds. The current implementation may not return this field.
        self.maximum_latency_microseconds_30days = maximum_latency_microseconds_30days
        # The maximum execution duration in the current 7-day window in microseconds.
        self.maximum_latency_microseconds_7days = maximum_latency_microseconds_7days
        # The reserved 30-day P95 latency field in microseconds. The current implementation may not return this field.
        self.p_95latency_microseconds_30days = p_95latency_microseconds_30days
        # The reserved 7-day P95 latency field in microseconds. This field is empty when there is no valid percentile and is not replaced by the average or maximum value.
        self.p_95latency_microseconds_7days = p_95latency_microseconds_7days
        # The reserved 7-day P99 latency field in microseconds. This field is empty when there is no valid percentile.
        self.p_99latency_microseconds_7days = p_99latency_microseconds_7days
        # The reserved parameter profile digest field. The current implementation may not return this field.
        self.parameter_hash = parameter_hash
        # The reserved parameter profile version field. The current implementation may not return this field.
        self.parameter_version = parameter_version
        # The AI-generated profile object. This field can be empty when no profile is available. The object members have a dynamic structure and must not be treated as verified business or execution plan facts.
        self.profile = profile
        # The profile status, such as NONE, PENDING, PROCESSING, READY, or FAILED. NONE indicates that no profile is available. READY does not mean that the SQL statement is optimized.
        self.profile_status = profile_status
        # The identifier of the currently visible profile task. This field may be empty and does not equate to the instance switch task ID.
        self.profile_task_id = profile_task_id
        # The current version of the profile and user edits. During modifications, use the recently read version as ExpectedProfileVersion.
        self.profile_version = profile_version
        # The reserved 30-day total rows examined field. The current implementation may not return this field.
        self.rows_examined_30days = rows_examined_30days
        # The total number of rows examined in the current 7-day window. This is not the average number of rows examined.
        self.rows_examined_7days = rows_examined_7days
        # The available native SQL digest. This field may be empty. You must not reverse-engineer this value from the TemplateId.
        self.sqldigest = sqldigest
        # The SQL type, such as SELECT. In the standard catalog mode, this is used for equality filtering. The window mode does not accept this filter condition.
        self.sqltype = sqltype
        # The source watermark for the current template facts in ISO 8601 format. The absence of this field indicates that the watermark is unknown.
        self.source_complete_through = source_complete_through
        # The source snapshot identifier corresponding to the template facts.
        self.source_snapshot_id = source_snapshot_id
        # The native table name text. The original value from the data lake is retained. Completeness is not guaranteed, and the value is not split by commas.
        self.table_list = table_list
        # The list of table names referenced by historical SQL statements. This does not prove that the tables currently exist, nor is it a complete list of tables in the instance.
        self.table_names = table_names
        # The list of user tags. This field must be provided during modifications. A maximum of 20 tags are allowed. Each tag must be 1 to 64 UTF-8 bytes after leading and trailing whitespaces are removed. Pass an empty array to clear the tags.
        self.tags = tags
        # The SQL template identifier, in the format of t2_ followed by 64 lowercase hexadecimal characters. It is obtained from the template list of the current instance.
        self.template_id = template_id
        # The parameterized SQL template text. This is returned only when IncludeSQL is explicitly enabled in an allowed request mode. This field may contain business-sensitive information.
        self.template_sql = template_sql
        # The reserved full template text UTF-8 byte array field. The current implementation may not return this field.
        self.template_sqlfull_bytes = template_sqlfull_bytes
        # The reserved template text digest field. The current implementation may not return this field. The client must not fabricate this value.
        self.template_sqlsha256 = template_sqlsha256
        # The reserved stored template text UTF-8 byte array field. The current implementation may not return this field.
        self.template_sqlstored_bytes = template_sqlstored_bytes
        # The reserved template text truncation flag. The absence of this field does not equate to false.
        self.template_sqltruncated = template_sqltruncated
        # The references to associated SQL throttling rules. The dynamic object is not an authorization or parameter for creating throttling rules.
        self.throttle_rule_references = throttle_rule_references
        # The reserved template update version field. The current implementation may not return this field. You cannot infer that the template is not updated based on the absence of this field.
        self.updated_generation = updated_generation
        # The end time of the template statistics fact window in ISO 8601 format. This end time is exclusive.
        self.usage_window_end = usage_window_end
        # The start time of the template statistics fact window in ISO 8601 format.
        self.usage_window_start = usage_window_start
        # The metrics for the user-specified query time window. Interpret these metrics separately from the 7-day catalog fact fields.
        self.window_metrics = window_metrics

    def validate(self):
        if self.window_metrics:
            self.window_metrics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.affected_rows_30days is not None:
            result['AffectedRows30Days'] = self.affected_rows_30days

        if self.affected_rows_7days is not None:
            result['AffectedRows7Days'] = self.affected_rows_7days

        if self.alert_rule_references is not None:
            result['AlertRuleReferences'] = self.alert_rule_references

        if self.anomaly_flags is not None:
            result['AnomalyFlags'] = self.anomaly_flags

        if self.average_latency_microseconds_30days is not None:
            result['AverageLatencyMicroseconds30Days'] = self.average_latency_microseconds_30days

        if self.average_latency_microseconds_7days is not None:
            result['AverageLatencyMicroseconds7Days'] = self.average_latency_microseconds_7days

        if self.catalog_available is not None:
            result['CatalogAvailable'] = self.catalog_available

        if self.coverage_mode is not None:
            result['CoverageMode'] = self.coverage_mode

        if self.coverage_start is not None:
            result['CoverageStart'] = self.coverage_start

        if self.current_top is not None:
            result['CurrentTop'] = self.current_top

        if self.database_name is not None:
            result['DatabaseName'] = self.database_name

        if self.error_count_30days is not None:
            result['ErrorCount30Days'] = self.error_count_30days

        if self.error_count_7days is not None:
            result['ErrorCount7Days'] = self.error_count_7days

        if self.error_rate_30days is not None:
            result['ErrorRate30Days'] = self.error_rate_30days

        if self.error_rate_7days is not None:
            result['ErrorRate7Days'] = self.error_rate_7days

        if self.execution_count_30days is not None:
            result['ExecutionCount30Days'] = self.execution_count_30days

        if self.execution_count_7days is not None:
            result['ExecutionCount7Days'] = self.execution_count_7days

        if self.execution_count_total is not None:
            result['ExecutionCountTotal'] = self.execution_count_total

        if self.facts_as_of is not None:
            result['FactsAsOf'] = self.facts_as_of

        if self.first_seen_at is not None:
            result['FirstSeenAt'] = self.first_seen_at

        if self.last_seen_at is not None:
            result['LastSeenAt'] = self.last_seen_at

        if self.latency_sample_count_7days is not None:
            result['LatencySampleCount7Days'] = self.latency_sample_count_7days

        if self.manual_profile is not None:
            result['ManualProfile'] = self.manual_profile

        if self.maximum_latency_microseconds_30days is not None:
            result['MaximumLatencyMicroseconds30Days'] = self.maximum_latency_microseconds_30days

        if self.maximum_latency_microseconds_7days is not None:
            result['MaximumLatencyMicroseconds7Days'] = self.maximum_latency_microseconds_7days

        if self.p_95latency_microseconds_30days is not None:
            result['P95LatencyMicroseconds30Days'] = self.p_95latency_microseconds_30days

        if self.p_95latency_microseconds_7days is not None:
            result['P95LatencyMicroseconds7Days'] = self.p_95latency_microseconds_7days

        if self.p_99latency_microseconds_7days is not None:
            result['P99LatencyMicroseconds7Days'] = self.p_99latency_microseconds_7days

        if self.parameter_hash is not None:
            result['ParameterHash'] = self.parameter_hash

        if self.parameter_version is not None:
            result['ParameterVersion'] = self.parameter_version

        if self.profile is not None:
            result['Profile'] = self.profile

        if self.profile_status is not None:
            result['ProfileStatus'] = self.profile_status

        if self.profile_task_id is not None:
            result['ProfileTaskId'] = self.profile_task_id

        if self.profile_version is not None:
            result['ProfileVersion'] = self.profile_version

        if self.rows_examined_30days is not None:
            result['RowsExamined30Days'] = self.rows_examined_30days

        if self.rows_examined_7days is not None:
            result['RowsExamined7Days'] = self.rows_examined_7days

        if self.sqldigest is not None:
            result['SQLDigest'] = self.sqldigest

        if self.sqltype is not None:
            result['SQLType'] = self.sqltype

        if self.source_complete_through is not None:
            result['SourceCompleteThrough'] = self.source_complete_through

        if self.source_snapshot_id is not None:
            result['SourceSnapshotId'] = self.source_snapshot_id

        if self.table_list is not None:
            result['TableList'] = self.table_list

        if self.table_names is not None:
            result['TableNames'] = self.table_names

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.template_sql is not None:
            result['TemplateSQL'] = self.template_sql

        if self.template_sqlfull_bytes is not None:
            result['TemplateSQLFullBytes'] = self.template_sqlfull_bytes

        if self.template_sqlsha256 is not None:
            result['TemplateSQLSHA256'] = self.template_sqlsha256

        if self.template_sqlstored_bytes is not None:
            result['TemplateSQLStoredBytes'] = self.template_sqlstored_bytes

        if self.template_sqltruncated is not None:
            result['TemplateSQLTruncated'] = self.template_sqltruncated

        if self.throttle_rule_references is not None:
            result['ThrottleRuleReferences'] = self.throttle_rule_references

        if self.updated_generation is not None:
            result['UpdatedGeneration'] = self.updated_generation

        if self.usage_window_end is not None:
            result['UsageWindowEnd'] = self.usage_window_end

        if self.usage_window_start is not None:
            result['UsageWindowStart'] = self.usage_window_start

        if self.window_metrics is not None:
            result['WindowMetrics'] = self.window_metrics.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AffectedRows30Days') is not None:
            self.affected_rows_30days = m.get('AffectedRows30Days')

        if m.get('AffectedRows7Days') is not None:
            self.affected_rows_7days = m.get('AffectedRows7Days')

        if m.get('AlertRuleReferences') is not None:
            self.alert_rule_references = m.get('AlertRuleReferences')

        if m.get('AnomalyFlags') is not None:
            self.anomaly_flags = m.get('AnomalyFlags')

        if m.get('AverageLatencyMicroseconds30Days') is not None:
            self.average_latency_microseconds_30days = m.get('AverageLatencyMicroseconds30Days')

        if m.get('AverageLatencyMicroseconds7Days') is not None:
            self.average_latency_microseconds_7days = m.get('AverageLatencyMicroseconds7Days')

        if m.get('CatalogAvailable') is not None:
            self.catalog_available = m.get('CatalogAvailable')

        if m.get('CoverageMode') is not None:
            self.coverage_mode = m.get('CoverageMode')

        if m.get('CoverageStart') is not None:
            self.coverage_start = m.get('CoverageStart')

        if m.get('CurrentTop') is not None:
            self.current_top = m.get('CurrentTop')

        if m.get('DatabaseName') is not None:
            self.database_name = m.get('DatabaseName')

        if m.get('ErrorCount30Days') is not None:
            self.error_count_30days = m.get('ErrorCount30Days')

        if m.get('ErrorCount7Days') is not None:
            self.error_count_7days = m.get('ErrorCount7Days')

        if m.get('ErrorRate30Days') is not None:
            self.error_rate_30days = m.get('ErrorRate30Days')

        if m.get('ErrorRate7Days') is not None:
            self.error_rate_7days = m.get('ErrorRate7Days')

        if m.get('ExecutionCount30Days') is not None:
            self.execution_count_30days = m.get('ExecutionCount30Days')

        if m.get('ExecutionCount7Days') is not None:
            self.execution_count_7days = m.get('ExecutionCount7Days')

        if m.get('ExecutionCountTotal') is not None:
            self.execution_count_total = m.get('ExecutionCountTotal')

        if m.get('FactsAsOf') is not None:
            self.facts_as_of = m.get('FactsAsOf')

        if m.get('FirstSeenAt') is not None:
            self.first_seen_at = m.get('FirstSeenAt')

        if m.get('LastSeenAt') is not None:
            self.last_seen_at = m.get('LastSeenAt')

        if m.get('LatencySampleCount7Days') is not None:
            self.latency_sample_count_7days = m.get('LatencySampleCount7Days')

        if m.get('ManualProfile') is not None:
            self.manual_profile = m.get('ManualProfile')

        if m.get('MaximumLatencyMicroseconds30Days') is not None:
            self.maximum_latency_microseconds_30days = m.get('MaximumLatencyMicroseconds30Days')

        if m.get('MaximumLatencyMicroseconds7Days') is not None:
            self.maximum_latency_microseconds_7days = m.get('MaximumLatencyMicroseconds7Days')

        if m.get('P95LatencyMicroseconds30Days') is not None:
            self.p_95latency_microseconds_30days = m.get('P95LatencyMicroseconds30Days')

        if m.get('P95LatencyMicroseconds7Days') is not None:
            self.p_95latency_microseconds_7days = m.get('P95LatencyMicroseconds7Days')

        if m.get('P99LatencyMicroseconds7Days') is not None:
            self.p_99latency_microseconds_7days = m.get('P99LatencyMicroseconds7Days')

        if m.get('ParameterHash') is not None:
            self.parameter_hash = m.get('ParameterHash')

        if m.get('ParameterVersion') is not None:
            self.parameter_version = m.get('ParameterVersion')

        if m.get('Profile') is not None:
            self.profile = m.get('Profile')

        if m.get('ProfileStatus') is not None:
            self.profile_status = m.get('ProfileStatus')

        if m.get('ProfileTaskId') is not None:
            self.profile_task_id = m.get('ProfileTaskId')

        if m.get('ProfileVersion') is not None:
            self.profile_version = m.get('ProfileVersion')

        if m.get('RowsExamined30Days') is not None:
            self.rows_examined_30days = m.get('RowsExamined30Days')

        if m.get('RowsExamined7Days') is not None:
            self.rows_examined_7days = m.get('RowsExamined7Days')

        if m.get('SQLDigest') is not None:
            self.sqldigest = m.get('SQLDigest')

        if m.get('SQLType') is not None:
            self.sqltype = m.get('SQLType')

        if m.get('SourceCompleteThrough') is not None:
            self.source_complete_through = m.get('SourceCompleteThrough')

        if m.get('SourceSnapshotId') is not None:
            self.source_snapshot_id = m.get('SourceSnapshotId')

        if m.get('TableList') is not None:
            self.table_list = m.get('TableList')

        if m.get('TableNames') is not None:
            self.table_names = m.get('TableNames')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateSQL') is not None:
            self.template_sql = m.get('TemplateSQL')

        if m.get('TemplateSQLFullBytes') is not None:
            self.template_sqlfull_bytes = m.get('TemplateSQLFullBytes')

        if m.get('TemplateSQLSHA256') is not None:
            self.template_sqlsha256 = m.get('TemplateSQLSHA256')

        if m.get('TemplateSQLStoredBytes') is not None:
            self.template_sqlstored_bytes = m.get('TemplateSQLStoredBytes')

        if m.get('TemplateSQLTruncated') is not None:
            self.template_sqltruncated = m.get('TemplateSQLTruncated')

        if m.get('ThrottleRuleReferences') is not None:
            self.throttle_rule_references = m.get('ThrottleRuleReferences')

        if m.get('UpdatedGeneration') is not None:
            self.updated_generation = m.get('UpdatedGeneration')

        if m.get('UsageWindowEnd') is not None:
            self.usage_window_end = m.get('UsageWindowEnd')

        if m.get('UsageWindowStart') is not None:
            self.usage_window_start = m.get('UsageWindowStart')

        if m.get('WindowMetrics') is not None:
            temp_model = main_models.DescribeSQLCatalogTemplatesResponseBodyTemplatesWindowMetrics()
            self.window_metrics = temp_model.from_map(m.get('WindowMetrics'))

        return self

class DescribeSQLCatalogTemplatesResponseBodyTemplatesWindowMetrics(DaraModel):
    def __init__(
        self,
        average_latency_microseconds: float = None,
        error_count: int = None,
        execution_count: int = None,
        maximum_latency_microseconds: int = None,
        rows_examined: int = None,
    ):
        # The average execution duration in the specified window in microseconds. This value can be a decimal.
        self.average_latency_microseconds = average_latency_microseconds
        # The number of failed executions in the specified window.
        self.error_count = error_count
        # The number of executions in the current time bucket or specified window.
        self.execution_count = execution_count
        # The maximum execution duration in the specified window in microseconds.
        self.maximum_latency_microseconds = maximum_latency_microseconds
        # The total number of rows examined in the specified window. This is not an average value.
        self.rows_examined = rows_examined

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.average_latency_microseconds is not None:
            result['AverageLatencyMicroseconds'] = self.average_latency_microseconds

        if self.error_count is not None:
            result['ErrorCount'] = self.error_count

        if self.execution_count is not None:
            result['ExecutionCount'] = self.execution_count

        if self.maximum_latency_microseconds is not None:
            result['MaximumLatencyMicroseconds'] = self.maximum_latency_microseconds

        if self.rows_examined is not None:
            result['RowsExamined'] = self.rows_examined

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AverageLatencyMicroseconds') is not None:
            self.average_latency_microseconds = m.get('AverageLatencyMicroseconds')

        if m.get('ErrorCount') is not None:
            self.error_count = m.get('ErrorCount')

        if m.get('ExecutionCount') is not None:
            self.execution_count = m.get('ExecutionCount')

        if m.get('MaximumLatencyMicroseconds') is not None:
            self.maximum_latency_microseconds = m.get('MaximumLatencyMicroseconds')

        if m.get('RowsExamined') is not None:
            self.rows_examined = m.get('RowsExamined')

        return self

class DescribeSQLCatalogTemplatesResponseBodyDataCompleteness(DaraModel):
    def __init__(
        self,
        complete_through: str = None,
        status: str = None,
    ):
        # The data watermark in ISO 8601 format. The entire window cannot be considered complete if this timestamp is earlier than the request end time.
        self.complete_through = complete_through
        # The current data completeness status. Combine this with CompleteThrough to determine the window coverage. The status itself does not prove end-to-end zero data loss.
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

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompleteThrough') is not None:
            self.complete_through = m.get('CompleteThrough')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

