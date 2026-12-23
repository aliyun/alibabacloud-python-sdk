# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class ListSessionScanExecutionsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        items: List[main_models.ListSessionScanExecutionsResponseBodyItems] = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The business status code. A value of 200 indicates success. If the request fails, a backend error code such as ERR.* or InvalidParameter.* is returned.
        self.code = code
        # The list of execution records.
        self.items = items
        # The error message. This parameter is empty if the request is successful.
        self.message = message
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The request tracking ID.
        self.request_id = request_id
        # The total number of records that are visible based on the current permissions and filter conditions.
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
                temp_model = main_models.ListSessionScanExecutionsResponseBodyItems()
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

class ListSessionScanExecutionsResponseBodyItems(DaraModel):
    def __init__(
        self,
        analysis_type: str = None,
        created_at: str = None,
        definition_id: str = None,
        dispatch_status: str = None,
        ended_at: str = None,
        execution_mode: str = None,
        name: str = None,
        scenario: str = None,
        started_at: str = None,
        status: str = None,
        task_key: str = None,
        trigger_type: str = None,
        window_end: str = None,
        window_start: str = None,
    ):
        # The analysis type. Valid values: SEMANTIC for semantic optimization, and CUSTOM_ANALYSIS for custom analysis.
        self.analysis_type = analysis_type
        # The time when the record was created. The time is displayed in UTC.
        self.created_at = created_at
        # The task definition ID, which is returned by the create operation or the task list. The value is a string representing a positive integer.
        self.definition_id = definition_id
        # The scheduling and delivery status. This status changes asynchronously after the task is accepted.
        self.dispatch_status = dispatch_status
        # The execution end time. The time is displayed in UTC. This parameter is empty if the task has not ended.
        self.ended_at = ended_at
        # The execution mode. Valid values: MANUAL for manual execution, and SCHEDULED for scheduled execution.
        self.execution_mode = execution_mode
        # The task name. The name must be 1 to 30 characters in length after leading and trailing spaces are removed.
        self.name = name
        # The analysis scenario. Valid values: GENERAL for general analysis (default), FEEDBACK for like and dislike analysis, and CREDIT for actual deduction analysis.
        self.scenario = scenario
        # The actual start time. The time is displayed in UTC. This parameter is empty if the task has not started.
        self.started_at = started_at
        # The scan status. Valid values: QUEUED for queued, RUNNING for running, SUCCESS for successful, FAILED for failed, and CANCELLED for canceled.
        self.status = status
        # The execution ID of a scan. This ID is returned by the run operation or the execution record list.
        self.task_key = task_key
        # The trigger source of the current execution.
        self.trigger_type = trigger_type
        # The end time of the current scan window, exclusive. The time is displayed in UTC.
        self.window_end = window_end
        # The start time of the current scan window, inclusive. The time is displayed in UTC.
        self.window_start = window_start

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_type is not None:
            result['analysisType'] = self.analysis_type

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.dispatch_status is not None:
            result['dispatchStatus'] = self.dispatch_status

        if self.ended_at is not None:
            result['endedAt'] = self.ended_at

        if self.execution_mode is not None:
            result['executionMode'] = self.execution_mode

        if self.name is not None:
            result['name'] = self.name

        if self.scenario is not None:
            result['scenario'] = self.scenario

        if self.started_at is not None:
            result['startedAt'] = self.started_at

        if self.status is not None:
            result['status'] = self.status

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        if self.trigger_type is not None:
            result['triggerType'] = self.trigger_type

        if self.window_end is not None:
            result['windowEnd'] = self.window_end

        if self.window_start is not None:
            result['windowStart'] = self.window_start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisType') is not None:
            self.analysis_type = m.get('analysisType')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('dispatchStatus') is not None:
            self.dispatch_status = m.get('dispatchStatus')

        if m.get('endedAt') is not None:
            self.ended_at = m.get('endedAt')

        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('scenario') is not None:
            self.scenario = m.get('scenario')

        if m.get('startedAt') is not None:
            self.started_at = m.get('startedAt')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        if m.get('triggerType') is not None:
            self.trigger_type = m.get('triggerType')

        if m.get('windowEnd') is not None:
            self.window_end = m.get('windowEnd')

        if m.get('windowStart') is not None:
            self.window_start = m.get('windowStart')

        return self

