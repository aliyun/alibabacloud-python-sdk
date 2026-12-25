# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListTagValuesResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        values: List[str] = None,
    ):
        # The maximum number of tag values returned per page in this query.
        self.max_results = max_results
        # The pagination token for the next page. To query the next page, pass this value as is to the nextToken parameter in the request. If no next page exists, the value is an empty string.
        self.next_token = next_token
        # The list of tag values returned on the current page. Each element corresponds to a value of the queried tag key.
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

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.values is not None:
            result['values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('values') is not None:
            self.values = m.get('values')

        return self

