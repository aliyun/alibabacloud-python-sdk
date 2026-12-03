# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateNetworkMappingRequest(DaraModel):
    def __init__(
        self,
        primary_infrastructure_id: str = None,
        primary_network_id: str = None,
        secondary_infrastructure_id: str = None,
        secondary_network_id: str = None,
        site_pair_id: str = None,
        site_scope_type: str = None,
        zone_mapping_id: str = None,
    ):
        # The ID of the production site infrastructure. Used for non-cloud disaster recovery.
        self.primary_infrastructure_id = primary_infrastructure_id
        # The ID of the production site vSwitch.
        self.primary_network_id = primary_network_id
        # The ID of the disaster recovery site infrastructure. Used for non-cloud disaster recovery.
        self.secondary_infrastructure_id = secondary_infrastructure_id
        # The ID of the disaster recovery site vSwitch.
        self.secondary_network_id = secondary_network_id
        # The ID of the site pair.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id
        # The resource mapping type. Valid values: DR: from production to disaster recovery; DRILL: from production to drill; PRODUCT: from non-cloud to Alibaba Cloud. Default value: DR.
        self.site_scope_type = site_scope_type
        # The ID of the zone mapping to which the network mapping belongs. A vSwitch mapping must belong to an existing zone mapping.
        self.zone_mapping_id = zone_mapping_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.primary_infrastructure_id is not None:
            result['PrimaryInfrastructureId'] = self.primary_infrastructure_id

        if self.primary_network_id is not None:
            result['PrimaryNetworkId'] = self.primary_network_id

        if self.secondary_infrastructure_id is not None:
            result['SecondaryInfrastructureId'] = self.secondary_infrastructure_id

        if self.secondary_network_id is not None:
            result['SecondaryNetworkId'] = self.secondary_network_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_scope_type is not None:
            result['SiteScopeType'] = self.site_scope_type

        if self.zone_mapping_id is not None:
            result['ZoneMappingId'] = self.zone_mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PrimaryInfrastructureId') is not None:
            self.primary_infrastructure_id = m.get('PrimaryInfrastructureId')

        if m.get('PrimaryNetworkId') is not None:
            self.primary_network_id = m.get('PrimaryNetworkId')

        if m.get('SecondaryInfrastructureId') is not None:
            self.secondary_infrastructure_id = m.get('SecondaryInfrastructureId')

        if m.get('SecondaryNetworkId') is not None:
            self.secondary_network_id = m.get('SecondaryNetworkId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SiteScopeType') is not None:
            self.site_scope_type = m.get('SiteScopeType')

        if m.get('ZoneMappingId') is not None:
            self.zone_mapping_id = m.get('ZoneMappingId')

        return self

