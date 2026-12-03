# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetIndexMonitorRequest(DaraModel):
    def __init__(
        self,
        end_timestamp: int = None,
        index_id: str = None,
        start_timestamp: int = None,
    ):
        # The end time of the query. The maximum supported value is the start time plus 30 days. The value is a UNIX timestamp in seconds.
        # 
        # This parameter is required.
        self.end_timestamp = end_timestamp
        # The unique ID of the knowledge base.
        # 
        # This parameter is required.
        self.index_id = index_id
        # The start time of the query. The value is a UNIX timestamp in seconds.
        # 
        # This parameter is required.
        self.start_timestamp = start_timestamp

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_timestamp is not None:
            result['EndTimestamp'] = self.end_timestamp

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.start_timestamp is not None:
            result['StartTimestamp'] = self.start_timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTimestamp') is not None:
            self.end_timestamp = m.get('EndTimestamp')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('StartTimestamp') is not None:
            self.start_timestamp = m.get('StartTimestamp')

        return self

