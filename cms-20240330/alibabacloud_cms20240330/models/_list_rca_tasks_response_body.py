# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListRcaTasksResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        task_list: List[main_models.ListRcaTasksResponseBodyTaskList] = None,
        total: int = None,
    ):
        # The maxResults Settings value returned for the current paged query when paging is used. If you query a single node by taskId, 1 is returned.
        self.max_results = max_results
        # The pagination cursor for the next page. If a value is returned, pass it as the nextToken parameter in the next request.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The list of root cause analysis tasks returned in the current query. Each element represents a task.
        self.task_list = task_list
        # The total number of tasks that meet the query conditions. If you query a task by taskId and the task is found, the value 1 is returned.
        self.total = total

    def validate(self):
        if self.task_list:
            for v1 in self.task_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['taskList'] = []
        if self.task_list is not None:
            for k1 in self.task_list:
                result['taskList'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.task_list = []
        if m.get('taskList') is not None:
            for k1 in m.get('taskList'):
                temp_model = main_models.ListRcaTasksResponseBodyTaskList()
                self.task_list.append(temp_model.from_map(k1))

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListRcaTasksResponseBodyTaskList(DaraModel):
    def __init__(
        self,
        alert_id: str = None,
        analysis_result: str = None,
        digital_employee_name: str = None,
        error_message: str = None,
        incident_uuid: str = None,
        region_id: str = None,
        status: str = None,
        task_id: str = None,
        thread_id: str = None,
        time: int = None,
        trigger_source: str = None,
        workspace: str = None,
    ):
        # The alert identifier associated with the task that is directly triggered by an alert. The format is alert rule ID:alert flow ID. This field is empty in incident scenarios.
        self.alert_id = alert_id
        # The summary of the root cause analysis results, returned as a JSON string. The hasDiagnosisReport field indicates whether a diagnostic report is included. The notificationContent field is returned when text is available, and the content is the diagnostic report or analysis text.
        self.analysis_result = analysis_result
        # The name of the digital employee that executes the root cause analysis task.
        self.digital_employee_name = digital_employee_name
        # The error message recorded when the root cause analysis task fails.
        self.error_message = error_message
        # The incident identifier associated with the task. For tasks directly triggered by alerts, the associated identifier is in the format of alert-<alert rule ID>:<alert flow ID>.
        self.incident_uuid = incident_uuid
        # The region ID of the root cause analysis task.
        self.region_id = region_id
        # The status of the root cause analysis task. Valid values:
        # - pending: The task is pending.
        # - analyzing: The task is being analyzed.
        # - completed: The task is completed.
        # - failed: The task failed.
        self.status = status
        # The ID of the root cause analysis task. You can use this value as the taskId request parameter to query the task.
        self.task_id = task_id
        # The ID of the session used by the digital employee to perform root cause analysis.
        self.thread_id = thread_id
        # The time when the task was created. The value is a UNIX timestamp in milliseconds.
        self.time = time
        # The trigger method of the task. Valid values:
        # - manual: The task is manually triggered.
        # - auto: The task is automatically triggered.
        self.trigger_source = trigger_source
        # The name of the workspace to which the root cause analysis task belongs.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_id is not None:
            result['alertId'] = self.alert_id

        if self.analysis_result is not None:
            result['analysisResult'] = self.analysis_result

        if self.digital_employee_name is not None:
            result['digitalEmployeeName'] = self.digital_employee_name

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.incident_uuid is not None:
            result['incidentUuid'] = self.incident_uuid

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.status is not None:
            result['status'] = self.status

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.time is not None:
            result['time'] = self.time

        if self.trigger_source is not None:
            result['triggerSource'] = self.trigger_source

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertId') is not None:
            self.alert_id = m.get('alertId')

        if m.get('analysisResult') is not None:
            self.analysis_result = m.get('analysisResult')

        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('incidentUuid') is not None:
            self.incident_uuid = m.get('incidentUuid')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('time') is not None:
            self.time = m.get('time')

        if m.get('triggerSource') is not None:
            self.trigger_source = m.get('triggerSource')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

