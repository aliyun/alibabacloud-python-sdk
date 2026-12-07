# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_openagent20260801 import models as main_models
from darabonba.model import DaraModel

class ListAuthorizedJobSchedulesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAuthorizedJobSchedulesResponseBodyData = None,
        error_code: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The paginated list of scheduled tasks for which you have artifact viewing permissions.
        # 
        # This parameter is required.
        self.data = data
        # The business error code. This field is not returned when the request is successful.
        self.error_code = error_code
        # The HTTP status code. This field is not returned when the request is successful.
        self.http_status_code = http_status_code
        # The error message. This field is not returned when the request is successful.
        self.message = message
        # The request ID, which is used to locate and troubleshoot issues.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListAuthorizedJobSchedulesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class ListAuthorizedJobSchedulesResponseBodyData(DaraModel):
    def __init__(
        self,
        job_schedules: List[main_models.ListAuthorizedJobSchedulesResponseBodyDataJobSchedules] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The list of scheduled tasks for which you have artifact viewing permissions and that have valid artifacts.
        # 
        # This parameter is required.
        self.job_schedules = job_schedules
        # The maximum number of entries per page that takes effect for this query.
        # 
        # This parameter is required.
        self.max_results = max_results
        # The pagination cursor for the next page. If the last page is reached or the result is empty, null is returned.
        # 
        # This parameter is required.
        self.next_token = next_token

    def validate(self):
        if self.job_schedules:
            for v1 in self.job_schedules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['jobSchedules'] = []
        if self.job_schedules is not None:
            for k1 in self.job_schedules:
                result['jobSchedules'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.job_schedules = []
        if m.get('jobSchedules') is not None:
            for k1 in m.get('jobSchedules'):
                temp_model = main_models.ListAuthorizedJobSchedulesResponseBodyDataJobSchedules()
                self.job_schedules.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

class ListAuthorizedJobSchedulesResponseBodyDataJobSchedules(DaraModel):
    def __init__(
        self,
        job_schedule_id: str = None,
        job_schedule_name: str = None,
        schedule_expression: str = None,
        schedule_type: str = None,
        start_time: str = None,
        status: str = None,
    ):
        # The ID of the scheduled task. You can pass this ID to ListJobScheduleArtifacts to query the list of artifacts under this task.
        # 
        # This parameter is required.
        self.job_schedule_id = job_schedule_id
        # The current name of the scheduled task.
        # 
        # This parameter is required.
        self.job_schedule_name = job_schedule_name
        # The current scheduling expression of the scheduled task, such as a Cron expression, rate(...), or at(...).
        # 
        # This parameter is required.
        self.schedule_expression = schedule_expression
        # The scheduling type. Valid values: CRON (Cron expression scheduling), RATE (fixed-interval scheduling), and AT (one-time trigger scheduling).
        # 
        # This parameter is required.
        self.schedule_type = schedule_type
        # The start time when the schedule takes effect, in ISO 8601 format with a time zone. If no start time is configured, null is returned.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The enablement status of the scheduled task. Valid values:
        # - Enabled: The task is enabled.
        # - Disabled: The task is disabled.
        # Enabled and disabled tasks are returned as long as they have valid artifacts.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_schedule_id is not None:
            result['jobScheduleId'] = self.job_schedule_id

        if self.job_schedule_name is not None:
            result['jobScheduleName'] = self.job_schedule_name

        if self.schedule_expression is not None:
            result['scheduleExpression'] = self.schedule_expression

        if self.schedule_type is not None:
            result['scheduleType'] = self.schedule_type

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('jobScheduleId') is not None:
            self.job_schedule_id = m.get('jobScheduleId')

        if m.get('jobScheduleName') is not None:
            self.job_schedule_name = m.get('jobScheduleName')

        if m.get('scheduleExpression') is not None:
            self.schedule_expression = m.get('scheduleExpression')

        if m.get('scheduleType') is not None:
            self.schedule_type = m.get('scheduleType')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

