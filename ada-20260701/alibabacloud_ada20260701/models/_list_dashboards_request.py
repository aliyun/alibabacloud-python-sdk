# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDashboardsRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        max_results: int = None,
        name: str = None,
        next_token: str = None,
        sort_by: str = None,
        sort_order: str = None,
    ):
        # Filters dashboards by substring match on the display title (or the URL name if no title is set). The length cannot exceed 128 characters.
        self.keyword = keyword
        # The maximum number of dashboards to return per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # Filters dashboards by exact match on the URL name. The length cannot exceed 128 characters.
        self.name = name
        # The NextToken (opaque pagination token) returned from the previous page, used to retrieve the next page of data. Do not pass this parameter when querying the first page.
        self.next_token = next_token
        # The field to sort by. Valid values: UPDATED_AT (sort by last modified time, default) and CREATED_AT (sort by creation time).
        self.sort_by = sort_by
        # The sort order. Valid values: DESC (descending order, default) and ASC (ascending order).
        self.sort_order = sort_order

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.name is not None:
            result['Name'] = self.name

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        return self

