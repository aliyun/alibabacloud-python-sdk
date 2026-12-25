# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteEndpointRequest(DaraModel):
    def __init__(
        self,
        pool_id: str = None,
        privatelink_endpoint_id: str = None,
        region_id: str = None,
    ):
        # The pool ID.
        # 
        # This parameter is required.
        self.pool_id = pool_id
        # The user-side PrivateLink endpoint ID. If this parameter is omitted, the latest record in the pool is located, including deleted records. An idempotent success response is returned for already deleted records. This covers scenarios where creation failed and no ID was generated.
        self.privatelink_endpoint_id = privatelink_endpoint_id
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pool_id is not None:
            result['PoolId'] = self.pool_id

        if self.privatelink_endpoint_id is not None:
            result['PrivatelinkEndpointId'] = self.privatelink_endpoint_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('PrivatelinkEndpointId') is not None:
            self.privatelink_endpoint_id = m.get('PrivatelinkEndpointId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

