# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeContainerAppsRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        current_page: int = None,
        field_value: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the container cluster. Note: This parameter is required. If it is not provided, the service returns an HTTP 400 error with error code -101. Automated tools must treat this parameter as required and provide it before the call.
        self.cluster_id = cluster_id
        # The page number for paging during a paged query.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The application value to query. Fuzzy match is supported.
        self.field_value = field_value
        # The maximum number of entries to return on each page for paging in a paged query. The default value is 20. If this parameter is left empty, 20 entries are returned by default. > Specify a value for PageSize.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account). > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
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

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.field_value is not None:
            result['FieldValue'] = self.field_value

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('FieldValue') is not None:
            self.field_value = m.get('FieldValue')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

