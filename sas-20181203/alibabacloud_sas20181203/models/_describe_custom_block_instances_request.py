# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeCustomBlockInstancesRequest(DaraModel):
    def __init__(
        self,
        block_ip: str = None,
        bound: str = None,
        current_page: int = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        resource_owner_id: int = None,
        status: int = None,
    ):
        # The IP address blocked to prevent brute-force attacks.
        # > Invoke the [DescribeCustomBlockRecords](~~DescribeCustomBlockRecords~~) operation to obtain this parameter.
        # 
        # This parameter is required. If it is not provided, the service returns an InvalidParam fault (HTTP 400), and the error message is: The parameter blockIp should not be empty.
        self.block_ip = block_ip
        # The traffic direction disabled in the custom rule.
        # Valid values:
        # - **in**: Inbound traffic. 
        # - **out**: Outbound traffic.
        # 
        # This parameter is required. If it is not provided, the service returns an InvalidParam fault (HTTP 400), and the error message is: The parameter bound should not be empty.
        # 
        # > Invoke the [DescribeCustomBlockRecords](~~DescribeCustomBlockRecords~~) operation to obtain this parameter.
        self.bound = bound
        # The page number of the returned results. Default value: **1**.
        self.current_page = current_page
        # The number of check item entries to display on each page during paging in a paged query. Default value: **20**, which indicates that 20 check item entries are displayed on each page.
        self.page_size = page_size
        self.resource_directory_account_id = resource_directory_account_id
        self.resource_owner_id = resource_owner_id
        # The enabling status of the rule for the corresponding instance.
        # - **2**: Failed to enable.
        # - **1**: Enabled.
        # - **0**: Disabled.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block_ip is not None:
            result['BlockIp'] = self.block_ip

        if self.bound is not None:
            result['Bound'] = self.bound

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BlockIp') is not None:
            self.block_ip = m.get('BlockIp')

        if m.get('Bound') is not None:
            self.bound = m.get('Bound')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

