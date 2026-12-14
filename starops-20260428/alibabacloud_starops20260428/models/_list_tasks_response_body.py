# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class ListTasksResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        status_counts: main_models.ListTasksResponseBodyStatusCounts = None,
        tasks: List[main_models.ListTasksResponseBodyTasks] = None,
        total: int = None,
    ):
        # The actual maximum number of records returned per page for this query.
        self.max_results = max_results
        # The pagination cursor token for the next page. This field is empty if no more results are available.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The summary of task counts by status for tasks that meet the filter conditions.
        self.status_counts = status_counts
        # The list of task details, sorted in descending order of trigger time.
        self.tasks = tasks
        # The total number of tasks that meet the filter conditions.
        self.total = total

    def validate(self):
        if self.status_counts:
            self.status_counts.validate()
        if self.tasks:
            for v1 in self.tasks:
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

        if self.status_counts is not None:
            result['statusCounts'] = self.status_counts.to_map()

        result['tasks'] = []
        if self.tasks is not None:
            for k1 in self.tasks:
                result['tasks'].append(k1.to_map() if k1 else None)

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

        if m.get('statusCounts') is not None:
            temp_model = main_models.ListTasksResponseBodyStatusCounts()
            self.status_counts = temp_model.from_map(m.get('statusCounts'))

        self.tasks = []
        if m.get('tasks') is not None:
            for k1 in m.get('tasks'):
                temp_model = main_models.ListTasksResponseBodyTasks()
                self.tasks.append(temp_model.from_map(k1))

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListTasksResponseBodyTasks(DaraModel):
    def __init__(
        self,
        artifacts: str = None,
        blueprint_id: str = None,
        blueprint_type: str = None,
        end_time: str = None,
        error_message: str = None,
        mission_name: str = None,
        region: str = None,
        start_time: str = None,
        status: str = None,
        task_id: str = None,
        thread_id: str = None,
        title: str = None,
        trigger_time: str = None,
    ):
        # The list of artifacts produced by the task, in JSON array string format. Each item contains fields such as path and kind. This field is an empty string or an empty array if no artifacts are produced.
        self.artifacts = artifacts
        # The ID of the blueprint that triggered the task.
        self.blueprint_id = blueprint_id
        # The type of the blueprint that triggered the task. Valid values:
        # - cron: Scheduled trigger.
        # - calendar: Calendar trigger.
        # - event: Event trigger.
        self.blueprint_type = blueprint_type
        # The time when the task finished execution, in ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ). This field is empty if the task has not finished.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.end_time = end_time
        # The error message when the task fails or encounters an exception. This field is empty if the task succeeds.
        self.error_message = error_message
        # The name of the mission to which the task belongs.
        self.mission_name = mission_name
        # The ID of the region where the task is executed.
        self.region = region
        # The time when the task started execution, in ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ). This field is empty if the task has not started.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.start_time = start_time
        # The current status of the task. Valid values:
        # - ready: Pending.
        # - running: Running.
        # - completed: Completed.
        # - failed: Failed.
        # - cancelled: Canceled.
        # - timeout: Timed out.
        # - suspended: Suspended.
        self.status = status
        # The unique identifier of the task.
        self.task_id = task_id
        # The ID of the thread associated with the task.
        self.thread_id = thread_id
        # The title of the task.
        self.title = title
        # The time when the task was triggered, in ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ).
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.trigger_time = trigger_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.artifacts is not None:
            result['artifacts'] = self.artifacts

        if self.blueprint_id is not None:
            result['blueprintId'] = self.blueprint_id

        if self.blueprint_type is not None:
            result['blueprintType'] = self.blueprint_type

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.mission_name is not None:
            result['missionName'] = self.mission_name

        if self.region is not None:
            result['region'] = self.region

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.status is not None:
            result['status'] = self.status

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.title is not None:
            result['title'] = self.title

        if self.trigger_time is not None:
            result['triggerTime'] = self.trigger_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('artifacts') is not None:
            self.artifacts = m.get('artifacts')

        if m.get('blueprintId') is not None:
            self.blueprint_id = m.get('blueprintId')

        if m.get('blueprintType') is not None:
            self.blueprint_type = m.get('blueprintType')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('missionName') is not None:
            self.mission_name = m.get('missionName')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('triggerTime') is not None:
            self.trigger_time = m.get('triggerTime')

        return self

class ListTasksResponseBodyStatusCounts(DaraModel):
    def __init__(
        self,
        cancelled: int = None,
        completed: int = None,
        failed: int = None,
        ready: int = None,
        running: int = None,
        suspended: int = None,
        timeout: int = None,
    ):
        # The number of tasks in the canceled status.
        self.cancelled = cancelled
        # The number of tasks in the completed status.
        self.completed = completed
        # The number of tasks in the failed status.
        self.failed = failed
        # The number of tasks in the ready status.
        self.ready = ready
        # The number of tasks in the running status.
        self.running = running
        # The number of tasks in the suspended status.
        self.suspended = suspended
        # The number of tasks in the timeout status.
        self.timeout = timeout

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cancelled is not None:
            result['cancelled'] = self.cancelled

        if self.completed is not None:
            result['completed'] = self.completed

        if self.failed is not None:
            result['failed'] = self.failed

        if self.ready is not None:
            result['ready'] = self.ready

        if self.running is not None:
            result['running'] = self.running

        if self.suspended is not None:
            result['suspended'] = self.suspended

        if self.timeout is not None:
            result['timeout'] = self.timeout

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cancelled') is not None:
            self.cancelled = m.get('cancelled')

        if m.get('completed') is not None:
            self.completed = m.get('completed')

        if m.get('failed') is not None:
            self.failed = m.get('failed')

        if m.get('ready') is not None:
            self.ready = m.get('ready')

        if m.get('running') is not None:
            self.running = m.get('running')

        if m.get('suspended') is not None:
            self.suspended = m.get('suspended')

        if m.get('timeout') is not None:
            self.timeout = m.get('timeout')

        return self

