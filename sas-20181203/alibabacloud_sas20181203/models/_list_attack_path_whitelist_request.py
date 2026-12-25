# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAttackPathWhitelistRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        lang: str = None,
        page_size: int = None,
        path_name_desc: str = None,
        path_type: str = None,
        resource_directory_account_id: int = None,
        whitelist_name: str = None,
    ):
        # The Settings of the page number for the current page during paging in a paged query. Default value: **1**.
        self.current_page = current_page
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The maximum number of entries displayed per page during paging in a paged query. Default value: 20.
        self.page_size = page_size
        # The path name description. You can call [ListAvailableAttackPath](~~ListAvailableAttackPath~~) to query the path name description.
        self.path_name_desc = path_name_desc
        # The path type. You can call [ListAvailableAttackPath](~~ListAvailableAttackPath~~) to query the path type.
        self.path_type = path_type
        # The member accounts ID in the resource folder (Alibaba Cloud account). You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The whitelist name.
        self.whitelist_name = whitelist_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.path_name_desc is not None:
            result['PathNameDesc'] = self.path_name_desc

        if self.path_type is not None:
            result['PathType'] = self.path_type

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.whitelist_name is not None:
            result['WhitelistName'] = self.whitelist_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PathNameDesc') is not None:
            self.path_name_desc = m.get('PathNameDesc')

        if m.get('PathType') is not None:
            self.path_type = m.get('PathType')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('WhitelistName') is not None:
            self.whitelist_name = m.get('WhitelistName')

        return self

