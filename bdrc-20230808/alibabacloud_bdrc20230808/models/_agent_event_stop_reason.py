# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AgentEventStopReason(DaraModel):
    def __init__(
        self,
        event_ids: List[str] = None,
        type: str = None,
    ):
        # The list of associated event IDs.
        self.event_ids = event_ids
        # The type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_ids is not None:
            result['EventIds'] = self.event_ids

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventIds') is not None:
            self.event_ids = m.get('EventIds')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

