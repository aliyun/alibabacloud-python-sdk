# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDrSitePairRequest(DaraModel):
    def __init__(
        self,
        auto_create_dr_vpc: bool = None,
        primary_site_cloud_id: str = None,
        primary_site_name: str = None,
        primary_site_region_id: str = None,
        primary_site_type: str = None,
        primary_site_vpc_id: str = None,
        primary_site_zone_id: str = None,
        replication_type: str = None,
        secondary_site_cloud_id: str = None,
        secondary_site_name: str = None,
        secondary_site_region_id: str = None,
        secondary_site_type: str = None,
        secondary_site_vpc_id: str = None,
        secondary_site_zone_id: str = None,
        site_pair_type: str = None,
    ):
        # Specifies whether to automatically create a VPC. This feature is not yet available.
        self.auto_create_dr_vpc = auto_create_dr_vpc
        # The ID of the primary cloud.
        self.primary_site_cloud_id = primary_site_cloud_id
        # The name of the primary site.
        # 
        # This parameter is required.
        self.primary_site_name = primary_site_name
        # The region of the primary site.
        self.primary_site_region_id = primary_site_region_id
        # The type of the primary site. Valid values:
        # - cloud: Cloud.
        # - on_premise: On-premises data center.
        # 
        # This parameter is required.
        self.primary_site_type = primary_site_type
        # The VPC ID of the primary site.
        self.primary_site_vpc_id = primary_site_vpc_id
        # The zone ID of the primary site.
        self.primary_site_zone_id = primary_site_zone_id
        # The replication technology type. Valid values:
        # - hdr_ebs: Cloud disk asynchronous replication disaster recovery.
        # - hdr_cdp: Continuous replication disaster recovery.
        # 
        # This parameter is required.
        self.replication_type = replication_type
        # The ID of the secondary cloud.
        self.secondary_site_cloud_id = secondary_site_cloud_id
        # The name of the secondary site.
        # 
        # This parameter is required.
        self.secondary_site_name = secondary_site_name
        # The region of the secondary site.
        # 
        # This parameter is required.
        self.secondary_site_region_id = secondary_site_region_id
        # The type of the secondary site. Valid values:
        # - cloud: Cloud.
        # - on_premise: On-premises data center.
        self.secondary_site_type = secondary_site_type
        # The VPC ID of the secondary site.
        self.secondary_site_vpc_id = secondary_site_vpc_id
        # The zone ID of the secondary site.
        self.secondary_site_zone_id = secondary_site_zone_id
        # The disaster recovery type. Valid values:
        # - zone2zone: Cross-zone disaster recovery.
        # - cloud2cloud: Cross-region disaster recovery.
        # - cross2cloud: Cross-cloud disaster recovery.
        # - onpremise2cloud: On-premises to Alibaba Cloud disaster recovery.
        # 
        # This parameter is required.
        self.site_pair_type = site_pair_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_create_dr_vpc is not None:
            result['AutoCreateDrVpc'] = self.auto_create_dr_vpc

        if self.primary_site_cloud_id is not None:
            result['PrimarySiteCloudId'] = self.primary_site_cloud_id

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

        if self.replication_type is not None:
            result['ReplicationType'] = self.replication_type

        if self.secondary_site_cloud_id is not None:
            result['SecondarySiteCloudId'] = self.secondary_site_cloud_id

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

        if self.site_pair_type is not None:
            result['SitePairType'] = self.site_pair_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoCreateDrVpc') is not None:
            self.auto_create_dr_vpc = m.get('AutoCreateDrVpc')

        if m.get('PrimarySiteCloudId') is not None:
            self.primary_site_cloud_id = m.get('PrimarySiteCloudId')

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

        if m.get('ReplicationType') is not None:
            self.replication_type = m.get('ReplicationType')

        if m.get('SecondarySiteCloudId') is not None:
            self.secondary_site_cloud_id = m.get('SecondarySiteCloudId')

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

        if m.get('SitePairType') is not None:
            self.site_pair_type = m.get('SitePairType')

        return self

