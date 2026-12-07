# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetConversationMessagesRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        refresh_runs: bool = None,
    ):
        # The maximum number of messages to return in this request. Valid values: 1 to 200. Default value: 50.
        self.max_results = max_results
        # The pagination token. Leave this parameter empty for the first query. For subsequent queries, pass the nextToken value returned in the previous response. An empty nextToken value in the response indicates that no more data is available.
        self.next_token = next_token
        # Specifies whether to refresh the latest status of analysis runs in the conversation before reading the history. Valid values:
        # - true: Refreshes the status.
        # - false: Does not refresh the status.
        # Default value: false. The refresh results are returned in the runRefresh field.
        self.refresh_runs = refresh_runs

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.refresh_runs is not None:
            result['refreshRuns'] = self.refresh_runs

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('refreshRuns') is not None:
            self.refresh_runs = m.get('refreshRuns')

        return self

