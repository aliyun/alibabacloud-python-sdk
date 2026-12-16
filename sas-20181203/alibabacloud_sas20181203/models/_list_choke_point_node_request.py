# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListChokePointNodeRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        node_name: str = None,
        page_size: int = None,
    ):
        # The page number. Default value: 1.
        self.current_page = current_page
        # The name of the choke point. Fuzzy matching is supported.
        self.node_name = node_name
        # The number of entries to return on each page. Default value: 10.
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

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

