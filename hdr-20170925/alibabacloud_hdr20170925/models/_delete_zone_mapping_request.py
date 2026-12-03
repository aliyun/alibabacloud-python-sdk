# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteZoneMappingRequest(DaraModel):
    def __init__(
        self,
        site_pair_id: str = None,
        zone_mapping_id: str = None,
    ):
        # The site pair ID.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id
        # The zone mapping ID.
        self.zone_mapping_id = zone_mapping_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.zone_mapping_id is not None:
            result['ZoneMappingId'] = self.zone_mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('ZoneMappingId') is not None:
            self.zone_mapping_id = m.get('ZoneMappingId')

        return self

