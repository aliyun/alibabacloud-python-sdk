# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListSystemClientRulesRequest(DaraModel):
    def __init__(
        self,
        aggregation_ids: List[int] = None,
        current_page: int = None,
        is_container: int = None,
        lang: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        rule_name: str = None,
        rule_types: List[int] = None,
        system_type: int = None,
    ):
        # The rule aggregation ID.
        self.aggregation_ids = aggregation_ids
        # The page number of the current page for paging in a paged query.
        # 
        # This parameter is required.
        self.current_page = current_page
        # Specifies whether to query only container images. Valid values:
        # - **0**: No
        # - **1**: Yes
        self.is_container = is_container
        # Specifies the language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The maximum number of entries to return on each page for paging in a paged query.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the system rule.
        self.rule_name = rule_name
        # The type of the system rule.
        self.rule_types = rule_types
        # The type of the operating system. Valid values:
        # 
        # - **2**: Windows
        # - **1**: Linux
        # - **0**: All
        self.system_type = system_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aggregation_ids is not None:
            result['AggregationIds'] = self.aggregation_ids

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.is_container is not None:
            result['IsContainer'] = self.is_container

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.rule_types is not None:
            result['RuleTypes'] = self.rule_types

        if self.system_type is not None:
            result['SystemType'] = self.system_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AggregationIds') is not None:
            self.aggregation_ids = m.get('AggregationIds')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('IsContainer') is not None:
            self.is_container = m.get('IsContainer')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('RuleTypes') is not None:
            self.rule_types = m.get('RuleTypes')

        if m.get('SystemType') is not None:
            self.system_type = m.get('SystemType')

        return self

