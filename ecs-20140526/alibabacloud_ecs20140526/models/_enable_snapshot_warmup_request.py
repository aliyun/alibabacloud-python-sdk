# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EnableSnapshotWarmupRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        max_concurrency_create_disk_count: int = None,
        region_id: str = None,
        resource_owner_id: int = None,
        retention_hours: int = None,
        snapshot_id: str = None,
        zone_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must make sure that it is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length. For more information, see [How to ensure idempotence](https://www.alibabacloud.com/help/en/ecs/developer-reference/how-to-ensure-idempotence).
        self.client_token = client_token
        # The maximum number of disks with lossless performance that can be concurrently created from a prefetched snapshot at a time.
        # 
        # Disks created within the specified limit have lossless data loading performance. Disks created beyond this limit do not benefit from the performance improvements provided by prefetching.
        # 
        # Valid values: 100 to 10000. The value must be a multiple of 100.
        # 
        # Default value: 100.
        # 
        # > This quota is automatically restored after it is consumed.
        self.max_concurrency_create_disk_count = max_concurrency_create_disk_count
        # The region ID. You can call the [DescribeRegions](https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-describeregions) operation to query the most recent region list.
        # 
        # This parameter is required.
        self.region_id = region_id
        self.resource_owner_id = resource_owner_id
        # The validity period of snapshot prefetching. Unit: hours. The value cannot exceed the retention period of the snapshot.
        # 
        # Default value: 1.
        self.retention_hours = retention_hours
        # The snapshot ID.
        # 
        # This parameter is required.
        self.snapshot_id = snapshot_id
        # The zone ID.
        # 
        # This parameter is required.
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

        if self.max_concurrency_create_disk_count is not None:
            result['MaxConcurrencyCreateDiskCount'] = self.max_concurrency_create_disk_count

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.retention_hours is not None:
            result['RetentionHours'] = self.retention_hours

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('MaxConcurrencyCreateDiskCount') is not None:
            self.max_concurrency_create_disk_count = m.get('MaxConcurrencyCreateDiskCount')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('RetentionHours') is not None:
            self.retention_hours = m.get('RetentionHours')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

