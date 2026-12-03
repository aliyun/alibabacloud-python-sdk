# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateProtectionGroupRequest(DaraModel):
    def __init__(
        self,
        dr_storage_set_id: str = None,
        name: str = None,
        primary_infrastructure_id: str = None,
        primary_zone_id: str = None,
        product_storage_set_id: str = None,
        replica_bandwidth: int = None,
        rpo: int = None,
        secondary_infrastructure_id: str = None,
        secondary_zone_id: str = None,
        site_pair_id: str = None,
    ):
        # The storage set ID of the disaster recovery site.
        self.dr_storage_set_id = dr_storage_set_id
        # The name of the protection group. The name must be 2 to 128 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The infrastructure ID of the production site. Used for non-cloud disaster recovery.
        self.primary_infrastructure_id = primary_infrastructure_id
        # The zone ID of the production site.
        # 
        # This parameter is required.
        self.primary_zone_id = primary_zone_id
        # The storage set ID of the production site.
        self.product_storage_set_id = product_storage_set_id
        # The maximum replication bandwidth, in Mbit/s. Valid values: 80 to 640. The value must be a multiple of 8. Default value: 640.
        self.replica_bandwidth = replica_bandwidth
        # The desired Recovery Point Objective (RPO) of the protection group, in seconds. Valid values: 120 to 604800. Default value: 900.
        self.rpo = rpo
        # The infrastructure ID of the disaster recovery site. Used for non-cloud disaster recovery.
        self.secondary_infrastructure_id = secondary_infrastructure_id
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
        if self.dr_storage_set_id is not None:
            result['DrStorageSetId'] = self.dr_storage_set_id

        if self.name is not None:
            result['Name'] = self.name

        if self.primary_infrastructure_id is not None:
            result['PrimaryInfrastructureId'] = self.primary_infrastructure_id

        if self.primary_zone_id is not None:
            result['PrimaryZoneId'] = self.primary_zone_id

        if self.product_storage_set_id is not None:
            result['ProductStorageSetId'] = self.product_storage_set_id

        if self.replica_bandwidth is not None:
            result['ReplicaBandwidth'] = self.replica_bandwidth

        if self.rpo is not None:
            result['Rpo'] = self.rpo

        if self.secondary_infrastructure_id is not None:
            result['SecondaryInfrastructureId'] = self.secondary_infrastructure_id

        if self.secondary_zone_id is not None:
            result['SecondaryZoneId'] = self.secondary_zone_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DrStorageSetId') is not None:
            self.dr_storage_set_id = m.get('DrStorageSetId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PrimaryInfrastructureId') is not None:
            self.primary_infrastructure_id = m.get('PrimaryInfrastructureId')

        if m.get('PrimaryZoneId') is not None:
            self.primary_zone_id = m.get('PrimaryZoneId')

        if m.get('ProductStorageSetId') is not None:
            self.product_storage_set_id = m.get('ProductStorageSetId')

        if m.get('ReplicaBandwidth') is not None:
            self.replica_bandwidth = m.get('ReplicaBandwidth')

        if m.get('Rpo') is not None:
            self.rpo = m.get('Rpo')

        if m.get('SecondaryInfrastructureId') is not None:
            self.secondary_infrastructure_id = m.get('SecondaryInfrastructureId')

        if m.get('SecondaryZoneId') is not None:
            self.secondary_zone_id = m.get('SecondaryZoneId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        return self

