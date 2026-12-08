# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyScheduledTaskRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        frequency: str = None,
        inspection_items: str = None,
        instance_ids: str = None,
        name: str = None,
        report_language: str = None,
        scheduled_id: str = None,
        start_time: str = None,
        template_id: str = None,
        time_range: str = None,
    ):
        # The new description of the inspection configuration.
        self.description = description
        # The new inspection frequency. Separate multiple values with commas (,). Default value: DAILY. Valid values:
        # - DAILY: Every day.
        # - Monday: Monday.
        # - Tuesday: Tuesday.
        # - Wednesday: Wednesday.
        # - Thursday: Thursday.
        # - Friday: Friday.
        # - Saturday: Saturday.
        # - Sunday: Sunday.
        # ### Note: DAILY overrides specific days of the week. For example, if you specify DAILY,Monday, the system uses DAILY as the inspection frequency.
        self.frequency = frequency
        # The filter parameter for legacy inspection items. Separate multiple values with commas (,). This parameter takes effect only in the default MySQL template scenario. For custom templates, the inspection is performed based on the template content. If you do not specify this parameter or no valid items are provided, the original settings are retained.
        self.inspection_items = inspection_items
        # The new list of associated instance IDs. Separate multiple IDs with commas (,).
        self.instance_ids = instance_ids
        # The new name of the inspection configuration.
        self.name = name
        # The new language of the report. If you do not specify this parameter, the original configuration is retained. Valid values: zh-CN (Simplified Chinese), zh-TW (Traditional Chinese), en-US (English), and ja-JP (Japanese).
        self.report_language = report_language
        # The ID of the scheduled inspection configuration.
        # 
        # This parameter is required.
        self.scheduled_id = scheduled_id
        # The new time to execute the inspection task. Format: HH:mm:ssZ (UTC time).
        self.start_time = start_time
        # The new ID of the inspection template. You can call the ListInspectionConfigs operation with ConfigType set to template to query the templates accessible to the current user. If you specify a non-empty and accessible template ID, the original template is replaced. If you do not specify this parameter or leave it empty, the original template is retained.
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

        if self.report_language is not None:
            result['ReportLanguage'] = self.report_language

        if self.scheduled_id is not None:
            result['ScheduledId'] = self.scheduled_id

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

        if m.get('ReportLanguage') is not None:
            self.report_language = m.get('ReportLanguage')

        if m.get('ScheduledId') is not None:
            self.scheduled_id = m.get('ScheduledId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TimeRange') is not None:
            self.time_range = m.get('TimeRange')

        return self

