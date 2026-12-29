# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class GetLoopieThreadDataResponseBody(DaraModel):
    def __init__(
        self,
        data: List[Dict[str, Any]] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        thread_id: str = None,
    ):
        # The session history records on the current page. Each record can contain a group of messages.
        self.data = data
        # The maximum number of records to return per page.
        self.max_results = max_results
        # The pagination token for the next page. If this value is not empty, use it as the nextToken parameter in the next request. If this value is not returned or is empty, stop pagination.
        self.next_token = next_token
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id
        # The session ID.
        self.thread_id = thread_id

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

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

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

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        return self

