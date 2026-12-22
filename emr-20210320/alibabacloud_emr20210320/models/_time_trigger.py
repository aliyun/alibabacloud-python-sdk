# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TimeTrigger(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        launch_expiration_time: int = None,
        launch_time: str = None,
        recurrence_type: str = None,
        recurrence_value: str = None,
        start_time: int = None,
    ):
        # The end timestamp. Unit: milliseconds.
        self.end_time = end_time
        # The period of time during which the system retries after a scheduled task fails to be triggered. Unit: seconds. Valid values: 0 to 3600.
        self.launch_expiration_time = launch_expiration_time
        # The time when the scaling rule is executed. This parameter is required. The value is a string in the HH:MM format.
        # 
        # This parameter is required.
        self.launch_time = launch_time
        # The execution type of the time-based rule. Valid values:
        # - DAILY: repeats daily.
        # - WEEKLY: repeats weekly.
        # - MONTHLY: repeats monthly.
        self.recurrence_type = recurrence_type
        # The recurrence value of the scheduled task. The specific value depends on the RecurrenceType setting.
        # - If RecurrenceType is set to DAILY, you can specify only one value. Valid values: 1 to 31.
        # - If RecurrenceType is set to WEEKLY, you can specify multiple values separated by commas (,). MON, TUE, WED, THU, FRI, SAT, and SUN represent Monday through Sunday. For example, MON,FRI,SUN represents Monday, Friday, and Sunday.
        # - If RecurrenceType is set to MONTHLY, the format is A-B or A,B. Valid values of A and B: 1 to 31. If you use the A-B format, B must be greater than A.
        self.recurrence_value = recurrence_value
        # The start timestamp. This parameter is required. Unit: milliseconds.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.launch_expiration_time is not None:
            result['LaunchExpirationTime'] = self.launch_expiration_time

        if self.launch_time is not None:
            result['LaunchTime'] = self.launch_time

        if self.recurrence_type is not None:
            result['RecurrenceType'] = self.recurrence_type

        if self.recurrence_value is not None:
            result['RecurrenceValue'] = self.recurrence_value

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('LaunchExpirationTime') is not None:
            self.launch_expiration_time = m.get('LaunchExpirationTime')

        if m.get('LaunchTime') is not None:
            self.launch_time = m.get('LaunchTime')

        if m.get('RecurrenceType') is not None:
            self.recurrence_type = m.get('RecurrenceType')

        if m.get('RecurrenceValue') is not None:
            self.recurrence_value = m.get('RecurrenceValue')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

