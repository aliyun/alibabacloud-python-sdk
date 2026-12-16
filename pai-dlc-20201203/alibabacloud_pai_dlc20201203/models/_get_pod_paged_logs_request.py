# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetPodPagedLogsRequest(DaraModel):
    def __init__(
        self,
        containers: str = None,
        end_time: str = None,
        ignore_truncate: bool = None,
        key_words: str = None,
        max_lines: int = None,
        offset: int = None,
        pod_uids: str = None,
        reverse: bool = None,
        source: str = None,
        start_time: str = None,
        token: str = None,
    ):
        # The names of the containers whose logs you want to filter. Separate multiple container names with commas (,).
        self.containers = containers
        # The end time of the time range for the query. Logs within the [StartTime, EndTime) range are queried. The time is in UTC. If the task is running, the default value is the current time. If the task has finished or stopped, the default value is the end time of the task.
        self.end_time = end_time
        # Specifies whether to ignore log truncation. If you set this parameter to false, single log entries that exceed a specific length threshold are truncated in the response. If you set this parameter to true, no log entries are truncated, but the logs may be returned in advance.
        self.ignore_truncate = ignore_truncate
        # The search keyword. If this parameter is specified, only logs that contain the keyword are returned. By default, this parameter is left empty and all logs are retrieved. For more information about search rules, see [View task logs](https://www.alibabacloud.com/help/en/pai/view-training-jobs#2d60e12b946si).
        self.key_words = key_words
        # The number of log lines to return for the paging query of logs. Valid values: 0 to 500. Default value: 100. A larger value results in a longer response time. Recommended value: 100.
        self.max_lines = max_lines
        # The offset for the paging query of logs. The starting value is 0. Default value: 0.
        self.offset = offset
        # The list of UIDs of historical nodes to be aggregated. If this parameter is left empty, the aggregated logs of the current pod and historical pods are queried by default. Separate multiple UIDs with commas (,).
        self.pod_uids = pod_uids
        # Specifies whether to search logs in reverse order. If you set this parameter to true, logs with an offset less than the specified value are searched, and the returned logs are sorted in reverse chronological order. If you set this parameter to false, logs are returned in normal chronological order.
        self.reverse = reverse
        # The log source. Valid values:
        # - stdout: Standard output. 
        # - stderr: Standard error.
        # If this parameter is left empty, logs from all sources are queried.
        self.source = source
        # The start time of the time range for the query. Logs within the [StartTime, EndTime) range are queried. If this parameter is left empty, the start time of the task is used by default.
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
        if self.containers is not None:
            result['Containers'] = self.containers

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.ignore_truncate is not None:
            result['IgnoreTruncate'] = self.ignore_truncate

        if self.key_words is not None:
            result['KeyWords'] = self.key_words

        if self.max_lines is not None:
            result['MaxLines'] = self.max_lines

        if self.offset is not None:
            result['Offset'] = self.offset

        if self.pod_uids is not None:
            result['PodUids'] = self.pod_uids

        if self.reverse is not None:
            result['Reverse'] = self.reverse

        if self.source is not None:
            result['Source'] = self.source

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.token is not None:
            result['Token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Containers') is not None:
            self.containers = m.get('Containers')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('IgnoreTruncate') is not None:
            self.ignore_truncate = m.get('IgnoreTruncate')

        if m.get('KeyWords') is not None:
            self.key_words = m.get('KeyWords')

        if m.get('MaxLines') is not None:
            self.max_lines = m.get('MaxLines')

        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('PodUids') is not None:
            self.pod_uids = m.get('PodUids')

        if m.get('Reverse') is not None:
            self.reverse = m.get('Reverse')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Token') is not None:
            self.token = m.get('Token')

        return self

