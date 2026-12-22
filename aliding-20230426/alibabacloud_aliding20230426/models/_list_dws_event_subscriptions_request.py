# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDwsEventSubscriptionsRequest(DaraModel):
    def __init__(
        self,
        cursor_id: int = None,
        event_key: str = None,
        include_items: bool = None,
        limit: int = None,
        state: str = None,
        user_id: str = None,
    ):
        self.cursor_id = cursor_id
        self.event_key = event_key
        self.include_items = include_items
        self.limit = limit
        self.state = state
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cursor_id is not None:
            result['cursorId'] = self.cursor_id

        if self.event_key is not None:
            result['eventKey'] = self.event_key

        if self.include_items is not None:
            result['includeItems'] = self.include_items

        if self.limit is not None:
            result['limit'] = self.limit

        if self.state is not None:
            result['state'] = self.state

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cursorId') is not None:
            self.cursor_id = m.get('cursorId')

        if m.get('eventKey') is not None:
            self.event_key = m.get('eventKey')

        if m.get('includeItems') is not None:
            self.include_items = m.get('includeItems')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

