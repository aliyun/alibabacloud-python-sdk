# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeZoneMappingsRequest(DaraModel):
    def __init__(
        self,
        site_pair_id: str = None,
        site_scope_type: str = None,
        zone_mapping_id: str = None,
    ):
        # The ID of the site pair.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id
        # The resource mapping type. Valid values: DR: production to disaster recovery. DRILL: production to drill. PRODUCT: non-cloud to Alibaba Cloud. Default value: DR.
        self.site_scope_type = site_scope_type
        # The ID of the zone mapping.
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

        if self.site_scope_type is not None:
            result['SiteScopeType'] = self.site_scope_type

        if self.zone_mapping_id is not None:
            result['ZoneMappingId'] = self.zone_mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SiteScopeType') is not None:
            self.site_scope_type = m.get('SiteScopeType')

        if m.get('ZoneMappingId') is not None:
            self.zone_mapping_id = m.get('ZoneMappingId')

        return self

