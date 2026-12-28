# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSasContainerWebDefenseRuleRequest(DaraModel):
    def __init__(
        self,
        criteria: str = None,
        current_page: int = None,
        logical_exp: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
    ):
        # Sets the conditions for searching assets. This parameter is in JSON format and contains the following fields:
        # - **name**: The search item.
        # - **value**: The value of the search item.
        # - **logicalExp**: The logical relationship that applies to multiple search item values. Valid values:
        #     - **OR**: The logical relationship between multiple search item values is OR.
        #     - **AND**: The logical relationship between multiple search item values is AND.
        self.criteria = criteria
        # Sets the page number of the current page to display during a paged query. Pages start from 1. Default value: 1.
        self.current_page = current_page
        # Sets the logical relationship that applies to multiple search conditions. Valid values:
        # - **OR**: The logical relationship between multiple search conditions is OR.
        # - **AND**: The logical relationship between multiple search conditions is AND.
        self.logical_exp = logical_exp
        # Sets the number of assets to display on each page during a paged query. Default value: **20**, which indicates that 20 assets are displayed on each page.
        self.page_size = page_size
        # The ID of the member accounts of the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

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

        if self.logical_exp is not None:
            result['LogicalExp'] = self.logical_exp

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('LogicalExp') is not None:
            self.logical_exp = m.get('LogicalExp')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

