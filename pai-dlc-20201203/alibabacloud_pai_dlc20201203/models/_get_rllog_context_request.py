# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetRLLogContextRequest(DaraModel):
    def __init__(
        self,
        anchor_message: str = None,
        anchor_time: str = None,
        collect_time: str = None,
    ):
        # The text of the anchor log. The fallback path locates the log by prefix matching. This value is from Fatal[].RawMessage.
        self.anchor_message = anchor_message
        # The timestamp of the anchor log line in UTC RFC3339 format with second precision.
        # 
        # This parameter is required.
        self.anchor_time = anchor_time
        # The agent_collect_time of the anchor line as a nanosecond string. This value is from Fatal[].CollectNs. If this parameter is provided, the exact path is used.
        self.collect_time = collect_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.anchor_message is not None:
            result['AnchorMessage'] = self.anchor_message

        if self.anchor_time is not None:
            result['AnchorTime'] = self.anchor_time

        if self.collect_time is not None:
            result['CollectTime'] = self.collect_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnchorMessage') is not None:
            self.anchor_message = m.get('AnchorMessage')

        if m.get('AnchorTime') is not None:
            self.anchor_time = m.get('AnchorTime')

        if m.get('CollectTime') is not None:
            self.collect_time = m.get('CollectTime')

        return self

