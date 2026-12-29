# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSessionsRequest(DaraModel):
    def __init__(
        self,
        filters: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The filter conditions. Pass a serialized JSON array as a string. Multiple conditions take effect simultaneously. For each item, use key to specify the field (such as source or cluster_id) and operator to specify the operator. For Equal and NotEqual, values is a single-element string array. For In and NotIn, provide at least one value. For Exists and DoesNotExist, do not pass values.
        self.filters = filters
        # The maximum number of sessions to return per page. Default value: 20. Valid values: 1 to 100.
        self.max_results = max_results
        # The pagination token. Omit this parameter for the first query. To query the next page, keep the filter conditions unchanged and pass the next_token returned from the previous request as is.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.filters is not None:
            result['filters'] = self.filters

        if self.max_results is not None:
            result['max_results'] = self.max_results

        if self.next_token is not None:
            result['next_token'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('filters') is not None:
            self.filters = m.get('filters')

        if m.get('max_results') is not None:
            self.max_results = m.get('max_results')

        if m.get('next_token') is not None:
            self.next_token = m.get('next_token')

        return self

