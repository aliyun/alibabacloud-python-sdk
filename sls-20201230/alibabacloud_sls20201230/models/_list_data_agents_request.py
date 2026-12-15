# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDataAgentsRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The search keyword for fuzzy filtering. Performs case-insensitive substring matching against the name, display name, or description. The maximum length is 256 characters, not bytes. If not specified, no filtering is applied.
        self.keyword = keyword
        # The maximum number of results to return in a single call. Valid values: 1 to 100. If the value exceeds the valid range, the server truncates it to the boundary value.
        self.max_results = max_results
        # The pagination cursor. Pass the nextToken returned in the previous response as is. Do not specify this parameter for the first page. This value is an opaque string and its format is an implementation detail. Do not parse or construct it.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

