# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeletePoolRequest(DaraModel):
    def __init__(
        self,
        pool_id: str = None,
        region_id: str = None,
    ):
        # Pool ID to be deleted.
        # 
        # This parameter is required.
        self.pool_id = pool_id
        # Region ID.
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

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

