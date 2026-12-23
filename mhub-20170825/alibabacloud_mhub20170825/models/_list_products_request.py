# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListProductsRequest(DaraModel):
    def __init__(
        self,
        offset: int = None,
        page_num: int = None,
        page_size: int = None,
        product_name: str = None,
        search_key_word: str = None,
        simple: bool = None,
        size: int = None,
    ):
        # The current page number.
        self.offset = offset
        # The page number to query.
        self.page_num = page_num
        # The number of items to return on each page.
        self.page_size = page_size
        # The keyword used to perform a fuzzy search by project name.
        self.product_name = product_name
        # The search keyword for project names, used to perform a fuzzy search on the project list.
        self.search_key_word = search_key_word
        # Specifies whether to enable simplified query.
        # 
        # - true: Simplified query is enabled. The encodedIcon and Platforms fields are not returned.
        # - false: Simplified query is disabled. All fields are returned.
        self.simple = simple
        # - The number of items to display on each page.
        # - Valid values: 1 to 100.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.offset is not None:
            result['Offset'] = self.offset

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.product_name is not None:
            result['ProductName'] = self.product_name

        if self.search_key_word is not None:
            result['SearchKeyWord'] = self.search_key_word

        if self.simple is not None:
            result['Simple'] = self.simple

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Offset') is not None:
            self.offset = m.get('Offset')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProductName') is not None:
            self.product_name = m.get('ProductName')

        if m.get('SearchKeyWord') is not None:
            self.search_key_word = m.get('SearchKeyWord')

        if m.get('Simple') is not None:
            self.simple = m.get('Simple')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

