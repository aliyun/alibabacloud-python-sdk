# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class GetJobPagedEventsResponseBody(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        events: List[main_models.EventInfo] = None,
        job_id: str = None,
        latest_event_offest: int = None,
        max_lines: int = None,
        pods: List[str] = None,
        request_id: str = None,
        reverse: bool = None,
        start_time: str = None,
        total_events_count: int = None,
    ):
        # The end time of the event query. The time is in UTC.
        self.end_time = end_time
        # The list of job events returned in this query.
        self.events = events
        # The job ID.
        self.job_id = job_id
        # The offset of the last event returned in this query.
        self.latest_event_offest = latest_event_offest
        # The number of events returned in this query.
        self.max_lines = max_lines
        # The list of requested pod IDs.
        self.pods = pods
        # The ID of the request, which can be used for troubleshooting and support.
        self.request_id = request_id
        # Indicates whether the events are sorted in descending order. Valid values:
        # 
        # - **true**: The events are sorted in descending order.
        # - **false**: The events are sorted in ascending order.
        self.reverse = reverse
        # The start time of the event query. The time is in UTC.
        self.start_time = start_time
        # The total number of events that match the query.
        self.total_events_count = total_events_count

    def validate(self):
        if self.events:
            for v1 in self.events:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        result['Events'] = []
        if self.events is not None:
            for k1 in self.events:
                result['Events'].append(k1.to_map() if k1 else None)

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.latest_event_offest is not None:
            result['LatestEventOffest'] = self.latest_event_offest

        if self.max_lines is not None:
            result['MaxLines'] = self.max_lines

        if self.pods is not None:
            result['Pods'] = self.pods

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.reverse is not None:
            result['Reverse'] = self.reverse

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.total_events_count is not None:
            result['TotalEventsCount'] = self.total_events_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        self.events = []
        if m.get('Events') is not None:
            for k1 in m.get('Events'):
                temp_model = main_models.EventInfo()
                self.events.append(temp_model.from_map(k1))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('LatestEventOffest') is not None:
            self.latest_event_offest = m.get('LatestEventOffest')

        if m.get('MaxLines') is not None:
            self.max_lines = m.get('MaxLines')

        if m.get('Pods') is not None:
            self.pods = m.get('Pods')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Reverse') is not None:
            self.reverse = m.get('Reverse')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TotalEventsCount') is not None:
            self.total_events_count = m.get('TotalEventsCount')

        return self

