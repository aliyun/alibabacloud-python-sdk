# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ContentPlan(DaraModel):
    def __init__(
        self,
        additional_requirements: str = None,
        analysis_task_id: str = None,
        config_revision: int = None,
        delivery_mode: str = None,
        diagnosis_completed_at: int = None,
        diagnosis_task_id: str = None,
        diagnosis_type: str = None,
        end_date: str = None,
        generation_task_id: str = None,
        plan_id: str = None,
        project_id: str = None,
        publish_frequency: int = None,
        report_config_revision: int = None,
        start_date: str = None,
        status: str = None,
        summary: str = None,
        superseded_by: str = None,
        timezone: str = None,
        website_id: str = None,
        weekdays: List[int] = None,
    ):
        self.additional_requirements = additional_requirements
        self.analysis_task_id = analysis_task_id
        self.config_revision = config_revision
        self.delivery_mode = delivery_mode
        self.diagnosis_completed_at = diagnosis_completed_at
        self.diagnosis_task_id = diagnosis_task_id
        self.diagnosis_type = diagnosis_type
        self.end_date = end_date
        self.generation_task_id = generation_task_id
        self.plan_id = plan_id
        self.project_id = project_id
        self.publish_frequency = publish_frequency
        self.report_config_revision = report_config_revision
        self.start_date = start_date
        self.status = status
        self.summary = summary
        self.superseded_by = superseded_by
        self.timezone = timezone
        self.website_id = website_id
        self.weekdays = weekdays

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.additional_requirements is not None:
            result['AdditionalRequirements'] = self.additional_requirements

        if self.analysis_task_id is not None:
            result['AnalysisTaskId'] = self.analysis_task_id

        if self.config_revision is not None:
            result['ConfigRevision'] = self.config_revision

        if self.delivery_mode is not None:
            result['DeliveryMode'] = self.delivery_mode

        if self.diagnosis_completed_at is not None:
            result['DiagnosisCompletedAt'] = self.diagnosis_completed_at

        if self.diagnosis_task_id is not None:
            result['DiagnosisTaskId'] = self.diagnosis_task_id

        if self.diagnosis_type is not None:
            result['DiagnosisType'] = self.diagnosis_type

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.generation_task_id is not None:
            result['GenerationTaskId'] = self.generation_task_id

        if self.plan_id is not None:
            result['PlanId'] = self.plan_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.publish_frequency is not None:
            result['PublishFrequency'] = self.publish_frequency

        if self.report_config_revision is not None:
            result['ReportConfigRevision'] = self.report_config_revision

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.status is not None:
            result['Status'] = self.status

        if self.summary is not None:
            result['Summary'] = self.summary

        if self.superseded_by is not None:
            result['SupersededBy'] = self.superseded_by

        if self.timezone is not None:
            result['Timezone'] = self.timezone

        if self.website_id is not None:
            result['WebsiteId'] = self.website_id

        if self.weekdays is not None:
            result['Weekdays'] = self.weekdays

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdditionalRequirements') is not None:
            self.additional_requirements = m.get('AdditionalRequirements')

        if m.get('AnalysisTaskId') is not None:
            self.analysis_task_id = m.get('AnalysisTaskId')

        if m.get('ConfigRevision') is not None:
            self.config_revision = m.get('ConfigRevision')

        if m.get('DeliveryMode') is not None:
            self.delivery_mode = m.get('DeliveryMode')

        if m.get('DiagnosisCompletedAt') is not None:
            self.diagnosis_completed_at = m.get('DiagnosisCompletedAt')

        if m.get('DiagnosisTaskId') is not None:
            self.diagnosis_task_id = m.get('DiagnosisTaskId')

        if m.get('DiagnosisType') is not None:
            self.diagnosis_type = m.get('DiagnosisType')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('GenerationTaskId') is not None:
            self.generation_task_id = m.get('GenerationTaskId')

        if m.get('PlanId') is not None:
            self.plan_id = m.get('PlanId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('PublishFrequency') is not None:
            self.publish_frequency = m.get('PublishFrequency')

        if m.get('ReportConfigRevision') is not None:
            self.report_config_revision = m.get('ReportConfigRevision')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Summary') is not None:
            self.summary = m.get('Summary')

        if m.get('SupersededBy') is not None:
            self.superseded_by = m.get('SupersededBy')

        if m.get('Timezone') is not None:
            self.timezone = m.get('Timezone')

        if m.get('WebsiteId') is not None:
            self.website_id = m.get('WebsiteId')

        if m.get('Weekdays') is not None:
            self.weekdays = m.get('Weekdays')

        return self

