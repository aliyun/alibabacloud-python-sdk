# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteNetworkMappingRequest(DaraModel):
    def __init__(
        self,
        network_mapping_id: str = None,
        site_pair_id: str = None,
        site_scope_type: str = None,
    ):
        # The network mapping ID.
        self.network_mapping_id = network_mapping_id
        # The site pair ID.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id
        # The resource mapping type. Valid values:
        # - DR: Production to disaster recovery.
        # - DRILL: Production to drill.
        # - PRODUCT: Non-cloud to Alibaba Cloud.
        # Default value: DR.
        self.site_scope_type = site_scope_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.network_mapping_id is not None:
            result['NetworkMappingId'] = self.network_mapping_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_scope_type is not None:
            result['SiteScopeType'] = self.site_scope_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NetworkMappingId') is not None:
            self.network_mapping_id = m.get('NetworkMappingId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SiteScopeType') is not None:
            self.site_scope_type = m.get('SiteScopeType')

        return self

