# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateInspectionTaskRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        inspection_items: str = None,
        instance_ids: str = None,
        region_id: str = None,
        report_language: str = None,
        report_region_id: str = None,
        report_type: str = None,
        start_time: str = None,
        template_id: str = None,
    ):
        # The end time of the inspection range. Format: YYYY-MM-DDTHH:mm:ssZ (ISO 8601 standard UTC time format). Default value: the last 24 hours.
        self.end_time = end_time
        # The inspection items. Separate multiple items with commas (,). If this parameter is empty or not provided, all inspection items are executed.
        # ### Available inspection items:
        # * instance_info (Instance information)
        # * resource_usage (Resource usage)
        # * connection_session_management (Connection and session management)
        # * performance_metrics (Performance metrics)
        # * slow_query_analysis (Slow query analysis)
        # * error_log_analysis (Error log analysis)
        # * lock_wait_deadlock_analysis (Lock wait and deadlock analysis)
        # * backup_recovery_analysis (Backup and recovery analysis)
        # * high_availability_disaster_recovery_analysis (High availability and disaster recovery inspection)
        # * security_configuration_analysis (Security configuration inspection)
        # * storage_engine_analysis (Storage engine inspection)
        # * schema_object_analysis (Schema and object inspection)
        self.inspection_items = inspection_items
        # The list of associated instance IDs. Separate multiple values with commas (,).
        self.instance_ids = instance_ids
        # The region ID of the OpenAPI request.
        self.region_id = region_id
        # The language of the report. Default value: zh-CN. Valid values: zh-CN, zh-TW, ja-JP, and en-US.
        self.report_language = report_language
        # The region ID to which the report business belongs. This parameter takes effect only when ReportType is set to rds_custom_report. It is not required for standard inspections.
        self.report_region_id = report_region_id
        # The report type. A value of mysql indicates the standard inspection compatibility type. A value of rds_custom_report indicates the extended report type. If this parameter is not specified, the standard inspection pipeline is used.
        self.report_type = report_type
        # The start time of the inspection range. Format: YYYY-MM-DDTHH:mm:ssZ (ISO 8601 standard UTC time format). Default value: the last 24 hours.
        self.start_time = start_time
        # The ID of the inspection template. You can call the ListInspectionConfigs operation with ConfigType set to template to query the templates accessible to the current user. If this parameter is not specified for a standard MySQL inspection, the system default template is used. For other database engines, specify a template that matches the target engine.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.inspection_items is not None:
            result['InspectionItems'] = self.inspection_items

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.report_language is not None:
            result['ReportLanguage'] = self.report_language

        if self.report_region_id is not None:
            result['ReportRegionId'] = self.report_region_id

        if self.report_type is not None:
            result['ReportType'] = self.report_type

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('InspectionItems') is not None:
            self.inspection_items = m.get('InspectionItems')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ReportLanguage') is not None:
            self.report_language = m.get('ReportLanguage')

        if m.get('ReportRegionId') is not None:
            self.report_region_id = m.get('ReportRegionId')

        if m.get('ReportType') is not None:
            self.report_type = m.get('ReportType')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

