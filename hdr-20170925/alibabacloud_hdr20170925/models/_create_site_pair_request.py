# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSitePairRequest(DaraModel):
    def __init__(
        self,
        primary_site_name: str = None,
        primary_site_region_id: str = None,
        primary_site_type: str = None,
        primary_site_vpc_id: str = None,
        primary_site_zone_id: str = None,
        secondary_site_name: str = None,
        secondary_site_region_id: str = None,
        secondary_site_type: str = None,
        secondary_site_vpc_id: str = None,
        secondary_site_zone_id: str = None,
        security_token: str = None,
        site_pair_type: str = None,
    ):
        # The name of the primary site.
        self.primary_site_name = primary_site_name
        # The region ID of the primary site.
        self.primary_site_region_id = primary_site_region_id
        # The type of the primary site.
        self.primary_site_type = primary_site_type
        # The VPC ID of the primary site.
        self.primary_site_vpc_id = primary_site_vpc_id
        # The zone ID of the primary site. This parameter is valid only when the site pair type is cross-zone disaster recovery.
        self.primary_site_zone_id = primary_site_zone_id
        # The name of the secondary site.
        self.secondary_site_name = secondary_site_name
        # The region ID of the secondary site.
        self.secondary_site_region_id = secondary_site_region_id
        # The type of the secondary site.
        self.secondary_site_type = secondary_site_type
        # The VPC ID of the secondary site.
        self.secondary_site_vpc_id = secondary_site_vpc_id
        # The zone ID of the secondary site. This parameter is valid only when the site pair type is cross-zone disaster recovery.
        self.secondary_site_zone_id = secondary_site_zone_id
        self.security_token = security_token
        # The site pair type.
        self.site_pair_type = site_pair_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.primary_site_name is not None:
            result['PrimarySiteName'] = self.primary_site_name

        if self.primary_site_region_id is not None:
            result['PrimarySiteRegionId'] = self.primary_site_region_id

        if self.primary_site_type is not None:
            result['PrimarySiteType'] = self.primary_site_type

        if self.primary_site_vpc_id is not None:
            result['PrimarySiteVpcId'] = self.primary_site_vpc_id

        if self.primary_site_zone_id is not None:
            result['PrimarySiteZoneId'] = self.primary_site_zone_id

        if self.secondary_site_name is not None:
            result['SecondarySiteName'] = self.secondary_site_name

        if self.secondary_site_region_id is not None:
            result['SecondarySiteRegionId'] = self.secondary_site_region_id

        if self.secondary_site_type is not None:
            result['SecondarySiteType'] = self.secondary_site_type

        if self.secondary_site_vpc_id is not None:
            result['SecondarySiteVpcId'] = self.secondary_site_vpc_id

        if self.secondary_site_zone_id is not None:
            result['SecondarySiteZoneId'] = self.secondary_site_zone_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.site_pair_type is not None:
            result['SitePairType'] = self.site_pair_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PrimarySiteName') is not None:
            self.primary_site_name = m.get('PrimarySiteName')

        if m.get('PrimarySiteRegionId') is not None:
            self.primary_site_region_id = m.get('PrimarySiteRegionId')

        if m.get('PrimarySiteType') is not None:
            self.primary_site_type = m.get('PrimarySiteType')

        if m.get('PrimarySiteVpcId') is not None:
            self.primary_site_vpc_id = m.get('PrimarySiteVpcId')

        if m.get('PrimarySiteZoneId') is not None:
            self.primary_site_zone_id = m.get('PrimarySiteZoneId')

        if m.get('SecondarySiteName') is not None:
            self.secondary_site_name = m.get('SecondarySiteName')

        if m.get('SecondarySiteRegionId') is not None:
            self.secondary_site_region_id = m.get('SecondarySiteRegionId')

        if m.get('SecondarySiteType') is not None:
            self.secondary_site_type = m.get('SecondarySiteType')

        if m.get('SecondarySiteVpcId') is not None:
            self.secondary_site_vpc_id = m.get('SecondarySiteVpcId')

        if m.get('SecondarySiteZoneId') is not None:
            self.secondary_site_zone_id = m.get('SecondarySiteZoneId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('SitePairType') is not None:
            self.site_pair_type = m.get('SitePairType')

        return self

