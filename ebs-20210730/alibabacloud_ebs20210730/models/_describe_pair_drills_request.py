# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePairDrillsRequest(DaraModel):
    def __init__(
        self,
        drill_id: str = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        pair_id: str = None,
        region_id: str = None,
    ):
        # The drill ID.
        self.drill_id = drill_id
        # The maximum number of entries to return in the current call. This parameter can be used together with the NextToken parameter.
        # 
        # Valid values: 1 to 500.
        # 
        # Default value: 10.
        self.max_results = max_results
        # The query token. The value is the NextToken parameter value returned by the previous call to this operation. You do not need to specify this parameter for the first call. If NextToken is specified, the PageSize and PageNumber request parameters become invalid, and the TotalCount value in the response data is invalid.
        self.next_token = next_token
        # The page number for a paging query.
        self.page_number = page_number
        # The number of rows per page for a paging query. Valid values: 1 to 100.
        self.page_size = page_size
        # The replication pair ID. You can call the [DescribeDiskReplicaPairs](https://help.aliyun.com/document_detail/354206.html) operation to query the list of asynchronous replication pairs and obtain the replication pair ID.
        # 
        # This parameter is required.
        self.pair_id = pair_id
        # The region ID of the primary or secondary disk in the asynchronous replication pair. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/354276.html) operation to query the regions that support the asynchronous replication feature.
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
        if self.drill_id is not None:
            result['DrillId'] = self.drill_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.pair_id is not None:
            result['PairId'] = self.pair_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DrillId') is not None:
            self.drill_id = m.get('DrillId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PairId') is not None:
            self.pair_id = m.get('PairId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

