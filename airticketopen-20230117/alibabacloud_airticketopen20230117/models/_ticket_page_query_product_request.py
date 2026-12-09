# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TicketPageQueryProductRequest(DaraModel):
    def __init__(
        self,
        account_no: int = None,
        page_no: int = None,
        page_size: int = None,
        scenic_id: int = None,
    ):
        # The account number of the distributor.
        # 
        # This parameter is required.
        self.account_no = account_no
        # The page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The ID of the scenic spot.
        self.scenic_id = scenic_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_no is not None:
            result['AccountNo'] = self.account_no

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.scenic_id is not None:
            result['ScenicId'] = self.scenic_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountNo') is not None:
            self.account_no = m.get('AccountNo')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ScenicId') is not None:
            self.scenic_id = m.get('ScenicId')

        return self

