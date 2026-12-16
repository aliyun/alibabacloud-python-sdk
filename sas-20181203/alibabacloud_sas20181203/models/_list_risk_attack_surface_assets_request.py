# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListRiskAttackSurfaceAssetsRequest(DaraModel):
    def __init__(
        self,
        criteria: str = None,
        current_page: int = None,
        end_time: int = None,
        order: str = None,
        order_by: str = None,
        page_size: int = None,
        start_time: int = None,
    ):
        # The advanced filter conditions. The value is a JSON string in the following format: {"combinator":"AND or OR","rules":[{"name":"Filter key","value":"Filter value"}]}. The rules array can be nested. Supported filter keys:
        # - **publicIpConnection**: Public IP address connection.
        # - **vendor**: Vendor code.
        # - **instanceName**: Instance name (fuzzy match).
        # - **instanceId**: Instance ID (fuzzy match).
        # - **AssetTypeKey**: Asset type key, in the format of vendor_@_assetType.
        # - **regionId**: Region ID.
        # - **Tags**: Risk tag names. Separate multiple tags with commas (,).
        # - **id**: Risky asset record ID.
        # - **vertexPkey**: Graph vertex primary key.
        self.criteria = criteria
        # The page number of the page to return. Default value: 1.
        self.current_page = current_page
        # Reserved. The server in the current version does not use this parameter. Specifying this parameter does not take effect and is not used for filtering.
        self.end_time = end_time
        # The sort order. This parameter is used together with OrderBy. Valid values:
        # - **ASC**: Ascending order.
        # - **DESC**: Descending order.
        # The value is case-insensitive. If OrderBy or Order is empty or invalid, the default sort order is used, which sorts assets by asset score in descending order and then by record ID in ascending order.
        self.order = order
        # The field by which to sort. Only PathCnt (sort by the number of reachable attack paths) is supported. Other values fall back to the default sort order, which sorts assets by asset score in descending order and then by record ID in ascending order.
        self.order_by = order_by
        # The maximum number of entries to return on each page during a paged query. Default value: **10**. Maximum value: 200.
        self.page_size = page_size
        # Reserved. The server in the current version does not use this parameter. Specifying this parameter does not take effect and is not used for filtering.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.criteria is not None:
            result['Criteria'] = self.criteria

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.order is not None:
            result['Order'] = self.order

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

