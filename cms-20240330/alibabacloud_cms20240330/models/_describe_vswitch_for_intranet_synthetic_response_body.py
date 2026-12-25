# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class DescribeVswitchForIntranetSyntheticResponseBody(DaraModel):
    def __init__(
        self,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
        vswitches: List[main_models.DescribeVswitchForIntranetSyntheticResponseBodyVswitches] = None,
    ):
        # The message returned by the API operation.
        self.message = message
        # The page number of the query result. If `queryAll=true` and pagination information is returned, the value is 1.
        self.page_number = page_number
        # The number of entries per page in a paged query. If `queryAll=true`, this value indicates the number of vSwitches returned in the current request.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # The processing status returned by the API operation. A value of `true` indicates success, and a value of `false` indicates failure.
        self.success = success
        # The total number of vSwitches that meet the query conditions. If `queryAll=true`, this value indicates the number of vSwitches returned in the current request.
        self.total_count = total_count
        # The list of vSwitches that meet the query conditions. Each item includes the vSwitch ID, name, zone, and internal network probing availability status.
        self.vswitches = vswitches

    def validate(self):
        if self.vswitches:
            for v1 in self.vswitches:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['message'] = self.message

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        result['vswitches'] = []
        if self.vswitches is not None:
            for k1 in self.vswitches:
                result['vswitches'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        self.vswitches = []
        if m.get('vswitches') is not None:
            for k1 in m.get('vswitches'):
                temp_model = main_models.DescribeVswitchForIntranetSyntheticResponseBodyVswitches()
                self.vswitches.append(temp_model.from_map(k1))

        return self

class DescribeVswitchForIntranetSyntheticResponseBodyVswitches(DaraModel):
    def __init__(
        self,
        available: bool = None,
        vswitch_id: str = None,
        vswitch_name: str = None,
        zone_id: str = None,
    ):
        # Indicates whether the zone where the vSwitch resides supports internal network probing. A value of `true` indicates that internal network probing is supported, and a value of `false` indicates that internal network probing is not supported.
        self.available = available
        # The ID of the vSwitch.
        self.vswitch_id = vswitch_id
        # The name of the vSwitch.
        self.vswitch_name = vswitch_name
        # The ID of the zone where the vSwitch resides.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available is not None:
            result['available'] = self.available

        if self.vswitch_id is not None:
            result['vswitchId'] = self.vswitch_id

        if self.vswitch_name is not None:
            result['vswitchName'] = self.vswitch_name

        if self.zone_id is not None:
            result['zoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('available') is not None:
            self.available = m.get('available')

        if m.get('vswitchId') is not None:
            self.vswitch_id = m.get('vswitchId')

        if m.get('vswitchName') is not None:
            self.vswitch_name = m.get('vswitchName')

        if m.get('zoneId') is not None:
            self.zone_id = m.get('zoneId')

        return self

