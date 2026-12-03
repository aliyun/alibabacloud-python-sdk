# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAvailableInstanceTypesRequest(DaraModel):
    def __init__(
        self,
        charge_type: str = None,
        disk_type: str = None,
        filter: str = None,
        io_optimized: bool = None,
        network: str = None,
        order: str = None,
        page_number: int = None,
        page_size: int = None,
        region: str = None,
        security_token: str = None,
        sort_by: str = None,
        user_client: bool = None,
        zone_id: str = None,
    ):
        # The billing method.
        self.charge_type = charge_type
        # The disk type.
        # 
        # This parameter is required.
        self.disk_type = disk_type
        # The query filter expression. Separate multiple expressions with semicolons (;). An expression consists of a key, an operator, and a value.
        # 
        # Supported keys:
        # * vcpu: the number of vCPUs of the instance type.
        # * memory: the memory size of the instance type.
        # 
        # Supported operators include <, <=, >, >=, and =. The value must be an integer.
        self.filter = filter
        # Specifies whether the instance is I/O optimized.
        self.io_optimized = io_optimized
        # The network type.
        self.network = network
        # The sort order.
        self.order = order
        # The page number.
        self.page_number = page_number
        # The page size.
        self.page_size = page_size
        # The region ID.
        # 
        # This parameter is required.
        self.region = region
        self.security_token = security_token
        # The sort criterion.
        self.sort_by = sort_by
        # Specifies whether to use the user role to query available instance types. By default, the Hybrid Disaster Recovery service account is used. You must enable this parameter to query specific whitelisted instance types.
        self.user_client = user_client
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
        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.disk_type is not None:
            result['DiskType'] = self.disk_type

        if self.filter is not None:
            result['Filter'] = self.filter

        if self.io_optimized is not None:
            result['IoOptimized'] = self.io_optimized

        if self.network is not None:
            result['Network'] = self.network

        if self.order is not None:
            result['Order'] = self.order

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region is not None:
            result['Region'] = self.region

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.user_client is not None:
            result['UserClient'] = self.user_client

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('DiskType') is not None:
            self.disk_type = m.get('DiskType')

        if m.get('Filter') is not None:
            self.filter = m.get('Filter')

        if m.get('IoOptimized') is not None:
            self.io_optimized = m.get('IoOptimized')

        if m.get('Network') is not None:
            self.network = m.get('Network')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('UserClient') is not None:
            self.user_client = m.get('UserClient')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

