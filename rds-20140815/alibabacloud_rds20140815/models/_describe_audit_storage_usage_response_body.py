# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAuditStorageUsageResponseBody(DaraModel):
    def __init__(
        self,
        billable: bool = None,
        billable_storage_bytes: int = None,
        dbinstance_id: str = None,
        hour_end_utc: int = None,
        hour_start_utc: int = None,
        request_id: str = None,
        sample_finished_at_utc: int = None,
        sample_started_at_utc: int = None,
        sealed_at_utc: int = None,
        storage_bytes: int = None,
        usage_status: str = None,
    ):
        # The billing eligibility frozen for the hour.
        self.billable = billable
        # The most recently sampled billable bytes. This value is not the billed amount.
        self.billable_storage_bytes = billable_storage_bytes
        # The instance ID.
        self.dbinstance_id = dbinstance_id
        # The end time of the attributed hour in UNIX seconds.
        self.hour_end_utc = hour_end_utc
        # The start time of the attributed hour in UNIX seconds.
        self.hour_start_utc = hour_start_utc
        # The ID of the request.
        self.request_id = request_id
        # The actual end time of the sampling in UNIX seconds.
        self.sample_finished_at_utc = sample_finished_at_utc
        # The actual start time of the sampling in UNIX seconds.
        self.sample_started_at_utc = sample_started_at_utc
        # The account sealing time in UNIX seconds.
        self.sealed_at_utc = sealed_at_utc
        # The total physical bytes of data. This field is empty when data collection is pending.
        self.storage_bytes = storage_bytes
        # PENDING/CURRENT/STALE
        self.usage_status = usage_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billable is not None:
            result['Billable'] = self.billable

        if self.billable_storage_bytes is not None:
            result['BillableStorageBytes'] = self.billable_storage_bytes

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.hour_end_utc is not None:
            result['HourEndUtc'] = self.hour_end_utc

        if self.hour_start_utc is not None:
            result['HourStartUtc'] = self.hour_start_utc

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.sample_finished_at_utc is not None:
            result['SampleFinishedAtUtc'] = self.sample_finished_at_utc

        if self.sample_started_at_utc is not None:
            result['SampleStartedAtUtc'] = self.sample_started_at_utc

        if self.sealed_at_utc is not None:
            result['SealedAtUtc'] = self.sealed_at_utc

        if self.storage_bytes is not None:
            result['StorageBytes'] = self.storage_bytes

        if self.usage_status is not None:
            result['UsageStatus'] = self.usage_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Billable') is not None:
            self.billable = m.get('Billable')

        if m.get('BillableStorageBytes') is not None:
            self.billable_storage_bytes = m.get('BillableStorageBytes')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('HourEndUtc') is not None:
            self.hour_end_utc = m.get('HourEndUtc')

        if m.get('HourStartUtc') is not None:
            self.hour_start_utc = m.get('HourStartUtc')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SampleFinishedAtUtc') is not None:
            self.sample_finished_at_utc = m.get('SampleFinishedAtUtc')

        if m.get('SampleStartedAtUtc') is not None:
            self.sample_started_at_utc = m.get('SampleStartedAtUtc')

        if m.get('SealedAtUtc') is not None:
            self.sealed_at_utc = m.get('SealedAtUtc')

        if m.get('StorageBytes') is not None:
            self.storage_bytes = m.get('StorageBytes')

        if m.get('UsageStatus') is not None:
            self.usage_status = m.get('UsageStatus')

        return self

