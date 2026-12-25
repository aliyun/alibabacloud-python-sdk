# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_kvcachestore20260617 import models as main_models
from darabonba.model import DaraModel

class ListPoolsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        page_total: int = None,
        pools: List[main_models.ListPoolsResponseBodyPools] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The maximum number of entries returned for a single pagination request.
        self.max_results = max_results
        # The cursor for the next page. This parameter is empty when no more data is available. This parameter is returned for cursor-based and default pagination, but is not returned when PageNumber and PageSize are explicitly specified.
        self.next_token = next_token
        # The current page number. This parameter is valid only when page number-based pagination is used.
        self.page_number = page_number
        # The number of entries per page. This parameter is valid only when page number-based pagination is used.
        self.page_size = page_size
        # The total number of pages. This parameter is returned only when page number-based pagination is used.
        self.page_total = page_total
        # The list of pools.
        self.pools = pools
        # The request ID.
        self.request_id = request_id
        # The total number of pools. This parameter is returned only when page number-based pagination is used or no pagination parameters are specified. The value is -1 when cursor-based pagination is used.
        self.total_count = total_count

    def validate(self):
        if self.pools:
            for v1 in self.pools:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.page_total is not None:
            result['PageTotal'] = self.page_total

        result['Pools'] = []
        if self.pools is not None:
            for k1 in self.pools:
                result['Pools'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PageTotal') is not None:
            self.page_total = m.get('PageTotal')

        self.pools = []
        if m.get('Pools') is not None:
            for k1 in m.get('Pools'):
                temp_model = main_models.ListPoolsResponseBodyPools()
                self.pools.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListPoolsResponseBodyPools(DaraModel):
    def __init__(
        self,
        access_endpoint: str = None,
        create_time: str = None,
        description: str = None,
        name: str = None,
        pool_id: str = None,
        region_id: str = None,
        status: str = None,
        zone_id: str = None,
    ):
        # The access endpoint, which is the user-side endpoint domain name. This parameter is returned only when the access link is active.
        self.access_endpoint = access_endpoint
        # The creation time in ISO 8601 format.
        self.create_time = create_time
        # The pool description.
        self.description = description
        # The pool name.
        self.name = name
        # Pool ID
        self.pool_id = pool_id
        # The region ID.
        self.region_id = region_id
        # The pool status. Valid values: Creating, Created, Stopping, Stopped, Resuming, and Deleting.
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
        if self.access_endpoint is not None:
            result['AccessEndpoint'] = self.access_endpoint

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.pool_id is not None:
            result['PoolId'] = self.pool_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.status is not None:
            result['Status'] = self.status

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessEndpoint') is not None:
            self.access_endpoint = m.get('AccessEndpoint')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

