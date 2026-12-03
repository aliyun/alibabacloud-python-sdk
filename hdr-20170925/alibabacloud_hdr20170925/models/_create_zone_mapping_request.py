# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateZoneMappingRequest(DaraModel):
    def __init__(
        self,
        primary_zone_id: str = None,
        secondary_zone_id: str = None,
        site_pair_id: str = None,
    ):
        # The zone ID of the production site. In non-cloud-to-Alibaba Cloud (onpremise2cloud) scenarios, the production site may not have a zone ID.
        self.primary_zone_id = primary_zone_id
        # The zone ID of the disaster recovery site.
        # 
        # This parameter is required.
        self.secondary_zone_id = secondary_zone_id
        # The ID of the site pair.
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
        if self.primary_zone_id is not None:
            result['PrimaryZoneId'] = self.primary_zone_id

        if self.secondary_zone_id is not None:
            result['SecondaryZoneId'] = self.secondary_zone_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PrimaryZoneId') is not None:
            self.primary_zone_id = m.get('PrimaryZoneId')

        if m.get('SecondaryZoneId') is not None:
            self.secondary_zone_id = m.get('SecondaryZoneId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        return self

