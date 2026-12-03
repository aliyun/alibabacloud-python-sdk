# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRecoveryPlansRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        site_pair_id: str = None,
    ):
        # The page number settings for paging in a paged query. Default value: 1.
        self.page_number = page_number
        # The number of entries per page settings for paging in a paged query. Default value: 10.
        self.page_size = page_size
        # The site pair ID.
        self.site_pair_id = site_pair_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        return self

