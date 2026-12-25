# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeImageInstancesRequest(DaraModel):
    def __init__(
        self,
        criteria: str = None,
        current_page: int = None,
        logical_exp: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        scanned: bool = None,
        sort_field: str = None,
        sort_order: str = None,
    ):
        # Sets the conditions for searching assets. This parameter is in JSON format and includes the following fields:
        # - **name**: The search item.
        # - **value**: The value of the search item.
        # - **logicalExp**: The logical relationship among multiple search item values. Valid values:
        #     - **OR**: Indicates an **OR** logical relationship among multiple search item values.
        #     - **AND**: Indicates an **AND** logical relationship among multiple search item values.
        # > You can call the [DescribeImageCriteria](~~DescribeImageCriteria~~) operation to query the supported search conditions.
        self.criteria = criteria
        # The page number of the page to return. Pages start from page **1**. Default value: **1**.
        self.current_page = current_page
        # Sets the logical relationship among multiple search conditions. Valid values:
        # 
        # - **OR**: Indicates an **OR** logical relationship among multiple search conditions.
        # - **AND**: Indicates an **AND** logical relationship among multiple search conditions.
        self.logical_exp = logical_exp
        # The maximum number of entries to return on each page in a paged query. The default paging size is 20 entries. If this parameter is left empty, 20 entries are returned by default.
        # > Do not leave PageSize empty.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies whether the image has been scanned. Valid values:
        # - **true**: Processed.
        # - **false**: Not processed.
        self.scanned = scanned
        # The sort field. Valid values: ALARM_COUNT, VUL_COUNT, HC_COUNT, and LAST_SUCCESSFUL_SCAN_TIME. If this parameter is not specified, the images are sorted in descending order of update time.
        self.sort_field = sort_field
        # The sort order. Valid values: ASC and DESC. This parameter must be passed together with SortField. If SortField is specified, the default value is DESC.
        self.sort_order = sort_order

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

        if self.scanned is not None:
            result['Scanned'] = self.scanned

        if self.sort_field is not None:
            result['SortField'] = self.sort_field

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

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

        if m.get('Scanned') is not None:
            self.scanned = m.get('Scanned')

        if m.get('SortField') is not None:
            self.sort_field = m.get('SortField')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        return self

