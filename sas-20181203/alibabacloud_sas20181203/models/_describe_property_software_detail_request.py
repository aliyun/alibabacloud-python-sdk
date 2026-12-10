# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePropertySoftwareDetailRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        extend: str = None,
        install_time_end: int = None,
        install_time_start: int = None,
        name: str = None,
        next_token: str = None,
        page_size: int = None,
        path: str = None,
        remark: str = None,
        resource_directory_account_id: int = None,
        software_version: str = None,
        use_next_token: bool = None,
        uuid: str = None,
    ):
        # The page number of the returned results. Default value: **1**.
        self.current_page = current_page
        # Specifies whether fuzzy match is supported for the software name. Set the value to 1 to enable fuzzy match. Any other value or an empty value disables fuzzy match.
        self.extend = extend
        # The end timestamp of the software update. Unit: milliseconds.
        self.install_time_end = install_time_end
        # The start timestamp of the software update. Unit: milliseconds.
        self.install_time_start = install_time_start
        # The name of the software to query.
        self.name = name
        # The token that marks the starting position for the current read operation. An empty value indicates that the read operation starts from the beginning.
        # 
        # > You do not need to specify this parameter for the first call. The response will include a NextToken for the second call. Subsequent calls will also return a NextToken for the next call.
        self.next_token = next_token
        # The Settings for paging in a paged query. The number of Asset Fingerprints entries for software assets to return on each page. Default value: **10**, which indicates that 10 Asset Fingerprints entries for software assets are returned on each page.
        self.page_size = page_size
        # The installation path of the software.
        self.path = path
        # The name or IP address of the server to query.
        self.remark = remark
        # The ID of the member accounts in the Resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The version information of the software.
        self.software_version = software_version
        # Specifies whether to use the NextToken method to retrieve the asset list. If this parameter is used, TotalCount is not returned. Valid values:
        # 
        # - **true**: uses the NextToken method.
        # - **false**: does not use the NextToken method.
        self.use_next_token = use_next_token
        # The UUID of the server.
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

        if self.install_time_end is not None:
            result['InstallTimeEnd'] = self.install_time_end

        if self.install_time_start is not None:
            result['InstallTimeStart'] = self.install_time_start

        if self.name is not None:
            result['Name'] = self.name

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.path is not None:
            result['Path'] = self.path

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.software_version is not None:
            result['SoftwareVersion'] = self.software_version

        if self.use_next_token is not None:
            result['UseNextToken'] = self.use_next_token

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Extend') is not None:
            self.extend = m.get('Extend')

        if m.get('InstallTimeEnd') is not None:
            self.install_time_end = m.get('InstallTimeEnd')

        if m.get('InstallTimeStart') is not None:
            self.install_time_start = m.get('InstallTimeStart')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SoftwareVersion') is not None:
            self.software_version = m.get('SoftwareVersion')

        if m.get('UseNextToken') is not None:
            self.use_next_token = m.get('UseNextToken')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

