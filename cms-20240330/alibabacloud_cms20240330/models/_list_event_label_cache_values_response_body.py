# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListEventLabelCacheValuesResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        request_id: str = None,
        values: List[str] = None,
    ):
        # The maximum number of results returned for the current request.
        self.max_results = max_results
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id
        # The list of all matched tag values.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.values is not None:
            result['values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('values') is not None:
            self.values = m.get('values')

        return self

