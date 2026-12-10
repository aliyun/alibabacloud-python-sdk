# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListEventLabelCacheKeysResponseBody(DaraModel):
    def __init__(
        self,
        keys: List[str] = None,
        max_results: int = None,
        request_id: str = None,
    ):
        # The list of all matched tag keys.
        self.keys = keys
        # The maximum number of results returned for the current request.
        self.max_results = max_results
        # The unique ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keys is not None:
            result['keys'] = self.keys

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('keys') is not None:
            self.keys = m.get('keys')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

