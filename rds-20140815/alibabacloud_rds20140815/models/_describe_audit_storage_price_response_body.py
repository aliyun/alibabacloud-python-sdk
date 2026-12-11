# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAuditStoragePriceResponseBody(DaraModel):
    def __init__(
        self,
        billable: bool = None,
        billable_storage_bytes: int = None,
        currency: str = None,
        dbinstance_id: str = None,
        estimate_hours: int = None,
        estimate_source: str = None,
        estimated_cost: str = None,
        estimated_storage_gb: str = None,
        hour_end_utc: int = None,
        hour_start_utc: int = None,
        price_status: str = None,
        price_unit: str = None,
        region_id: str = None,
        request_id: str = None,
        sample_finished_at_utc: int = None,
        sample_started_at_utc: int = None,
        sealed_at_utc: int = None,
        storage_bytes: int = None,
        unit_price: str = None,
        usage_status: str = None,
    ):
        # The billing eligibility frozen for the hour to which the sample belongs. This field is returned only when a usage sample exists and does not indicate the current activation status.
        self.billable = billable
        # The billable storage bytes in the latest sample. If AssumedStorageGB is not specified, this value is divided by 2^30 to serve as the estimated capacity. This is not a billing amount.
        self.billable_storage_bytes = billable_storage_bytes
        # The currency of the catalog price. Valid values: CNY for the Chinese site and USD for the international site. The currency is determined by the site of the calling account and the actual quote, and is not converted based on the browser language.
        self.currency = currency
        # The ID of the queried instance.
        self.dbinstance_id = dbinstance_id
        # The estimation duration for this request, in hours. Default value: 24. Valid values: 1 to 8760.
        self.estimate_hours = estimate_hours
        # The source of the estimated capacity. Valid values:
        # - ASSUMED: Uses the AssumedStorageGB value from the request.
        # - LATEST_SAMPLE: Uses the latest billable usage sample.
        # - NONE: No estimated capacity is available, and the cost is not returned.
        self.estimate_source = estimate_source
        # The linear estimated cost when the capacity remains constant, represented as a decimal string. The value is calculated as EstimatedStorageGB × UnitPrice × EstimateHours, and the currency is specified by Currency. This is not a billed or discounted price. This field is omitted if the price is unavailable or no capacity is available.
        self.estimated_cost = estimated_cost
        # The capacity used for this estimation, represented as a decimal string, in GB. If EstimateSource is ASSUMED, this is the requested value. If EstimateSource is LATEST_SAMPLE, this is BillableStorageBytes divided by 2^30. This field is omitted if no capacity is available.
        self.estimated_storage_gb = estimated_storage_gb
        # The end time of the hour to which the usage belongs. The value is a UTC UNIX timestamp in seconds.
        self.hour_end_utc = hour_end_utc
        # The start time of the hour to which the usage belongs. The value is a UTC UNIX timestamp in seconds.
        self.hour_start_utc = hour_start_utc
        # The price availability status. Valid values:
        # - AVAILABLE: The catalog unit price is retrieved.
        # - UNAVAILABLE: The price is temporarily unavailable. When the value is UNAVAILABLE, the Currency, UnitPrice, PriceUnit, and EstimatedCost fields are omitted, and a zero price is not returned. The retrieved usage fields are still retained.
        self.price_status = price_status
        # The unit of the catalog unit price. Valid values: CNY/(GB*hour) and USD/(GB*hour). 1 GB = 2^30 bytes.
        self.price_unit = price_unit
        # The region where the instance resides. This region is consistent with the RDS endpoint used for the current request.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The actual completion time of the sampling. The value is a UTC UNIX timestamp in seconds.
        self.sample_finished_at_utc = sample_finished_at_utc
        # The actual start time of the sampling. The value is a UTC UNIX timestamp in seconds.
        self.sample_started_at_utc = sample_started_at_utc
        # The time when the billing settlement for the hour to which the usage belongs is completed. The value is a UTC UNIX timestamp in seconds.
        self.sealed_at_utc = sealed_at_utc
        # The total physical storage bytes of all data files in the latest sample. This field is not returned if no sample is available. This is not a cost value.
        self.storage_bytes = storage_bytes
        # The catalog unit price for SQL asset storage, represented as a decimal string. For the unit, see PriceUnit. This is not the discounted transaction price.
        self.unit_price = unit_price
        # The usage sample status. Valid values:
        # - PENDING: No sample has been collected. This does not indicate zero usage.
        # - CURRENT: The latest sample.
        # - STALE: The latest sample has expired.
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

        if self.currency is not None:
            result['Currency'] = self.currency

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.estimate_hours is not None:
            result['EstimateHours'] = self.estimate_hours

        if self.estimate_source is not None:
            result['EstimateSource'] = self.estimate_source

        if self.estimated_cost is not None:
            result['EstimatedCost'] = self.estimated_cost

        if self.estimated_storage_gb is not None:
            result['EstimatedStorageGB'] = self.estimated_storage_gb

        if self.hour_end_utc is not None:
            result['HourEndUtc'] = self.hour_end_utc

        if self.hour_start_utc is not None:
            result['HourStartUtc'] = self.hour_start_utc

        if self.price_status is not None:
            result['PriceStatus'] = self.price_status

        if self.price_unit is not None:
            result['PriceUnit'] = self.price_unit

        if self.region_id is not None:
            result['RegionId'] = self.region_id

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

        if self.unit_price is not None:
            result['UnitPrice'] = self.unit_price

        if self.usage_status is not None:
            result['UsageStatus'] = self.usage_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Billable') is not None:
            self.billable = m.get('Billable')

        if m.get('BillableStorageBytes') is not None:
            self.billable_storage_bytes = m.get('BillableStorageBytes')

        if m.get('Currency') is not None:
            self.currency = m.get('Currency')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('EstimateHours') is not None:
            self.estimate_hours = m.get('EstimateHours')

        if m.get('EstimateSource') is not None:
            self.estimate_source = m.get('EstimateSource')

        if m.get('EstimatedCost') is not None:
            self.estimated_cost = m.get('EstimatedCost')

        if m.get('EstimatedStorageGB') is not None:
            self.estimated_storage_gb = m.get('EstimatedStorageGB')

        if m.get('HourEndUtc') is not None:
            self.hour_end_utc = m.get('HourEndUtc')

        if m.get('HourStartUtc') is not None:
            self.hour_start_utc = m.get('HourStartUtc')

        if m.get('PriceStatus') is not None:
            self.price_status = m.get('PriceStatus')

        if m.get('PriceUnit') is not None:
            self.price_unit = m.get('PriceUnit')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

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

        if m.get('UnitPrice') is not None:
            self.unit_price = m.get('UnitPrice')

        if m.get('UsageStatus') is not None:
            self.usage_status = m.get('UsageStatus')

        return self

