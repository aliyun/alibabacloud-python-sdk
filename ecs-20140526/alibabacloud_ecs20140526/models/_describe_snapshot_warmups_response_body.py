# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecs20140526 import models as main_models
from darabonba.model import DaraModel

class DescribeSnapshotWarmupsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        snapshot_warmups: List[main_models.DescribeSnapshotWarmupsResponseBodySnapshotWarmups] = None,
    ):
        # The maximum number of entries per page in a paging query.
        self.max_results = max_results
        # The query token. Set the value to the `NextToken` value returned from the previous API call.
        self.next_token = next_token
        # The ID of the request.
        self.request_id = request_id
        # The snapshot prefetch information.
        self.snapshot_warmups = snapshot_warmups

    def validate(self):
        if self.snapshot_warmups:
            for v1 in self.snapshot_warmups:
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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['SnapshotWarmups'] = []
        if self.snapshot_warmups is not None:
            for k1 in self.snapshot_warmups:
                result['SnapshotWarmups'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.snapshot_warmups = []
        if m.get('SnapshotWarmups') is not None:
            for k1 in m.get('SnapshotWarmups'):
                temp_model = main_models.DescribeSnapshotWarmupsResponseBodySnapshotWarmups()
                self.snapshot_warmups.append(temp_model.from_map(k1))

        return self

class DescribeSnapshotWarmupsResponseBodySnapshotWarmups(DaraModel):
    def __init__(
        self,
        available_performance_preserved_count: int = None,
        disabled_time: str = None,
        disabling_time: str = None,
        enabled_time: str = None,
        enabling_time: str = None,
        max_concurrency_create_disk_count: int = None,
        retention_hours: int = None,
        snapshot_id: str = None,
        status: str = None,
        zone_id: str = None,
    ):
        # The number of performance-preserved disks that can be concurrently created from the prefetched snapshot in a single operation.
        self.available_performance_preserved_count = available_performance_preserved_count
        # The time when the prefetch disabling was completed. The time is displayed in the yyyy-MM-ddTHH:mm:ssZ format in accordance with the [ISO 8601](https://www.alibabacloud.com/help/en/ecs/developer-reference/iso-8601-time-format) standard. The time is in UTC.
        self.disabled_time = disabled_time
        # The time when the prefetch disabling started. The time is displayed in the yyyy-MM-ddTHH:mm:ssZ format in accordance with the [ISO 8601](https://www.alibabacloud.com/help/en/ecs/developer-reference/iso-8601-time-format) standard. The time is in UTC.
        self.disabling_time = disabling_time
        # The time when the prefetch was completed. The time is displayed in the yyyy-MM-ddTHH:mm:ssZ format in accordance with the [ISO 8601](https://www.alibabacloud.com/help/en/ecs/developer-reference/iso-8601-time-format) standard. The time is in UTC.
        self.enabled_time = enabled_time
        # The time when the prefetch was enabled. The time is displayed in the yyyy-MM-ddTHH:mm:ssZ format in accordance with the [ISO 8601](https://www.alibabacloud.com/help/en/ecs/developer-reference/iso-8601-time-format) standard. The time is in UTC.
        self.enabling_time = enabling_time
        # The maximum number of performance-preserved disks that can be concurrently created from the prefetched snapshot in a single operation.
        self.max_concurrency_create_disk_count = max_concurrency_create_disk_count
        # The retention period of the snapshot prefetch.
        self.retention_hours = retention_hours
        # The ID of the snapshot.
        self.snapshot_id = snapshot_id
        # The prefetch status.
        self.status = status
        # The ID of the zone.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available_performance_preserved_count is not None:
            result['AvailablePerformancePreservedCount'] = self.available_performance_preserved_count

        if self.disabled_time is not None:
            result['DisabledTime'] = self.disabled_time

        if self.disabling_time is not None:
            result['DisablingTime'] = self.disabling_time

        if self.enabled_time is not None:
            result['EnabledTime'] = self.enabled_time

        if self.enabling_time is not None:
            result['EnablingTime'] = self.enabling_time

        if self.max_concurrency_create_disk_count is not None:
            result['MaxConcurrencyCreateDiskCount'] = self.max_concurrency_create_disk_count

        if self.retention_hours is not None:
            result['RetentionHours'] = self.retention_hours

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.status is not None:
            result['Status'] = self.status

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AvailablePerformancePreservedCount') is not None:
            self.available_performance_preserved_count = m.get('AvailablePerformancePreservedCount')

        if m.get('DisabledTime') is not None:
            self.disabled_time = m.get('DisabledTime')

        if m.get('DisablingTime') is not None:
            self.disabling_time = m.get('DisablingTime')

        if m.get('EnabledTime') is not None:
            self.enabled_time = m.get('EnabledTime')

        if m.get('EnablingTime') is not None:
            self.enabling_time = m.get('EnablingTime')

        if m.get('MaxConcurrencyCreateDiskCount') is not None:
            self.max_concurrency_create_disk_count = m.get('MaxConcurrencyCreateDiskCount')

        if m.get('RetentionHours') is not None:
            self.retention_hours = m.get('RetentionHours')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

