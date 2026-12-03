# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateDrSitePairRequest(DaraModel):
    def __init__(
        self,
        primary_site_name: str = None,
        secondary_site_name: str = None,
        site_pair_id: str = None,
    ):
        # The primary site name.
        # 
        # This parameter is required.
        self.primary_site_name = primary_site_name
        # The secondary site name.
        # 
        # This parameter is required.
        self.secondary_site_name = secondary_site_name
        # The site pair ID.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.primary_site_name is not None:
            result['PrimarySiteName'] = self.primary_site_name

        if self.secondary_site_name is not None:
            result['SecondarySiteName'] = self.secondary_site_name

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PrimarySiteName') is not None:
            self.primary_site_name = m.get('PrimarySiteName')

        if m.get('SecondarySiteName') is not None:
            self.secondary_site_name = m.get('SecondarySiteName')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        return self

