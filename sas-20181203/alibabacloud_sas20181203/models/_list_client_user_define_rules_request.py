# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListClientUserDefineRulesRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        name: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        rule_category: str = None,
        type: List[int] = None,
    ):
        # The number of the page to return.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The name of the rule.
        self.name = name
        # The number of entries to return on each page.
        # 
        # This parameter is required.
        self.page_size = page_size
        self.resource_directory_account_id = resource_directory_account_id
        # The rule category. process indicates process rules, and network indicates network rules. If this parameter is not specified, all categories are queried.
        self.rule_category = rule_category
        # The list of rule types.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.name is not None:
            result['Name'] = self.name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_category is not None:
            result['RuleCategory'] = self.rule_category

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleCategory') is not None:
            self.rule_category = m.get('RuleCategory')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

