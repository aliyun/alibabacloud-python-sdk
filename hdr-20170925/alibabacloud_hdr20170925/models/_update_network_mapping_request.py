# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateNetworkMappingRequest(DaraModel):
    def __init__(
        self,
        dr_infrastructure_id: str = None,
        network_mapping_id: str = None,
        primary_network_id: str = None,
        product_infrastructure_id: str = None,
        secondary_network_id: str = None,
        site_pair_id: str = None,
        site_scope_type: str = None,
    ):
        # The ID of the disaster recovery site infrastructure. Used for non-cloud disaster recovery.
        self.dr_infrastructure_id = dr_infrastructure_id
        # The network mapping ID.
        # 
        # This parameter is required.
        self.network_mapping_id = network_mapping_id
        # The vSwitch ID of the production site.
        # 
        # This parameter is required.
        self.primary_network_id = primary_network_id
        # The ID of the production site infrastructure. Used for non-cloud disaster recovery.
        self.product_infrastructure_id = product_infrastructure_id
        # The vSwitch ID of the disaster recovery site.
        # 
        # This parameter is required.
        self.secondary_network_id = secondary_network_id
        # The site pair ID.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id
        # The resource mapping type. Valid values:
        # - DR: production to disaster recovery
        # - DRILL: production to drill
        # - PRODUCT: non-cloud to Alibaba Cloud
        # Default value: DR.
        self.site_scope_type = site_scope_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dr_infrastructure_id is not None:
            result['DrInfrastructureId'] = self.dr_infrastructure_id

        if self.network_mapping_id is not None:
            result['NetworkMappingId'] = self.network_mapping_id

        if self.primary_network_id is not None:
            result['PrimaryNetworkId'] = self.primary_network_id

        if self.product_infrastructure_id is not None:
            result['ProductInfrastructureId'] = self.product_infrastructure_id

        if self.secondary_network_id is not None:
            result['SecondaryNetworkId'] = self.secondary_network_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_scope_type is not None:
            result['SiteScopeType'] = self.site_scope_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DrInfrastructureId') is not None:
            self.dr_infrastructure_id = m.get('DrInfrastructureId')

        if m.get('NetworkMappingId') is not None:
            self.network_mapping_id = m.get('NetworkMappingId')

        if m.get('PrimaryNetworkId') is not None:
            self.primary_network_id = m.get('PrimaryNetworkId')

        if m.get('ProductInfrastructureId') is not None:
            self.product_infrastructure_id = m.get('ProductInfrastructureId')

        if m.get('SecondaryNetworkId') is not None:
            self.secondary_network_id = m.get('SecondaryNetworkId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SiteScopeType') is not None:
            self.site_scope_type = m.get('SiteScopeType')

        return self

