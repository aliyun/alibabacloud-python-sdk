# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_das20200116 import models as main_models
from darabonba.model import DaraModel

class DescribeTopKeysRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        filters: List[main_models.DescribeTopKeysRequestFilters] = None,
        instance_id: str = None,
        page_no: int = None,
        page_size: int = None,
        start_time: int = None,
        type: str = None,
    ):
        # The end time of the query. It is a UNIX timestamp in milliseconds. It must be at least 1 second later than StartTime, and the interval between it and StartTime cannot exceed 7 days.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The list of optional filter conditions. The key must be the same as the returned field name, and the value is the filter value. Keys irrelevant to the current type are ignored.
        self.filters = filters
        # The ID of the Lindorm instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The page number. Pages start from 1. Default value: 1.
        self.page_no = page_no
        # The number of entries to return on each page. Default value: 10. Maximum value: 100.
        self.page_size = page_size
        # The start time of the query. It is a UNIX timestamp in milliseconds. The earliest time can be traced back to 30 days before the current time.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The detail type. Valid values:
        # * hotkey: hotkey details
        # * bigcall: big call details
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.filters:
            for v1 in self.filters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        result['Filters'] = []
        if self.filters is not None:
            for k1 in self.filters:
                result['Filters'].append(k1.to_map() if k1 else None)

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        self.filters = []
        if m.get('Filters') is not None:
            for k1 in m.get('Filters'):
                temp_model = main_models.DescribeTopKeysRequestFilters()
                self.filters.append(temp_model.from_map(k1))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribeTopKeysRequestFilters(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The filter key, which must be the same as the returned field name.
        # * For hotkey, exact match filtering is supported for tableName, rowKey, and operation, and integer range filtering is supported for qpsMin, qpsMax, throughputMin, throughputMax, rtMin, and rtMax.
        # * For bigcall, exact match filtering is supported for tableName and method, and integer range filtering is supported for blocksReadMin and blocksReadMax.
        self.key = key
        # The filter value. Exact match filtering performs exact string matching. Range filtering requires integers, and the lower limit cannot be greater than the upper limit.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

