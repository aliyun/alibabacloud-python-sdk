# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class QueryParentTunnelMetricRequest(DaraModel):
    def __init__(
        self,
        group_list: List[str] = None,
        interval: int = None,
        parent_quota_nickname: str = None,
        end_time: int = None,
        start_time: int = None,
        strategy: str = None,
    ):
        # The list of grouping dimensions. Supported values are quota and project. The project dimension is only applicable to the slot usage of the default Tunnel.
        self.group_list = group_list
        # The sampling interval in seconds. Valid values: 60, 300, and 900. If this parameter is explicitly specified, the maximum query span is 3 days. If this parameter is omitted, the interval is automatically selected based on the duration.
        self.interval = interval
        # The level-1 Tunnel quota selection. Set this parameter to default to query the default Tunnel. If this parameter is omitted, the summary of exclusive Tunnels is queried.
        self.parent_quota_nickname = parent_quota_nickname
        # The end time of the query, represented as a UNIX timestamp in seconds. The value must be greater than startTime.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The start time of the query, represented as a UNIX timestamp in seconds. The maximum query span is 7 days.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The aggregation method within the sampling window. Valid values:
        # - max: the maximum value.
        # - avg: the average value.
        # Default value: max.
        self.strategy = strategy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_list is not None:
            result['groupList'] = self.group_list

        if self.interval is not None:
            result['interval'] = self.interval

        if self.parent_quota_nickname is not None:
            result['parentQuotaNickname'] = self.parent_quota_nickname

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.strategy is not None:
            result['strategy'] = self.strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('groupList') is not None:
            self.group_list = m.get('groupList')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('parentQuotaNickname') is not None:
            self.parent_quota_nickname = m.get('parentQuotaNickname')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('strategy') is not None:
            self.strategy = m.get('strategy')

        return self

