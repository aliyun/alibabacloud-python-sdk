# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRegionsRequest(DaraModel):
    def __init__(
        self,
        region_id: str = None,
        service_resource_type: str = None,
    ):
        # The region ID.
        self.region_id = region_id
        # The EPS resource type. The regions supported by PrivateLink vary based on the EPS resource type. You can specify an EPS resource type when you query the regions supported by PrivateLink. Valid values:
        # 
        # - **slb** (default): Classic Load Balancer (CLB) for load balancing.
        # - **alb**: Application Load Balancer (ALB) for load balancing.
        # - **nlb**: Network Load Balancer (NLB) for load balancing.
        # - **gwlb**: Gateway Load Balancer (GWLB) for load balancing.
        # 
        # - **ALL**: All the preceding EPS resource types.
        self.service_resource_type = service_resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.service_resource_type is not None:
            result['ServiceResourceType'] = self.service_resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ServiceResourceType') is not None:
            self.service_resource_type = m.get('ServiceResourceType')

        return self

