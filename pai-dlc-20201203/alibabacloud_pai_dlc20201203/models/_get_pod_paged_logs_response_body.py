# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class GetPodPagedLogsResponseBody(DaraModel):
    def __init__(
        self,
        container: str = None,
        container_info: main_models.ContainerInfo = None,
        end_time: str = None,
        job_id: str = None,
        latest_log_offset: int = None,
        logs: List[main_models.LogInfo] = None,
        max_lines: int = None,
        pod_id: str = None,
        pod_uids: List[str] = None,
        request_id: str = None,
        reverse: bool = None,
        start_time: str = None,
        total_logs_count: int = None,
    ):
        # The name of the container used to filter logs.
        self.container = container
        # The information about the containers that may be associated with the node.
        self.container_info = container_info
        # The end time of the current log query. The time is in UTC.
        self.end_time = end_time
        # The job ID.
        self.job_id = job_id
        # The offset of the last log entry in the current query.
        self.latest_log_offset = latest_log_offset
        # The list of DLC job logs returned in the current query.
        self.logs = logs
        # The number of log entries returned in the current query.
        self.max_lines = max_lines
        # The ID of the task node that contains the logs to query.
        self.pod_id = pod_id
        # The UIDs of the requested pods.
        self.pod_uids = pod_uids
        # The request ID used for diagnostics and troubleshooting.
        self.request_id = request_id
        # Indicates whether the logs are sorted in descending order. Valid values:
        # 
        # - **true**: The logs are sorted in descending order.
        # - **false**: The logs are sorted in ascending order.
        self.reverse = reverse
        # The start time of the current log query. The time is in UTC.
        self.start_time = start_time
        # The total number of aggregated log entries in the current query.
        self.total_logs_count = total_logs_count

    def validate(self):
        if self.container_info:
            self.container_info.validate()
        if self.logs:
            for v1 in self.logs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.container is not None:
            result['Container'] = self.container

        if self.container_info is not None:
            result['ContainerInfo'] = self.container_info.to_map()

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.latest_log_offset is not None:
            result['LatestLogOffset'] = self.latest_log_offset

        result['Logs'] = []
        if self.logs is not None:
            for k1 in self.logs:
                result['Logs'].append(k1.to_map() if k1 else None)

        if self.max_lines is not None:
            result['MaxLines'] = self.max_lines

        if self.pod_id is not None:
            result['PodId'] = self.pod_id

        if self.pod_uids is not None:
            result['PodUids'] = self.pod_uids

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.reverse is not None:
            result['Reverse'] = self.reverse

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.total_logs_count is not None:
            result['TotalLogsCount'] = self.total_logs_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Container') is not None:
            self.container = m.get('Container')

        if m.get('ContainerInfo') is not None:
            temp_model = main_models.ContainerInfo()
            self.container_info = temp_model.from_map(m.get('ContainerInfo'))

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('LatestLogOffset') is not None:
            self.latest_log_offset = m.get('LatestLogOffset')

        self.logs = []
        if m.get('Logs') is not None:
            for k1 in m.get('Logs'):
                temp_model = main_models.LogInfo()
                self.logs.append(temp_model.from_map(k1))

        if m.get('MaxLines') is not None:
            self.max_lines = m.get('MaxLines')

        if m.get('PodId') is not None:
            self.pod_id = m.get('PodId')

        if m.get('PodUids') is not None:
            self.pod_uids = m.get('PodUids')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Reverse') is not None:
            self.reverse = m.get('Reverse')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TotalLogsCount') is not None:
            self.total_logs_count = m.get('TotalLogsCount')

        return self

