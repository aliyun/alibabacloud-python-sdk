# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSessionMessagesRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
    ):
        # The maximum number of messages to return per page. Valid values: 1 to 100. Specify this parameter for the first paging query.
        self.max_results = max_results
        # The next_token returned from the previous page. Omit this parameter for the first query. If only the token is provided without specifying max_results, a maximum of 100 messages are returned per page.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['max_results'] = self.max_results

        if self.next_token is not None:
            result['next_token'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('max_results') is not None:
            self.max_results = m.get('max_results')

        if m.get('next_token') is not None:
            self.next_token = m.get('next_token')

        return self

