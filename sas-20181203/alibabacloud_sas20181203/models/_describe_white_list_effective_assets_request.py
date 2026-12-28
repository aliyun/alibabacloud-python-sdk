# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeWhiteListEffectiveAssetsRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        lang: str = None,
        need_statistics: int = None,
        page_size: int = None,
        remark: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        strategy_id: int = None,
    ):
        # The page number of the page to return. Default value: **1**.
        self.current_page = current_page
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # Specifies whether to return the number of unusual behaviors related to **abnormal startup of untrusted programs** on the assets. Valid values:
        # - **0**: No
        # - **1**: Yes
        self.need_statistics = need_statistics
        # The maximum number of entries to return on each page in a paging query. Maximum value: **1000**. Default value: 20. If you do not specify this parameter, 20 entries are returned by default.
        # > Specify a value for this parameter.
        self.page_size = page_size
        # The search condition for assets. You can enter an IP address, public IP address, private IP address, or asset name for fuzzy match.
        self.remark = remark
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address of the request. You do not need to specify this parameter. The system automatically retrieves the value.
        self.source_ip = source_ip
        # The ID of the policy.
        # > You can call the [DescribeWhiteListStrategyList](~~DescribeWhiteListStrategyList~~) operation to obtain the value of this parameter.
        self.strategy_id = strategy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.need_statistics is not None:
            result['NeedStatistics'] = self.need_statistics

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('NeedStatistics') is not None:
            self.need_statistics = m.get('NeedStatistics')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

