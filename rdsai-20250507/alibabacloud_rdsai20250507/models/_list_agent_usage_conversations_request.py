# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAgentUsageConversationsRequest(DaraModel):
    def __init__(
        self,
        channel_ids: str = None,
        cursor: str = None,
        limit: int = None,
        model_ids: str = None,
        month: str = None,
        page_number: int = None,
        sources: str = None,
        usage_types: str = None,
    ):
        # The UUIDs of the IM channels. Separate multiple UUIDs with commas (,). This parameter takes effect only when the IM source is selected.
        self.channel_ids = channel_ids
        # The NextCursor returned by the previous query.
        self.cursor = cursor
        # The number of entries per page. Valid values: 1 to 100. Default value: 50.
        self.limit = limit
        # The model IDs. Separate multiple IDs with commas (,). If a match is found, the total consumption of the session or message is displayed.
        self.model_ids = model_ids
        # The calendar month in the YYYY-MM format. If omitted, the current month is queried.
        self.month = month
        # The page number. Pages start from 1. Maximum value: 2147483647. If you specify this parameter, the corresponding page is directly queried. This parameter cannot be used together with a non-empty Cursor. If this parameter is omitted, cursor-based pagination is used.
        self.page_number = page_number
        # The sources. Valid values: chat, im, scheduled_task, and ai_post. Separate multiple values with commas (,).
        self.sources = sources
        # Filters the usage types aggregated by session or task. Valid values: free, postpay, included, and mixed. Separate multiple values with commas. Only the specified types are matched. The total count is calculated and the results are paginated after filtering.
        self.usage_types = usage_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel_ids is not None:
            result['ChannelIds'] = self.channel_ids

        if self.cursor is not None:
            result['Cursor'] = self.cursor

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.model_ids is not None:
            result['ModelIds'] = self.model_ids

        if self.month is not None:
            result['Month'] = self.month

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.sources is not None:
            result['Sources'] = self.sources

        if self.usage_types is not None:
            result['UsageTypes'] = self.usage_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelIds') is not None:
            self.channel_ids = m.get('ChannelIds')

        if m.get('Cursor') is not None:
            self.cursor = m.get('Cursor')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('ModelIds') is not None:
            self.model_ids = m.get('ModelIds')

        if m.get('Month') is not None:
            self.month = m.get('Month')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('Sources') is not None:
            self.sources = m.get('Sources')

        if m.get('UsageTypes') is not None:
            self.usage_types = m.get('UsageTypes')

        return self

