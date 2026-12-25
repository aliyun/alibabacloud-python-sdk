# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AddPoolEndpointServiceWhitelistUidsRequest(DaraModel):
    def __init__(
        self,
        endpoint_service_whitelist_uids: List[str] = None,
        pool_id: str = None,
        region_id: str = None,
    ):
        # The list of user account UIDs to add to the endpoint service whitelist. You can specify up to 19 UIDs, and the total number of UIDs in the whitelist cannot exceed 19 after you deduplicate and merge them. This operation uses append semantics (not overwrite): UIDs that are already in the whitelist are idempotently skipped. For cross-account access, add the UID of the target computing account. After the configuration takes effect, the user account can create an endpoint for this pool. The acceptance is returned via synchronization, and the actual effect converges through asynchronous orchestration.
        # 
        # This parameter is required.
        self.endpoint_service_whitelist_uids = endpoint_service_whitelist_uids
        # The ID of the pool to which you want to add the whitelist.
        # 
        # This parameter is required.
        self.pool_id = pool_id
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
        if self.endpoint_service_whitelist_uids is not None:
            result['EndpointServiceWhitelistUids'] = self.endpoint_service_whitelist_uids

        if self.pool_id is not None:
            result['PoolId'] = self.pool_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndpointServiceWhitelistUids') is not None:
            self.endpoint_service_whitelist_uids = m.get('EndpointServiceWhitelistUids')

        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

