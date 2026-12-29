# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIncidentsRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        product_code: str = None,
        region_code: str = None,
        start_time: str = None,
        status: str = None,
    ):
        # 页码，从1开始
        # 
        # This parameter is required.
        self.page_number = page_number
        # 每页条数
        # 
        # This parameter is required.
        self.page_size = page_size
        # 产品code过滤，JSON数组字符串，如["mysql","rds"]
        self.product_code = product_code
        # 地域code过滤，JSON数组字符串，如["cn-hangzhou"]
        self.region_code = region_code
        # 开始时间过滤，毫秒时间戳的JSON数组字符串，如[1757064536000]
        self.start_time = start_time
        # 状态过滤，JSON数组字符串，1处理中，2已完成，如[1,2]
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.region_code is not None:
            result['RegionCode'] = self.region_code

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('RegionCode') is not None:
            self.region_code = m.get('RegionCode')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

