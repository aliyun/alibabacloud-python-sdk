# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StreamAgentEventsRequest(DaraModel):
    def __init__(
        self,
        last_event_id: str = None,
    ):
        # Specifies the event ID after which to start receiving events for breakpoint resumption. If this parameter is not specified, the reception starts from the beginning.
        self.last_event_id = last_event_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.last_event_id is not None:
            result['LastEventId'] = self.last_event_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LastEventId') is not None:
            self.last_event_id = m.get('LastEventId')

        return self

