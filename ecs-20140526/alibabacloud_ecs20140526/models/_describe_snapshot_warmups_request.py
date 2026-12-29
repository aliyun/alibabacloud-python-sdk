# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeSnapshotWarmupsRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        region_id: str = None,
        resource_owner_id: int = None,
        snapshot_id: List[str] = None,
        status: str = None,
        zone_id: List[str] = None,
    ):
        # The maximum number of entries per page in a paging query. Maximum value: 100. 
        # 
        # Default value: 
        # - If you do not specify a value in the Settings or the specified value is less than 10, the default value is 10. 
        # - If the specified value in the Settings is greater than 100, the default value is 100.
        self.max_results = max_results
        # The query token. Set the value to the `NextToken` value returned from the previous API call.
        self.next_token = next_token
        # The region ID. You can call the [DescribeRegions](https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-describeregions) operation to query the most recent region list.
        # 
        # This parameter is required.
        self.region_id = region_id
        self.resource_owner_id = resource_owner_id
        # The IDs of the snapshots. The array length ranges from 1 to 10.
        self.snapshot_id = snapshot_id
        # The prefetch status. Valid values:
        # - Enabling: The prefetch is being enabled.
        # - Progressing: The prefetch is in progress.
        # - Enabled: The prefetch is completed.
        # - Disabling: The prefetch is being disabled.
        # - Disabled: The prefetch is disabled.
        self.status = status
        # The IDs of the zones. The array length ranges from 1 to 10.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.status is not None:
            result['Status'] = self.status

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

