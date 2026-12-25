# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewaysRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        resource_region_id: str = None,
        security_token: str = None,
        storage_bundle_id: str = None,
    ):
        # The page number of the gateway list.
        # 
        # - Starting value: 1.
        # 
        # - Default value: 1.
        self.page_number = page_number
        # The number of entries per page in a paging query.
        # 
        # - Maximum value: 50.
        # 
        # - Default value: 10.
        self.page_size = page_size
        # The region ID of the resource.
        self.resource_region_id = resource_region_id
        self.security_token = security_token
        # The ID of the gateway cluster.
        # >
        # > - If you do not specify ResourceRegionId, you must specify this parameter.
        self.storage_bundle_id = storage_bundle_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_region_id is not None:
            result['ResourceRegionId'] = self.resource_region_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceRegionId') is not None:
            self.resource_region_id = m.get('ResourceRegionId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        return self

