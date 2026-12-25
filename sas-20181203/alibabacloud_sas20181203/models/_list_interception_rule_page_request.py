# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListInterceptionRulePageRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        criteria: str = None,
        criteria_type: str = None,
        current_page: int = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the container cluster to query.
        # 
        # This parameter must be the ID of an ACK cluster that has the container firewall feature enabled. You can call the DescribeClusterInfoList operation with Type set to interceptionSwitch, or call the ListClusterInterceptionConfig operation to query available clusters.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The search criteria.
        self.criteria = criteria
        # The type of the search condition. Valid values:
        # - **ID** 
        # - **RULE_NAME**
        # - **SRC_TARGET**
        # - **DST_TARGET**
        # - **DST_PORT**
        # - **RULE_SWITCH**
        # - **INTERCEPTOR_TYPE**
        self.criteria_type = criteria_type
        # The number of the current page for paging in a paged query.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The number of entries to return on each page for paging in a paged query.
        # 
        # This parameter is required.
        self.page_size = page_size
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.criteria is not None:
            result['Criteria'] = self.criteria

        if self.criteria_type is not None:
            result['CriteriaType'] = self.criteria_type

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('CriteriaType') is not None:
            self.criteria_type = m.get('CriteriaType')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

