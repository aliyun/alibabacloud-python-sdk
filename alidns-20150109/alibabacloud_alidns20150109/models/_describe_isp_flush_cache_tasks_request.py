# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeIspFlushCacheTasksRequest(DaraModel):
    def __init__(
        self,
        direction: str = None,
        domain_name: str = None,
        instance_id: str = None,
        isp: str = None,
        lang: str = None,
        order_by: str = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The sort order. Valid values: ASC for ascending order and DESC for descending order.
        self.direction = direction
        # Filters tasks by the domain name to refresh.
        self.domain_name = domain_name
        # Filters tasks by the ID of the cache refresh instance.
        self.instance_id = instance_id
        # Filters tasks by Internet service provider (ISP). Valid values: TELECOM (China Telecom).
        self.isp = isp
        # The language of the returned information. Valid values: zh for Chinese and en for English.
        self.lang = lang
        # The field by which to sort the task list. Valid values: CREATE_DATE.
        self.order_by = order_by
        # The page number. Pages start from 1.
        self.page_number = page_number
        # The number of entries to return on each page.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['Direction'] = self.direction

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.isp is not None:
            result['Isp'] = self.isp

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Isp') is not None:
            self.isp = m.get('Isp')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

