# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeStrategyExecDetailRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        strategy_id: int = None,
    ):
        # The number of the page to return. Default value: **1**, which indicates that the first page is returned.
        self.current_page = current_page
        # Specifies the number of baseline check results to return on each page when you configure the Settings for a paged query. Default value: **10**, which indicates that 10 baseline check results are returned on each page.
        self.page_size = page_size
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address.
        self.source_ip = source_ip
        # The ID of the baseline check policy.
        # > Call the [DescribeStrategy](~~DescribeStrategy~~) operation to query this parameter.
        # 
        # This parameter is required.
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

        if self.page_size is not None:
            result['PageSize'] = self.page_size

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

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

