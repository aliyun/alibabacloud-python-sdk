# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListFileDetectCustomEventNameRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        id_list: List[int] = None,
        max_results: int = None,
        next_token: str = None,
        page_size: int = None,
    ):
        # The page number. Default value: 1.
        self.current_page = current_page
        # The list of threat tag IDs.
        self.id_list = id_list
        # The maximum number of entries to return per request.
        self.max_results = max_results
        # The NextToken value returned for pagination.
        self.next_token = next_token
        # The number of entries per page. Default value: 20.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.id_list is not None:
            result['IdList'] = self.id_list

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('IdList') is not None:
            self.id_list = m.get('IdList')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

