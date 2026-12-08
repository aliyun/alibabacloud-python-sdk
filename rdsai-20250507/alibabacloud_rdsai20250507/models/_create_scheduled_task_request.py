# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateScheduledTaskRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        frequency: str = None,
        inspection_items: str = None,
        instance_ids: str = None,
        name: str = None,
        region_id: str = None,
        report_language: str = None,
        report_region_id: str = None,
        report_type: str = None,
        start_time: str = None,
        template_id: str = None,
        time_range: str = None,
    ):
        # The description of the scheduled inspection task.
        self.description = description
        # The inspection frequency. Separate multiple values with commas (,). Default value: DAILY. Valid values:
        # * DAILY: Every day.
        # * Monday: Monday.
        # * Tuesday: Tuesday.
        # * Wednesday: Wednesday.
        # * Thursday: Thursday.
        # * Friday: Friday.
        # * Saturday: Saturday.
        # * Sunday: Sunday.
        # ### Note: DAILY overrides the days of the week. For example, if you specify DAILY,Monday, the backend uses DAILY as the inspection frequency.
        self.frequency = frequency
        # The filter parameter for legacy inspection items. Separate multiple values with commas (,). This parameter takes effect only in the default MySQL template scenario. For custom templates, the inspection is executed based on the template content. If this parameter is not specified or no valid items are provided, the default template is not trimmed.
        self.inspection_items = inspection_items
        # The list of associated instance IDs. Separate multiple instance IDs with commas (,).
        self.instance_ids = instance_ids
        # The name of the scheduled inspection task. The name cannot exceed 64 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The region ID for the API request.
        self.region_id = region_id
        # The language of the report. Default value: zh-CN. Valid values: zh-CN, zh-TW, ja-JP, and en-US.
        self.report_language = report_language
        # The region ID to which the report business belongs. This parameter takes effect only when ReportType is set to rds_custom_report. You do not need to specify this parameter for standard inspections.
        self.report_region_id = report_region_id
        # The type of the report. A value of mysql indicates the standard inspection compatibility type. A value of rds_custom_report indicates the extended report type. If this parameter is not specified, the standard inspection pipeline is used.
        self.report_type = report_type
        # The time when the inspection task is executed. Format: HH:mm:ssZ (UTC). Default value: 02:00:00.
        self.start_time = start_time
        # The ID of the inspection template. You can call the ListInspectionConfigs operation with ConfigType set to template to query the templates accessible to the current user. If this parameter is not specified for standard MySQL inspections, the system default template is used. For other database engines, specify a template that matches the target engine.
        self.template_id = template_id
        # The time range for the inspection. Default value: the last 24 hours. Valid values: 1 to 168 (up to 7 days).
        self.time_range = time_range

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.frequency is not None:
            result['Frequency'] = self.frequency

        if self.inspection_items is not None:
            result['InspectionItems'] = self.inspection_items

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.name is not None:
            result['Name'] = self.name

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

        if self.time_range is not None:
            result['TimeRange'] = self.time_range

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Frequency') is not None:
            self.frequency = m.get('Frequency')

        if m.get('InspectionItems') is not None:
            self.inspection_items = m.get('InspectionItems')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('Name') is not None:
            self.name = m.get('Name')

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

        if m.get('TimeRange') is not None:
            self.time_range = m.get('TimeRange')

        return self

