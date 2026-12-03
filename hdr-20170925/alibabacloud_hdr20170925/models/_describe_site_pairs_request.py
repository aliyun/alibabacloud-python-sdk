# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSitePairsRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        site_pair_type: str = None,
    ):
        # Current page number.
        self.page_number = page_number
        # Number of entries per page for paged query. Default value is 10.
        self.page_size = page_size
        # Site pair type
        self.site_pair_type = site_pair_type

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

        if self.site_pair_type is not None:
            result['SitePairType'] = self.site_pair_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SitePairType') is not None:
            self.site_pair_type = m.get('SitePairType')

        return self

