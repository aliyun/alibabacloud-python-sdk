# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListDiskPoolsRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        disk_pool_ids: List[str] = None,
        disk_pool_name: str = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        status: List[str] = None,
        zone_id: str = None,
    ):
        # The client token, which is a string used as an identifier for the client request.
        self.client_token = client_token
        # The IDs of the DiskPool instances.
        self.disk_pool_ids = disk_pool_ids
        # The name of the DiskPool.
        self.disk_pool_name = disk_pool_name
        # The maximum number of results to return for a token-based query.
        self.max_results = max_results
        # The query token. The value is the NextToken value returned by the previous API call.
        self.next_token = next_token
        # The page number.
        self.page_number = page_number
        # The paging settings for the number of entries per page in a paged query.
        self.page_size = page_size
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The statuses of the DiskPool instances.
        self.status = status
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.disk_pool_ids is not None:
            result['DiskPoolIds'] = self.disk_pool_ids

        if self.disk_pool_name is not None:
            result['DiskPoolName'] = self.disk_pool_name

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.status is not None:
            result['Status'] = self.status

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DiskPoolIds') is not None:
            self.disk_pool_ids = m.get('DiskPoolIds')

        if m.get('DiskPoolName') is not None:
            self.disk_pool_name = m.get('DiskPoolName')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

