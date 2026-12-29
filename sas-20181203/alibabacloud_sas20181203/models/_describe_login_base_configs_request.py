# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeLoginBaseConfigsRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        target: str = None,
        type: str = None,
    ):
        # The page number of the page to return. Default value: **1**.
        self.current_page = current_page
        # The Settings for the number of logon configurations to return on each page during paging in a paged query. Default value: **5**, which indicates that 5 logon configurations are displayed on each page.
        self.page_size = page_size
        # The ID of the member accounts in the Resource Directory folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The selection mode of the assets to which the policy applies. This parameter is in JSON format and contains the following fields:
        # 
        # - **Target**: the UUID of the server to add or remove, or the ID of the server group to which the server belongs.
        # 
        # > If the targetType parameter is set to uuid, set this parameter to the UUID of the server. If the targetType parameter is set to groupId, set this parameter to the ID of the server group. If the targetType parameter is set to global, set this parameter to a hyphen (-).
        # 
        # - **targetType**: the selection mode of the assets to which the policy applies. Valid values:
        #     - **uuid**: Queries by server.
        #     - **groupId**: Queries by server group.
        #     - **global**: Queries all servers.
        self.target = target
        # The type of the logon configuration to query. Valid values:
        # - **login_common_location**: Common logon location.
        # - **login_common_ip**: Common logon IP address.
        # - **login_common_time**: Common logon time.
        # - **login_common_account**: Common logon account.
        # 
        # This parameter is required.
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

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.target is not None:
            result['Target'] = self.target

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

