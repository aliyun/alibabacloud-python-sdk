# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class DescribeSQLCatalogTemplateResponseBody(DaraModel):
    def __init__(
        self,
        generation: int = None,
        latest_source_complete_through: str = None,
        latest_source_snapshot_id: str = None,
        normalizer_version: str = None,
        request_id: str = None,
        template: main_models.DescribeSQLCatalogTemplateResponseBodyTemplate = None,
    ):
        # The published catalog version read in this request, which is used to interpret the version and pagination consistency of template facts.
        self.generation = generation
        # The source commit watermark for the template facts in ISO 8601 format. This is not an end-to-end zero-loss proof from the source to the data lake.
        self.latest_source_complete_through = latest_source_complete_through
        # The source snapshot identifier corresponding to the currently published template facts. This cannot be parsed by the client.
        self.latest_source_snapshot_id = latest_source_snapshot_id
        # The version of the SQL template normalization rules. The template identifier or body may change after an upgrade.
        self.normalizer_version = normalizer_version
        # The ID of the request, which is used for troubleshooting. This is not an asynchronous task ID.
        self.request_id = request_id
        # The details of a single SQL template for the current instance. The fields are subject to the current published version and available facts.
        self.template = template

    def validate(self):
        if self.template:
            self.template.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.generation is not None:
            result['Generation'] = self.generation

        if self.latest_source_complete_through is not None:
            result['LatestSourceCompleteThrough'] = self.latest_source_complete_through

        if self.latest_source_snapshot_id is not None:
            result['LatestSourceSnapshotId'] = self.latest_source_snapshot_id

        if self.normalizer_version is not None:
            result['NormalizerVersion'] = self.normalizer_version

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.template is not None:
            result['Template'] = self.template.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Generation') is not None:
            self.generation = m.get('Generation')

        if m.get('LatestSourceCompleteThrough') is not None:
            self.latest_source_complete_through = m.get('LatestSourceCompleteThrough')

        if m.get('LatestSourceSnapshotId') is not None:
            self.latest_source_snapshot_id = m.get('LatestSourceSnapshotId')

        if m.get('NormalizerVersion') is not None:
            self.normalizer_version = m.get('NormalizerVersion')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Template') is not None:
            temp_model = main_models.DescribeSQLCatalogTemplateResponseBodyTemplate()
            self.template = temp_model.from_map(m.get('Template'))

        return self

class DescribeSQLCatalogTemplateResponseBodyTemplate(DaraModel):
    def __init__(
        self,
        affected_rows_30days: int = None,
        affected_rows_7days: int = None,
        alert_rule_references: List[Dict[str, Any]] = None,
        anomaly_evidence: Dict[str, Any] = None,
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
        representative_sql: str = None,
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
    ):
        # The reserved 30-day total affected rows field. The current implementation may not return this field.
        self.affected_rows_30days = affected_rows_30days
        # The total number of affected rows within the current 7-day window.
        self.affected_rows_7days = affected_rows_7days
        # The references to associated alert rules. A missing value or an empty list only indicates that no associated items are returned in this request.
        self.alert_rule_references = alert_rule_references
        # The anomaly evidence object returned on demand, which may contain sensitive SQL statements. The absence of this object does not prove that no anomalies exist.
        self.anomaly_evidence = anomaly_evidence
        # The reserved list of template anomaly flags. The absence of this list does not prove that no anomalies exist.
        self.anomaly_flags = anomaly_flags
        # The reserved field for the 30-day average time to execute the template, in microseconds. The current implementation may not return this field.
        self.average_latency_microseconds_30days = average_latency_microseconds_30days
        # The average time to execute the template within the current 7-day window, in microseconds. This can be empty when no duration samples are available.
        self.average_latency_microseconds_7days = average_latency_microseconds_7days
        # Indicates whether catalog metadata is available for the window statistics item. A value of false does not negate the window execution metrics for this item.
        self.catalog_available = catalog_available
        # The fact coverage mode identifier, which is used to interpret the current data coverage. This does not equate to end-to-end integrity certification.
        self.coverage_mode = coverage_mode
        # The earliest time actually covered by the current facts. Do not pad previously uncovered time with zeros.
        self.coverage_start = coverage_start
        # Indicates whether the template belongs to the top set maintained by the current service. This is not a ranking of all templates in the entire instance.
        self.current_top = current_top
        # The name of the primary database. The request uses equality filtering. If the returned value is empty, do not substitute it with another database.
        self.database_name = database_name
        # The reserved 30-day error count field. The current implementation may not return this field.
        self.error_count_30days = error_count_30days
        # The number of erroneous SQL executions within the current 7-day fact window.
        self.error_count_7days = error_count_7days
        # The reserved 30-day error rate field. The current implementation may not return this field.
        self.error_rate_30days = error_rate_30days
        # The ratio of the error count to the number of times the database will execute the template, represented as a decimal character string, not a percentage. Multiply by 100 to display as a percentage.
        self.error_rate_7days = error_rate_7days
        # The reserved field for the 30-day count of times the database will execute the template. The current standard catalog relies on the 7-day field and does not treat a missing value as 0.
        self.execution_count_30days = execution_count_30days
        # The number of SQL executions within the current 7-day fact window. For actual coverage, refer to UsageWindowStart, UsageWindowEnd, CoverageStart, and FactsAsOf.
        self.execution_count_7days = execution_count_7days
        # The reserved field for the cumulative count of times the database will execute the template. The current standard catalog does not guarantee the return of cumulative values.
        self.execution_count_total = execution_count_total
        # The statistical cutoff time for the current template facts, in ISO 8601 format. A missing value indicates that the statistical watermark is unknown.
        self.facts_as_of = facts_as_of
        # The time when the catalog first observed this template, in ISO 8601 format. This is not guaranteed to be the historical first execution time.
        self.first_seen_at = first_seen_at
        # The time when the catalog last observed this template, in ISO 8601 format.
        self.last_seen_at = last_seen_at
        # The number of samples involved in latency statistics within the current 7-day window. This does not necessarily equal the total number of executions.
        self.latency_sample_count_7days = latency_sample_count_7days
        # The user-confirmed or revised profile object. Pass an empty object to clear the manual profile. Dynamic members may be JSON strings, and consumers must process them according to their value types.
        self.manual_profile = manual_profile
        # The reserved field for the 30-day maximum time to execute the template, in microseconds. The current implementation may not return this field.
        self.maximum_latency_microseconds_30days = maximum_latency_microseconds_30days
        # The maximum time to execute the template within the current 7-day window, in microseconds.
        self.maximum_latency_microseconds_7days = maximum_latency_microseconds_7days
        # The reserved 30-day P95 latency field, in microseconds. The current implementation may not return this field.
        self.p_95latency_microseconds_30days = p_95latency_microseconds_30days
        # The reserved 7-day P95 latency field, in microseconds. This is empty when no valid percentiles are available, and is not replaced by the average or maximum value.
        self.p_95latency_microseconds_7days = p_95latency_microseconds_7days
        # The reserved 7-day P99 latency field, in microseconds. This is empty when no valid percentiles are available.
        self.p_99latency_microseconds_7days = p_99latency_microseconds_7days
        # The reserved parameter profile digest field. The current implementation may not return this field.
        self.parameter_hash = parameter_hash
        # The reserved parameter profile version field. The current implementation may not return this field.
        self.parameter_version = parameter_version
        # The AI-generated profile object. This can be empty when no profile is available. The object members have a dynamic structure and cannot be treated as verified business or execution plan facts.
        self.profile = profile
        # The profile status, such as NONE, PENDING, PROCESSING, READY, or FAILED. NONE indicates that no profile is available. READY does not mean that the SQL statement has been optimized.
        self.profile_status = profile_status
        # The identifier of the currently visible profiling task. This may be empty and is not equivalent to the instance switch task ID.
        self.profile_task_id = profile_task_id
        # The current version of the profile and user edits. During modifications, use the recently read version as ExpectedProfileVersion.
        self.profile_version = profile_version
        # The representative SQL sample, returned only on demand. A single sample cannot prove that all executions are identical.
        self.representative_sql = representative_sql
        # The reserved 30-day total rows examined field. The current implementation may not return this field.
        self.rows_examined_30days = rows_examined_30days
        # The total number of rows examined within the current 7-day window, not the average number of rows examined.
        self.rows_examined_7days = rows_examined_7days
        # The available native SQL digest, which may be empty. Do not reverse-engineer this value from the TemplateId.
        self.sqldigest = sqldigest
        # The SQL type, such as SELECT. In the standard catalog mode, this is used for equality filtering. The window mode does not accept this filter condition.
        self.sqltype = sqltype
        # The source watermark for the current template facts, in ISO 8601 format. A missing value indicates that the watermark is unknown.
        self.source_complete_through = source_complete_through
        # The source snapshot identifier corresponding to the template facts.
        self.source_snapshot_id = source_snapshot_id
        # The native table name text. The original value on the data lake side is retained. Completeness is not guaranteed, and the value is not split by commas.
        self.table_list = table_list
        # The list of table names referenced by historical SQL statements. This does not prove that the tables currently exist, nor is it a complete list of tables in the instance.
        self.table_names = table_names
        # The list of user tags. This must be provided during modifications. A maximum of 20 tags are allowed. Each tag must be 1 to 64 UTF-8 bytes in length after leading and trailing whitespaces are removed. Pass an empty array to clear the tags.
        self.tags = tags
        # The SQL template identifier, in the format of t2_ followed by 64 lowercase hexadecimal characters. Obtain this value from the template list of the current instance.
        self.template_id = template_id
        # The parameterized SQL template body. This is returned only when IncludeSQL is explicitly enabled in the allowed request mode. It may contain business-sensitive information.
        self.template_sql = template_sql
        # The reserved field for the UTF-8 byte count of the full template body. The current implementation may not return this field.
        self.template_sqlfull_bytes = template_sqlfull_bytes
        # The reserved template body digest field. The current implementation may not return this field. Do not fabricate this value on the client side.
        self.template_sqlsha256 = template_sqlsha256
        # The reserved field for the UTF-8 byte count of the stored template body. The current implementation may not return this field.
        self.template_sqlstored_bytes = template_sqlstored_bytes
        # The reserved truncation flag for the template body. The absence of this field does not equate to false.
        self.template_sqltruncated = template_sqltruncated
        # The references to associated SQL throttling rules. The dynamic object is not an authorization or parameter for creating throttling rules.
        self.throttle_rule_references = throttle_rule_references
        # The reserved template update version field. The current implementation may not return this field. Do not infer that the template has not been updated based on its absence.
        self.updated_generation = updated_generation
        # The end time of the template statistics fact window in ISO 8601 format. This end time is exclusive.
        self.usage_window_end = usage_window_end
        # The start time of the template statistics fact window in ISO 8601 format.
        self.usage_window_start = usage_window_start

    def validate(self):
        pass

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

        if self.anomaly_evidence is not None:
            result['AnomalyEvidence'] = self.anomaly_evidence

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

        if self.representative_sql is not None:
            result['RepresentativeSQL'] = self.representative_sql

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AffectedRows30Days') is not None:
            self.affected_rows_30days = m.get('AffectedRows30Days')

        if m.get('AffectedRows7Days') is not None:
            self.affected_rows_7days = m.get('AffectedRows7Days')

        if m.get('AlertRuleReferences') is not None:
            self.alert_rule_references = m.get('AlertRuleReferences')

        if m.get('AnomalyEvidence') is not None:
            self.anomaly_evidence = m.get('AnomalyEvidence')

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

        if m.get('RepresentativeSQL') is not None:
            self.representative_sql = m.get('RepresentativeSQL')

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

        return self

