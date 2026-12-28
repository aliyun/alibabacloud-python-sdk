# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListRLSamplesRequest(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        page_number: int = None,
        page_size: int = None,
        start_time: str = None,
        trajectory_kind: str = None,
    ):
        # The end time of the query window in UTC RFC 3339 format. Default value: now.
        self.end_time = end_time
        # The page number. Pages start from 1. This parameter must be specified together with PageSize. If neither is specified, the default values PageNumber=1 and PageSize=10 are used.
        self.page_number = page_number
        # The number of entries per page. Maximum value: 1000. This parameter must be specified together with PageNumber. If neither is specified, the default value 10 is used.
        self.page_size = page_size
        # The start time of the query window in UTC RFC 3339 format. Default value: EndTime-7d.
        self.start_time = start_time
        # 取值区分大小写。train 选择训练采样轨迹，eval 选择评估轨迹。省略或留空时返回两类轨迹。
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

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.trajectory_kind is not None:
            result['TrajectoryKind'] = self.trajectory_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TrajectoryKind') is not None:
            self.trajectory_kind = m.get('TrajectoryKind')

        return self

