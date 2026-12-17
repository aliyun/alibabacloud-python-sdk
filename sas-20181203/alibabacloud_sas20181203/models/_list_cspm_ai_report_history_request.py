# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCspmAiReportHistoryRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        end_time: int = None,
        keyword: str = None,
        max_results: int = None,
        mode: str = None,
        next_token: str = None,
        page_size: int = None,
        start_time: int = None,
        status: str = None,
        vendor: str = None,
    ):
        # The current page number. Default value: 1.
        self.current_page = current_page
        # The end time of the creation time range.
        self.end_time = end_time
        # The keyword used for fuzzy matching of report names or ReportId.
        self.keyword = keyword
        # The maximum number of entries per page for token-based pagination. This is a reserved parameter and does not take effect in the current version. Use CurrentPage and PageSize for pagination.
        self.max_results = max_results
        # The generation mode used for filtering.
        self.mode = mode
        # The token for fetching the next page in token-based pagination. This is a reserved parameter and does not take effect in the current version. Use CurrentPage and PageSize for pagination.
        self.next_token = next_token
        # The number of entries per page. Default value: 20.
        self.page_size = page_size
        # The start time of the creation time range.
        self.start_time = start_time
        # The report status used for filtering.
        self.status = status
        # The cloud provider used for filtering.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

