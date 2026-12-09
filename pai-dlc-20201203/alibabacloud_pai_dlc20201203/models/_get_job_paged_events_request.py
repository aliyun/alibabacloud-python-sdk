# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetJobPagedEventsRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        key_words: str = None,
        max_lines: int = None,
        offset: int = None,
        pods: str = None,
        reverse: bool = None,
        start_time: str = None,
        token: str = None,
    ):
        # The end time of the time range for the query. Events within the [StartTime, EndTime) interval are queried. The time is in UTC. If the job is running, the default value is the current time. If the job has finished or stopped, the default value is the end time of the job.
        self.end_time = end_time
        # The search keyword. If this parameter is not empty, the searched events are returned. If this parameter is left empty, all events are returned.
        self.key_words = key_words
        # The maximum number of events to return.
        self.max_lines = max_lines
        # The offset for paging events. The starting value is 0. Default value: 0.
        self.offset = offset
        # The IDs of the job pods to query. Separate multiple pod IDs with commas (,). If this parameter is left empty, events of all nodes are returned.
        self.pods = pods
        # Specifies whether to search logs in reverse order. If this parameter is set to true, logs with an offset less than the specified offset are searched, and the returned logs are sorted in reverse chronological order. If this parameter is set to false, logs are returned in normal order.
        self.reverse = reverse
        # The start time of the time range for the query. Events within the [StartTime, EndTime) interval are queried. If this parameter is left empty, the start time of the job is used by default.
        self.start_time = start_time
        # The temporary token used for authentication.
        self.token = token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.key_words is not None:
            result['KeyWords'] = self.key_words

        if self.max_lines is not None:
            result['MaxLines'] = self.max_lines

        if self.offset is not None:
            result['Offset'] = self.offset

        if self.pods is not None:
            result['Pods'] = self.pods

        if self.reverse is not None:
            result['Reverse'] = self.reverse

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.token is not None:
            result['Token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('KeyWords') is not None:
            self.key_words = m.get('KeyWords')

        if m.get('MaxLines') is not None:
            self.max_lines = m.get('MaxLines')

        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('Pods') is not None:
            self.pods = m.get('Pods')

        if m.get('Reverse') is not None:
            self.reverse = m.get('Reverse')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        return self

