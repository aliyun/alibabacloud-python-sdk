# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListEventMetaCacheKeysResponseBody(DaraModel):
    def __init__(
        self,
        data: List[str] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The key list.
        self.data = data
        # The maximum number of results returned per page by the server for the current request.
        self.max_results = max_results
        # The pagination cursor used to query the next page. If a value is returned, pass this value as is in the nextToken parameter of the next request. If the cursor is empty, the pagination for the current query ends.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

