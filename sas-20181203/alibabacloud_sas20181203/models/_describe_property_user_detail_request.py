# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePropertyUserDetailRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        extend: str = None,
        is_root: str = None,
        last_login_time_end: int = None,
        last_login_time_start: int = None,
        next_token: str = None,
        page_size: int = None,
        remark: str = None,
        resource_directory_account_id: int = None,
        use_next_token: bool = None,
        user: str = None,
        uuid: str = None,
    ):
        # Specifies the page number from which to display the query results. Default value: **1**, which indicates that the results are displayed starting from the first page.
        self.current_page = current_page
        # Specifies whether fuzzy match is supported for the account name. To enable fuzzy match, set this parameter to **1**. Any other value or an empty value indicates that fuzzy match is not supported.
        self.extend = extend
        # Specifies whether the account to query has root permissions. Valid values:
        # 
        # - **0**: no
        # - **1**: yes
        self.is_root = is_root
        # The end timestamp for retrieving the last logon time of the account. Unit: milliseconds.
        self.last_login_time_end = last_login_time_end
        # The start timestamp for retrieving the last logon time of the account. Unit: milliseconds.
        self.last_login_time_start = last_login_time_start
        # The token that marks the position from which to start reading. An empty value indicates that the reading starts from the beginning.
        # 
        # > You do not need to specify this parameter for the first call. The response to the first call includes the NextToken for the second call. The response to each subsequent call includes the NextToken for the next call.
        self.next_token = next_token
        # The number of account Asset Fingerprints returned on each page in a paged query. Default value: **10**, which indicates that 10 account Asset Fingerprints are returned on each page.
        self.page_size = page_size
        # The name or IP address of the server to query.
        self.remark = remark
        # The ID of the Alibaba Cloud account of the member account in the resource directory.
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies whether to use the NextToken method to retrieve the vulnerability list. If this parameter is used, TotalCount is not returned. Valid values:
        # 
        # - **true**: uses the NextToken method.
        # - **false**: does not use the NextToken method.
        self.use_next_token = use_next_token
        # The name of the account on the server to query.
        self.user = user
        # The UUID of the server to query.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.extend is not None:
            result['Extend'] = self.extend

        if self.is_root is not None:
            result['IsRoot'] = self.is_root

        if self.last_login_time_end is not None:
            result['LastLoginTimeEnd'] = self.last_login_time_end

        if self.last_login_time_start is not None:
            result['LastLoginTimeStart'] = self.last_login_time_start

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.use_next_token is not None:
            result['UseNextToken'] = self.use_next_token

        if self.user is not None:
            result['User'] = self.user

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Extend') is not None:
            self.extend = m.get('Extend')

        if m.get('IsRoot') is not None:
            self.is_root = m.get('IsRoot')

        if m.get('LastLoginTimeEnd') is not None:
            self.last_login_time_end = m.get('LastLoginTimeEnd')

        if m.get('LastLoginTimeStart') is not None:
            self.last_login_time_start = m.get('LastLoginTimeStart')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('UseNextToken') is not None:
            self.use_next_token = m.get('UseNextToken')

        if m.get('User') is not None:
            self.user = m.get('User')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

