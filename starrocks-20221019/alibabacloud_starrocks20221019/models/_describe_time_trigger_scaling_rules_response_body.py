# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_starrocks20221019 import models as main_models
from darabonba.model import DaraModel

class DescribeTimeTriggerScalingRulesResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        data: List[main_models.DescribeTimeTriggerScalingRulesResponseBodyData] = None,
        err_code: str = None,
        err_message: str = None,
        http_status_code: int = None,
        request_id: str = None,
        success: bool = None,
        preview_windows: List[main_models.DescribeTimeTriggerScalingRulesResponseBodyPreviewWindows] = None,
    ):
        # The details of the permission check failure.
        self.access_denied_detail = access_denied_detail
        # The returned data.
        self.data = data
        # The error code.
        self.err_code = err_code
        # The error message.
        self.err_message = err_message
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The list of preview windows returned in chronological order.
        self.preview_windows = preview_windows

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()
        if self.preview_windows:
            for v1 in self.preview_windows:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.err_code is not None:
            result['ErrCode'] = self.err_code

        if self.err_message is not None:
            result['ErrMessage'] = self.err_message

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        result['previewWindows'] = []
        if self.preview_windows is not None:
            for k1 in self.preview_windows:
                result['previewWindows'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.DescribeTimeTriggerScalingRulesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('ErrCode') is not None:
            self.err_code = m.get('ErrCode')

        if m.get('ErrMessage') is not None:
            self.err_message = m.get('ErrMessage')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        self.preview_windows = []
        if m.get('previewWindows') is not None:
            for k1 in m.get('previewWindows'):
                temp_model = main_models.DescribeTimeTriggerScalingRulesResponseBodyPreviewWindows()
                self.preview_windows.append(temp_model.from_map(k1))

        return self

class DescribeTimeTriggerScalingRulesResponseBodyPreviewWindows(DaraModel):
    def __init__(
        self,
        end: str = None,
        start: str = None,
    ):
        # The end time of the preview window in UTC.
        self.end = end
        # The start time of the preview window in UTC.
        self.start = start

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end is not None:
            result['end'] = self.end

        if self.start is not None:
            result['start'] = self.start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('end') is not None:
            self.end = m.get('end')

        if m.get('start') is not None:
            self.start = m.get('start')

        return self

class DescribeTimeTriggerScalingRulesResponseBodyData(DaraModel):
    def __init__(
        self,
        node_number: str = None,
        scaling_in_rule: main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScalingInRule = None,
        scaling_out_rule: main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScalingOutRule = None,
        scaling_rule_id: str = None,
        scaling_rule_name: str = None,
        status: str = None,
        current_window_end: str = None,
        current_window_start: str = None,
        next_window_end: str = None,
        next_window_start: str = None,
        schedule: main_models.DescribeTimeTriggerScalingRulesResponseBodyDataSchedule = None,
        schema_version: int = None,
    ):
        # The number of elastic nodes.
        self.node_number = node_number
        # The scale-in rule.
        self.scaling_in_rule = scaling_in_rule
        # The scale-out rule.
        self.scaling_out_rule = scaling_out_rule
        # The ID of the scaling rule.
        self.scaling_rule_id = scaling_rule_id
        # The elastic scaling policy name.
        self.scaling_rule_name = scaling_rule_name
        # The current status of the rule. Valid values:
        # - INACTIVE: The rule is not triggered.
        # - ACTIVE: The rule is triggered.
        # - DISABLED: The rule is disabled due to an overdue payment.
        self.status = status
        # The end time of the current scale-out window in UTC.
        self.current_window_end = current_window_end
        # The start time of the current scale-out window in UTC.
        self.current_window_start = current_window_start
        # The end time of the next scale-out window in UTC.
        self.next_window_end = next_window_end
        # The start time of the next scale-out window in UTC.
        self.next_window_start = next_window_start
        # The scheduling configuration of the scheduled rule.
        self.schedule = schedule
        # The protocol version of the scheduled scaling rule.
        self.schema_version = schema_version

    def validate(self):
        if self.scaling_in_rule:
            self.scaling_in_rule.validate()
        if self.scaling_out_rule:
            self.scaling_out_rule.validate()
        if self.schedule:
            self.schedule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_number is not None:
            result['NodeNumber'] = self.node_number

        if self.scaling_in_rule is not None:
            result['ScalingInRule'] = self.scaling_in_rule.to_map()

        if self.scaling_out_rule is not None:
            result['ScalingOutRule'] = self.scaling_out_rule.to_map()

        if self.scaling_rule_id is not None:
            result['ScalingRuleId'] = self.scaling_rule_id

        if self.scaling_rule_name is not None:
            result['ScalingRuleName'] = self.scaling_rule_name

        if self.status is not None:
            result['Status'] = self.status

        if self.current_window_end is not None:
            result['currentWindowEnd'] = self.current_window_end

        if self.current_window_start is not None:
            result['currentWindowStart'] = self.current_window_start

        if self.next_window_end is not None:
            result['nextWindowEnd'] = self.next_window_end

        if self.next_window_start is not None:
            result['nextWindowStart'] = self.next_window_start

        if self.schedule is not None:
            result['schedule'] = self.schedule.to_map()

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeNumber') is not None:
            self.node_number = m.get('NodeNumber')

        if m.get('ScalingInRule') is not None:
            temp_model = main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScalingInRule()
            self.scaling_in_rule = temp_model.from_map(m.get('ScalingInRule'))

        if m.get('ScalingOutRule') is not None:
            temp_model = main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScalingOutRule()
            self.scaling_out_rule = temp_model.from_map(m.get('ScalingOutRule'))

        if m.get('ScalingRuleId') is not None:
            self.scaling_rule_id = m.get('ScalingRuleId')

        if m.get('ScalingRuleName') is not None:
            self.scaling_rule_name = m.get('ScalingRuleName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('currentWindowEnd') is not None:
            self.current_window_end = m.get('currentWindowEnd')

        if m.get('currentWindowStart') is not None:
            self.current_window_start = m.get('currentWindowStart')

        if m.get('nextWindowEnd') is not None:
            self.next_window_end = m.get('nextWindowEnd')

        if m.get('nextWindowStart') is not None:
            self.next_window_start = m.get('nextWindowStart')

        if m.get('schedule') is not None:
            temp_model = main_models.DescribeTimeTriggerScalingRulesResponseBodyDataSchedule()
            self.schedule = temp_model.from_map(m.get('schedule'))

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        return self

class DescribeTimeTriggerScalingRulesResponseBodyDataSchedule(DaraModel):
    def __init__(
        self,
        duration: main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScheduleDuration = None,
        frequency: str = None,
        start: main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScheduleStart = None,
        time_zone: str = None,
    ):
        # The duration of the scale-out window.
        self.duration = duration
        # The execution frequency of the scheduled rule.
        self.frequency = frequency
        # The start condition of the schedule.
        self.start = start
        # The IANA time zone used for scheduling.
        self.time_zone = time_zone

    def validate(self):
        if self.duration:
            self.duration.validate()
        if self.start:
            self.start.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['duration'] = self.duration.to_map()

        if self.frequency is not None:
            result['frequency'] = self.frequency

        if self.start is not None:
            result['start'] = self.start.to_map()

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('duration') is not None:
            temp_model = main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScheduleDuration()
            self.duration = temp_model.from_map(m.get('duration'))

        if m.get('frequency') is not None:
            self.frequency = m.get('frequency')

        if m.get('start') is not None:
            temp_model = main_models.DescribeTimeTriggerScalingRulesResponseBodyDataScheduleStart()
            self.start = temp_model.from_map(m.get('start'))

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        return self

class DescribeTimeTriggerScalingRulesResponseBodyDataScheduleStart(DaraModel):
    def __init__(
        self,
        date: str = None,
        day_of_month: int = None,
        days_of_month: List[int] = None,
        from_month_end: int = None,
        from_month_ends: List[int] = None,
        offset: str = None,
        time: str = None,
        weekday: int = None,
        weekdays: List[int] = None,
    ):
        # The local date for one-time execution.
        self.date = date
        # The day of the month for monthly execution.
        self.day_of_month = day_of_month
        # The list of days of the month for monthly execution.
        self.days_of_month = days_of_month
        # The day counted backwards from the end of the month, where 1 indicates the last day.
        self.from_month_end = from_month_end
        # The list of days counted backwards from the end of the month.
        self.from_month_ends = from_month_ends
        # The UTC offset corresponding to the local time.
        self.offset = offset
        # The local start time in the HH:mm format.
        self.time = time
        # The day of the week for weekly execution, where 1 indicates Monday.
        self.weekday = weekday
        # The list of days of the week for weekly execution.
        self.weekdays = weekdays

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date is not None:
            result['date'] = self.date

        if self.day_of_month is not None:
            result['dayOfMonth'] = self.day_of_month

        if self.days_of_month is not None:
            result['daysOfMonth'] = self.days_of_month

        if self.from_month_end is not None:
            result['fromMonthEnd'] = self.from_month_end

        if self.from_month_ends is not None:
            result['fromMonthEnds'] = self.from_month_ends

        if self.offset is not None:
            result['offset'] = self.offset

        if self.time is not None:
            result['time'] = self.time

        if self.weekday is not None:
            result['weekday'] = self.weekday

        if self.weekdays is not None:
            result['weekdays'] = self.weekdays

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('dayOfMonth') is not None:
            self.day_of_month = m.get('dayOfMonth')

        if m.get('daysOfMonth') is not None:
            self.days_of_month = m.get('daysOfMonth')

        if m.get('fromMonthEnd') is not None:
            self.from_month_end = m.get('fromMonthEnd')

        if m.get('fromMonthEnds') is not None:
            self.from_month_ends = m.get('fromMonthEnds')

        if m.get('offset') is not None:
            self.offset = m.get('offset')

        if m.get('time') is not None:
            self.time = m.get('time')

        if m.get('weekday') is not None:
            self.weekday = m.get('weekday')

        if m.get('weekdays') is not None:
            self.weekdays = m.get('weekdays')

        return self

class DescribeTimeTriggerScalingRulesResponseBodyDataScheduleDuration(DaraModel):
    def __init__(
        self,
        unit: str = None,
        value: int = None,
    ):
        # The unit of the duration.
        self.unit = unit
        # The value of the duration.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.unit is not None:
            result['unit'] = self.unit

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('unit') is not None:
            self.unit = m.get('unit')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class DescribeTimeTriggerScalingRulesResponseBodyDataScalingOutRule(DaraModel):
    def __init__(
        self,
        day: int = None,
        hour: int = None,
        minute: int = None,
        month: int = None,
        recurrence_interval: int = None,
        recurrence_type: str = None,
        recurrence_values: List[str] = None,
        second: int = None,
        year: int = None,
    ):
        # The day of the execution time.
        self.day = day
        # The hour of the execution time.
        self.hour = hour
        # The minute of the execution time.
        self.minute = minute
        # The month of the execution time.
        self.month = month
        # The trigger interval. The semantics vary based on the RecurrenceType:
        # - DAILY: the execution interval in days
        # - WEEKLY: the execution interval in weeks
        # - MONTHLY: the execution interval in months
        self.recurrence_interval = recurrence_interval
        # The trigger method. Valid values:
        # - ONCE: one-time
        # - DAILY: daily
        # - WEEKLY: weekly
        # - MONTHLY: monthly
        self.recurrence_type = recurrence_type
        # The trigger values. The semantics vary based on the RecurrenceType:
        # - WEEKLY: the days of the week on which the rule is executed
        # - MONTHLY: the days of the month on which the rule is executed
        self.recurrence_values = recurrence_values
        # The second of the execution time.
        self.second = second
        # The year of the execution time.
        self.year = year

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.day is not None:
            result['Day'] = self.day

        if self.hour is not None:
            result['Hour'] = self.hour

        if self.minute is not None:
            result['Minute'] = self.minute

        if self.month is not None:
            result['Month'] = self.month

        if self.recurrence_interval is not None:
            result['RecurrenceInterval'] = self.recurrence_interval

        if self.recurrence_type is not None:
            result['RecurrenceType'] = self.recurrence_type

        if self.recurrence_values is not None:
            result['RecurrenceValues'] = self.recurrence_values

        if self.second is not None:
            result['Second'] = self.second

        if self.year is not None:
            result['Year'] = self.year

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Day') is not None:
            self.day = m.get('Day')

        if m.get('Hour') is not None:
            self.hour = m.get('Hour')

        if m.get('Minute') is not None:
            self.minute = m.get('Minute')

        if m.get('Month') is not None:
            self.month = m.get('Month')

        if m.get('RecurrenceInterval') is not None:
            self.recurrence_interval = m.get('RecurrenceInterval')

        if m.get('RecurrenceType') is not None:
            self.recurrence_type = m.get('RecurrenceType')

        if m.get('RecurrenceValues') is not None:
            self.recurrence_values = m.get('RecurrenceValues')

        if m.get('Second') is not None:
            self.second = m.get('Second')

        if m.get('Year') is not None:
            self.year = m.get('Year')

        return self

class DescribeTimeTriggerScalingRulesResponseBodyDataScalingInRule(DaraModel):
    def __init__(
        self,
        day: int = None,
        hour: int = None,
        minute: int = None,
        month: int = None,
        recurrence_interval: int = None,
        recurrence_type: str = None,
        recurrence_values: List[str] = None,
        second: int = None,
        year: int = None,
    ):
        # The day of the execution time.
        self.day = day
        # The hour of the execution time.
        self.hour = hour
        # The minute of the execution time.
        self.minute = minute
        # The month of the execution time.
        self.month = month
        # The trigger interval. The semantics vary based on the RecurrenceType:
        # - DAILY: the execution interval in days
        # - WEEKLY: the execution interval in weeks
        # - MONTHLY: the execution interval in months
        self.recurrence_interval = recurrence_interval
        # The trigger method. Valid values:
        # - ONCE: one-time
        # - DAILY: daily
        # - WEEKLY: weekly
        # - MONTHLY: monthly
        self.recurrence_type = recurrence_type
        # The trigger values. The semantics vary based on the RecurrenceType:
        # - WEEKLY: the days of the week on which the rule is executed
        # - MONTHLY: the days of the month on which the rule is executed
        self.recurrence_values = recurrence_values
        # The second of the execution time.
        self.second = second
        # The year of the execution time.
        self.year = year

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.day is not None:
            result['Day'] = self.day

        if self.hour is not None:
            result['Hour'] = self.hour

        if self.minute is not None:
            result['Minute'] = self.minute

        if self.month is not None:
            result['Month'] = self.month

        if self.recurrence_interval is not None:
            result['RecurrenceInterval'] = self.recurrence_interval

        if self.recurrence_type is not None:
            result['RecurrenceType'] = self.recurrence_type

        if self.recurrence_values is not None:
            result['RecurrenceValues'] = self.recurrence_values

        if self.second is not None:
            result['Second'] = self.second

        if self.year is not None:
            result['Year'] = self.year

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Day') is not None:
            self.day = m.get('Day')

        if m.get('Hour') is not None:
            self.hour = m.get('Hour')

        if m.get('Minute') is not None:
            self.minute = m.get('Minute')

        if m.get('Month') is not None:
            self.month = m.get('Month')

        if m.get('RecurrenceInterval') is not None:
            self.recurrence_interval = m.get('RecurrenceInterval')

        if m.get('RecurrenceType') is not None:
            self.recurrence_type = m.get('RecurrenceType')

        if m.get('RecurrenceValues') is not None:
            self.recurrence_values = m.get('RecurrenceValues')

        if m.get('Second') is not None:
            self.second = m.get('Second')

        if m.get('Year') is not None:
            self.year = m.get('Year')

        return self

