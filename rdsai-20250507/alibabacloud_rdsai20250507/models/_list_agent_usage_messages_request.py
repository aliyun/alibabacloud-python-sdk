# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAgentUsageMessagesRequest(DaraModel):
    def __init__(
        self,
        conversation_id: str = None,
        cursor: str = None,
        limit: int = None,
        model_ids: str = None,
        month: str = None,
    ):
        # The conversation UUID.
        # 
        # This parameter is required.
        self.conversation_id = conversation_id
        # The NextCursor returned by the previous query.
        self.cursor = cursor
        # The number of items per page. Valid values: 1 to 100. Default value: 50.
        self.limit = limit
        # The model IDs, separated by commas. If a match is found, the total consumption of the conversation or message is displayed.
        self.model_ids = model_ids
        # The calendar month in YYYY-MM format. If omitted, all settled usage for the conversation is queried.
        self.month = month

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.cursor is not None:
            result['Cursor'] = self.cursor

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.model_ids is not None:
            result['ModelIds'] = self.model_ids

        if self.month is not None:
            result['Month'] = self.month

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('Cursor') is not None:
            self.cursor = m.get('Cursor')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('ModelIds') is not None:
            self.model_ids = m.get('ModelIds')

        if m.get('Month') is not None:
            self.month = m.get('Month')

        return self

