# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetModuleConfigRequest(DaraModel):
    def __init__(
        self,
        current_page: str = None,
        page_size: str = None,
    ):
        # The page number of the current page in a paging query.
        self.current_page = current_page
        # The number of asset fingerprint entries for account assets to return on each page in a paging query. Default value: **10**, which indicates that 10 entries are returned on each page.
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

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

