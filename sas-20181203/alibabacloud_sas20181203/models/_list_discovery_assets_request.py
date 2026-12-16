# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDiscoveryAssetsRequest(DaraModel):
    def __init__(
        self,
        category: int = None,
        criteria: str = None,
        current_page: int = None,
        group_by_root: bool = None,
        lang: str = None,
        page_size: int = None,
    ):
        # The asset category. Valid values:
        # - **0**: Subdomain.
        # - **1**: IP address.
        # - **2**: Certificate.
        # - **3**: Domain name details.
        # - **4**: IP address details.
        # - **5**: Cloud resource.
        # - **6**: Cloud asset associated with an IP address.
        # - **7**: Website. For domain name resources with values from 20 to 24, use the GetDiscoveryAsset operation.
        # 
        # This parameter is required.
        self.category = category
        # The filter conditions. This parameter is a JSON array string. Each element contains name, value, and logicalExp (AND or OR, default is AND). The supported name values vary based on the Category. In the subdomain scenario, supported names include Scope, Source, Status, SubDomain, RootDomain, RelatedIp, Reg, CreateTime, ExpireTime, Grouped, OrderBy, Order, TagIdList, and IdList. In other scenarios, supported names include RootDomain, SubDomain, RelatedIp, IP, Port, ISP, Status, LicenseStatus, CreateTime, ExpireTime, OrderBy, Order, InstanceId, TagIdList, WebUrl, and WebName. The value for CreateTime and ExpireTime is a binary array of start and end millisecond timestamps.
        self.criteria = criteria
        # The current page number for pagination. Default value: 1.
        self.current_page = current_page
        # Specifies whether to group assets by root domain name. The server in the current version does not consume this parameter. The actual grouping is controlled by the Grouped condition in Criteria.
        self.group_by_root = group_by_root
        # The language type for the request and response messages. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The number of entries to return on each page for pagination. Valid values: 1 to 200. Default value: 10.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.criteria is not None:
            result['Criteria'] = self.criteria

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.group_by_root is not None:
            result['GroupByRoot'] = self.group_by_root

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('GroupByRoot') is not None:
            self.group_by_root = m.get('GroupByRoot')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

