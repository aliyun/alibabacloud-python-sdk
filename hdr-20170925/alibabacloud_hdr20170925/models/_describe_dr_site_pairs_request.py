# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDrSitePairsRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        site_pair_ids: str = None,
        site_pair_type: str = None,
        statistics: bool = None,
    ):
        # The page number of the current page in a paged query. Default value: 1.
        self.page_number = page_number
        # The number of entries to return on each page in a paged query. Default value: 10.
        self.page_size = page_size
        # The list of site pair IDs. Separate multiple IDs with commas (,). JSON array strings enclosed in square brackets are also supported.
        self.site_pair_ids = site_pair_ids
        # Filters site pairs by disaster recovery type. Separate multiple values with commas (,). JSON array strings are also supported. Valid values:
        # - zone2zone: cross-zone disaster recovery
        # - cloud2cloud: cross-region disaster recovery
        # - cross2cloud: cross-cloud disaster recovery
        # - onpremise2cloud: on-premises to Alibaba Cloud
        self.site_pair_type = site_pair_type
        # Specifies whether to return statistics information. Valid values:
        # - true: returns statistics information such as the number of protection groups
        # - false: does not return statistics information
        self.statistics = statistics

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

        if self.site_pair_ids is not None:
            result['SitePairIds'] = self.site_pair_ids

        if self.site_pair_type is not None:
            result['SitePairType'] = self.site_pair_type

        if self.statistics is not None:
            result['Statistics'] = self.statistics

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SitePairIds') is not None:
            self.site_pair_ids = m.get('SitePairIds')

        if m.get('SitePairType') is not None:
            self.site_pair_type = m.get('SitePairType')

        if m.get('Statistics') is not None:
            self.statistics = m.get('Statistics')

        return self

