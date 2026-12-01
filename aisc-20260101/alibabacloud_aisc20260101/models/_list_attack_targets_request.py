# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAttackTargetsRequest(DaraModel):
    def __init__(
        self,
        first_scan_time_end: str = None,
        first_scan_time_start: str = None,
        last_scan_status: str = None,
        last_scan_time_end: str = None,
        last_scan_time_start: str = None,
        page_number: int = None,
        page_size: int = None,
        provider: str = None,
        risk_level: str = None,
        sort_field: str = None,
        sort_order: str = None,
        target_name: str = None,
        target_type: str = None,
    ):
        # The upper bound (inclusive) of the first scan time range. The value is a UNIX timestamp in milliseconds.
        self.first_scan_time_end = first_scan_time_end
        # The lower bound (inclusive) of the first scan time range. The value is a UNIX timestamp in milliseconds.
        self.first_scan_time_start = first_scan_time_start
        # Filters targets by the status of the most recent scan task.
        self.last_scan_status = last_scan_status
        # The upper bound (inclusive) of the last scan time range. The value is a UNIX timestamp in milliseconds.
        self.last_scan_time_end = last_scan_time_end
        # The lower bound (inclusive) of the last scan time range. The value is a UNIX timestamp in milliseconds.
        self.last_scan_time_start = last_scan_time_start
        # The page number. Pages start from 1. Values less than 1 are normalized to 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries per page. Default value: 10. Maximum value: 100. Values greater than 100 are clamped to 100. Values less than 1 return HTTP status code 400.
        # 
        # This parameter is required.
        self.page_size = page_size
        # Filters targets by the exact business label of the model or agent provider. This parameter is decoupled from ConnectionMethod (technical protocol).
        self.provider = provider
        # Filters targets by the risk level derived from the most recent completed scan task. Targets that have never been scanned do not have a risk level and are not matched by any value.
        self.risk_level = risk_level
        # The field used for sorting. Only the following three aggregate fields are supported. Sorting is performed in memory. If this parameter is not specified, no additional sorting is applied.
        self.sort_field = sort_field
        # The sort order. Targets with null aggregate values are always placed last regardless of the sort order.
        self.sort_order = sort_order
        # Filters targets by name using fuzzy match (substring match). If this parameter is not specified, all targets are returned.
        self.target_name = target_name
        # Filters targets by the exact scan target type.
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.first_scan_time_end is not None:
            result['FirstScanTimeEnd'] = self.first_scan_time_end

        if self.first_scan_time_start is not None:
            result['FirstScanTimeStart'] = self.first_scan_time_start

        if self.last_scan_status is not None:
            result['LastScanStatus'] = self.last_scan_status

        if self.last_scan_time_end is not None:
            result['LastScanTimeEnd'] = self.last_scan_time_end

        if self.last_scan_time_start is not None:
            result['LastScanTimeStart'] = self.last_scan_time_start

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.provider is not None:
            result['Provider'] = self.provider

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.sort_field is not None:
            result['SortField'] = self.sort_field

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FirstScanTimeEnd') is not None:
            self.first_scan_time_end = m.get('FirstScanTimeEnd')

        if m.get('FirstScanTimeStart') is not None:
            self.first_scan_time_start = m.get('FirstScanTimeStart')

        if m.get('LastScanStatus') is not None:
            self.last_scan_status = m.get('LastScanStatus')

        if m.get('LastScanTimeEnd') is not None:
            self.last_scan_time_end = m.get('LastScanTimeEnd')

        if m.get('LastScanTimeStart') is not None:
            self.last_scan_time_start = m.get('LastScanTimeStart')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Provider') is not None:
            self.provider = m.get('Provider')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('SortField') is not None:
            self.sort_field = m.get('SortField')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

