# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeZonesRequest(DaraModel):
    def __init__(
        self,
        cross_region: bool = None,
        cross_region_side: str = None,
        region_id: str = None,
        service_resource_type: str = None,
    ):
        # Specifies whether this is a cross-region scenario. Default value: false.
        # 
        # Set CrossRegion to true and use it together with CrossRegionSide in the following scenarios:
        # - **As a service consumer**: You need to create a cross-region endpoint to connect to an endpoint service in another region. To query the zones in the current region that support cross-region endpoints, set CrossRegion to true and CrossRegionSide to Endpoint.
        # 
        # - **As a service provider**: You need to share an endpoint service across regions with service consumers in other regions. To query the zones in the current region that support cross-region sharing, set CrossRegion to true and CrossRegionSide to EndpointService.
        self.cross_region = cross_region
        # Specifies whether to query the zone active status for the initiator side or the service side in a cross-region connection. Valid values:
        # - **Endpoint** (default): endpoint.
        # - **EndpointService**: endpoint service.
        # 
        # > This parameter takes effect only when CrossRegion is set to true.
        self.cross_region_side = cross_region_side
        # The region ID of the zones. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/120468.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The zone active status of PrivateLink in a region depends on the EPS resource type. You can specify the EPS resource type when querying the list of zones supported by PrivateLink. Valid values:
        # 
        # - **slb** (default): the EPS resource type is Classic Load Balancing (CLB).
        # - **alb**: the EPS resource type is Application Load Balancing (ALB).
        # - **nlb**: the EPS resource type is Network Load Balancing (NLB).
        # - **gwlb**: the EPS resource type is Gateway Load Balancer (GWLB).
        self.service_resource_type = service_resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cross_region is not None:
            result['CrossRegion'] = self.cross_region

        if self.cross_region_side is not None:
            result['CrossRegionSide'] = self.cross_region_side

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.service_resource_type is not None:
            result['ServiceResourceType'] = self.service_resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CrossRegion') is not None:
            self.cross_region = m.get('CrossRegion')

        if m.get('CrossRegionSide') is not None:
            self.cross_region_side = m.get('CrossRegionSide')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ServiceResourceType') is not None:
            self.service_resource_type = m.get('ServiceResourceType')

        return self

