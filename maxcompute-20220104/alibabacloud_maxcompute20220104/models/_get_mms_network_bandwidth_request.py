# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetMmsNetworkBandwidthRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        networklink: str = None,
        start_time: int = None,
    ):
        # The end time of the query, specified as a UNIX timestamp in seconds. The value must be greater than the startTime value, and the interval between the start time and the end time cannot exceed 12 hours.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The NetworkLink used by the current user\"s data source, in the format of VPC ID:region ID.
        # 
        # This parameter is required.
        self.networklink = networklink
        # The start time of the query, specified as a UNIX timestamp in seconds. The value must be less than the endTime value, and the interval between the start time and the end time cannot exceed 12 hours.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.networklink is not None:
            result['networklink'] = self.networklink

        if self.start_time is not None:
            result['startTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('networklink') is not None:
            self.networklink = m.get('networklink')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        return self

