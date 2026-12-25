# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAutoTagRulesRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        rule_name: str = None,
    ):
        # The page number of the page to return. Default value: **1**.
        self.current_page = current_page
        # The maximum number of entries to return per page during paging in a paged query. Default value: 20. If you leave this parameter empty, 20 entries are returned by default. Specify a value for this parameter.
        self.page_size = page_size
        # The ID of the member accounts (Alibaba Cloud account) in the resource folder. You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the rule.
        self.rule_name = rule_name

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

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        return self

