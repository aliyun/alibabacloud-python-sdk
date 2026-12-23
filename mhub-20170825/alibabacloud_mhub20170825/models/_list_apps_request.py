# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAppsRequest(DaraModel):
    def __init__(
        self,
        os_type: int = None,
        page: str = None,
        page_size: str = None,
        product_id: str = None,
    ):
        # The application type. Valid values:
        #     
        #     1: iOS.
        #     2: Android.
        #     8: Mobi web.
        #     9: Mobi mobile.
        self.os_type = os_type
        # The page number. Default value: 1.
        self.page = page
        # - The number of applications per page. Default value: 20.
        # - Valid values: 1 to 100.
        self.page_size = page_size
        # The workspace ID.
        # 
        # This parameter is required.
        self.product_id = product_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.os_type is not None:
            result['OsType'] = self.os_type

        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OsType') is not None:
            self.os_type = m.get('OsType')

        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        return self

