# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListRLSamplesRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        global_step: int = None,
        page_number: int = None,
        page_size: int = None,
        start_time: str = None,
        task: str = None,
        trajectory_kind: str = None,
    ):
        # The end time of the query window in UTC RFC 3339 format. Default value: now.
        self.end_time = end_time
        # Filters evaluation reward events by global step. The value must be a non-negative integer. 0 is a valid value. This parameter can be specified together with Task. If this parameter is specified and TrajectoryKind is set to train, an empty list is returned.
        self.global_step = global_step
        # The page number. Pages start from 1. This parameter must be provided together with PageSize. If neither is provided, the default values PageNumber=1 and PageSize=10 are used.
        self.page_number = page_number
        # The number of entries per page. Maximum value: 1000. This parameter must be provided together with PageNumber. If neither is provided, the default value 10 is used.
        self.page_size = page_size
        # The start time of the query window in UTC RFC 3339 format. Default value: EndTime-7d.
        self.start_time = start_time
        # Filters evaluation reward events by exact match of the full task path. The value can be up to 512 characters in length and cannot contain vertical lines or control characters. This parameter can be specified together with GlobalStep. If this parameter is specified and TrajectoryKind is set to train, an empty list is returned.
        self.task = task
        # The trajectory type. The value is case-sensitive. Set the value to train to select training sampling trajectories, or eval to select evaluation trajectories. If this parameter is omitted or left empty, both types of trajectories are returned.
        self.trajectory_kind = trajectory_kind

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.global_step is not None:
            result['GlobalStep'] = self.global_step

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.task is not None:
            result['Task'] = self.task

        if self.trajectory_kind is not None:
            result['TrajectoryKind'] = self.trajectory_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('GlobalStep') is not None:
            self.global_step = m.get('GlobalStep')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Task') is not None:
            self.task = m.get('Task')

        if m.get('TrajectoryKind') is not None:
            self.trajectory_kind = m.get('TrajectoryKind')

        return self

