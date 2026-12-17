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
        # The advanced filter conditions in JSON string format. The structure is {"combinator":"AND or OR","rules":[{"name":"filter key","value":"filter value"}]}. Rules can be nested. Supported filter keys:
        # - **publicIpConnection**: The public IP address connection.
        # - **vendor**: The vendor code.
        # - **instanceName**: The instance name. Fuzzy match is supported.
        # - **instanceId**: The instance ID. Fuzzy match is supported.
        # - **AssetTypeKey**: The asset type key in the format of vendor_@_assetType.
        # - **regionId**: The region ID.
        # - **Tags**: The risk tag names. Separate multiple tags with commas (,).
        # - **id**: The ID of the risky asset record.
        # - **vertexPkey**: The primary key of the graph vertex.
        self.criteria = criteria
        # The number of the page to return. Default value: 1.
        self.current_page = current_page
        # The reserved parameter. The server does not use this parameter in the current version. Specifying this parameter does not take effect or affect the filtering results.
        self.end_time = end_time
        # The sort order. This parameter is used together with OrderBy. Valid values:
        # - **ASC**: Ascending order.
        # - **DESC**: Descending order.
        # Values are case-insensitive. If OrderBy or Order is empty or invalid, the default sort order applies. The default sort order sorts results by asset score in descending order and then by record ID in ascending order.
        self.order = order
        # The sort field. Only **PathCnt** is supported. This value sorts results by the number of reachable attack paths. Other values fall back to the default sort order, which sorts results by asset score in descending order and then by record ID in ascending order.
        self.order_by = order_by
        # The maximum number of entries to return per page in a paging query. Default value: **10**. Maximum value: 200.
        self.page_size = page_size
        # The reserved parameter. The server does not use this parameter in the current version. Specifying this parameter does not take effect or affect the filtering results.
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

