# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListSessionScanTasksResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        items: List[main_models.ListSessionScanTasksResponseBodyItems] = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The business status code. A value of 200 indicates success. A backend error code such as ERR.* or InvalidParameter.* indicates failure.
        self.code = code
        # The list of session scan tasks.
        self.items = items
        # The error message. This parameter is empty if the request is successful.
        self.message = message
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The request tracking ID.
        self.request_id = request_id
        # The total number of records visible based on the current permissions and filter conditions.
        self.total = total

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListSessionScanTasksResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListSessionScanTasksResponseBodyItems(DaraModel):
    def __init__(
        self,
        analysis_type: str = None,
        definition_id: str = None,
        execution_mode: str = None,
        name: str = None,
        next_run_at: str = None,
        scenario: str = None,
        schedule_enabled: bool = None,
        updated_at: str = None,
        version: int = None,
    ):
        # The analysis type. Valid values:
        # - SEMANTIC: semantic optimization.
        # - CUSTOM_ANALYSIS: custom analysis.
        self.analysis_type = analysis_type
        # The task definition ID, which is returned when a task is created or listed. The value is a string representing a positive integer.
        self.definition_id = definition_id
        # The execution mode. Valid values:
        # - MANUAL: manual.
        # - SCHEDULED: scheduled.
        self.execution_mode = execution_mode
        # The task name. The length is 1 to 30 characters after leading and trailing spaces are removed.
        self.name = name
        # The next scheduled execution time. The time is displayed in UTC. This parameter is empty if the scheduled plan is disabled.
        self.next_run_at = next_run_at
        # The analysis scenario. Valid values:
        # - GENERAL: general analysis. This is the default value.
        # - FEEDBACK: thumbs-up and thumbs-down analysis.
        # - CREDIT: actual deduction analysis.
        self.scenario = scenario
        # Indicates whether the scheduled plan is enabled. If disabled, scheduled execution is not triggered.
        self.schedule_enabled = schedule_enabled
        # The time when the configuration was last updated. The time is displayed in UTC.
        self.updated_at = updated_at
        # The current task version. Specify the version number returned by the latest query when you update the task.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_type is not None:
            result['analysisType'] = self.analysis_type

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.execution_mode is not None:
            result['executionMode'] = self.execution_mode

        if self.name is not None:
            result['name'] = self.name

        if self.next_run_at is not None:
            result['nextRunAt'] = self.next_run_at

        if self.scenario is not None:
            result['scenario'] = self.scenario

        if self.schedule_enabled is not None:
            result['scheduleEnabled'] = self.schedule_enabled

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisType') is not None:
            self.analysis_type = m.get('analysisType')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nextRunAt') is not None:
            self.next_run_at = m.get('nextRunAt')

        if m.get('scenario') is not None:
            self.scenario = m.get('scenario')

        if m.get('scheduleEnabled') is not None:
            self.schedule_enabled = m.get('scheduleEnabled')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

