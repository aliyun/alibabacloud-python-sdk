# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSiteMonitorExecutionPackageRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        probe_ip: str = None,
        start_time: int = None,
        task_id: str = None,
        transaction_id: str = None,
    ):
        # The end time of the query interval, specified as a UNIX timestamp in milliseconds. If either StartTime or EndTime is not specified, the data from the last 10 minutes is queried.
        self.end_time = end_time
        # The source IP address of the detection point used for the task execution.
        self.probe_ip = probe_ip
        # The start time of the query interval, specified as a UNIX timestamp in milliseconds. If either StartTime or EndTime is not specified, the data from the last 10 minutes is queried.
        self.start_time = start_time
        # The ID of the site monitoring task to query.
        self.task_id = task_id
        # The transaction ID of a single execution of the site monitoring task.
        self.transaction_id = transaction_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.probe_ip is not None:
            result['ProbeIp'] = self.probe_ip

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.transaction_id is not None:
            result['TransactionId'] = self.transaction_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ProbeIp') is not None:
            self.probe_ip = m.get('ProbeIp')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TransactionId') is not None:
            self.transaction_id = m.get('TransactionId')

        return self

