# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeIspFlushCacheInstancesRequest(DaraModel):
    def __init__(
        self,
        direction: str = None,
        isp: str = None,
        keyword: str = None,
        lang: str = None,
        order_by: str = None,
        page_number: int = None,
        page_size: int = None,
        type: str = None,
    ):
        # The sort order. Valid values: ASC for ascending order and DESC for descending order.
        self.direction = direction
        # The Internet service provider (ISP) to filter by. Valid values: TELECOM.
        self.isp = isp
        # The keyword used to query by instance ID or name.
        self.keyword = keyword
        # The language of the returned information. Valid values: zh for Chinese and en for English.
        self.lang = lang
        # The field used to sort the instance list. Valid values: EXPIRE_DATE.
        self.order_by = order_by
        # The number of the page to return. Pages start from 1.
        self.page_number = page_number
        # The number of entries to return on each page.
        self.page_size = page_size
        # The keyword type. Valid values: INSTANCE_ID for instance ID and INSTANCE_NAME for instance name.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['Direction'] = self.direction

        if self.isp is not None:
            result['Isp'] = self.isp

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('Isp') is not None:
            self.isp = m.get('Isp')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

