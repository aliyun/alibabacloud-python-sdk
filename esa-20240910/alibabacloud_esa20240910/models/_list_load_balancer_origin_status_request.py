# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListLoadBalancerOriginStatusRequest(DaraModel):
    def __init__(
        self,
        load_balancer_ids: str = None,
        pool_type: str = None,
        site_id: int = None,
    ):
        # The load balancing instance IDs. To query multiple load balancing instances, separate the IDs with commas. You can specify up to 100 load balancing instance IDs in a single request. You can invoke the [ListLoadBalancers](https://help.aliyun.com/document_detail/2868897.html) operation to obtain the load balancing instance IDs.
        # 
        # This parameter is required.
        self.load_balancer_ids = load_balancer_ids
        # The type of the origin IPAM pool. Various origin IPAM pools are configured under the load balancing instance, such as the default IPAM pool, fallback IPAM pool, and primary region IPAM pool. Only the status of origin servers in the default IPAM pool affects the status of the load balancing instance itself. If you set this parameter to default_pool, only the status of origin servers in the default origin IPAM pool under the load balancing instance is queried.
        self.pool_type = pool_type
        # The site ID.
        # 
        # This parameter is required.
        self.site_id = site_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.load_balancer_ids is not None:
            result['LoadBalancerIds'] = self.load_balancer_ids

        if self.pool_type is not None:
            result['PoolType'] = self.pool_type

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LoadBalancerIds') is not None:
            self.load_balancer_ids = m.get('LoadBalancerIds')

        if m.get('PoolType') is not None:
            self.pool_type = m.get('PoolType')

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        return self

