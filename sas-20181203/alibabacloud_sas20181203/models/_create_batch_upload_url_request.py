# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateBatchUploadUrlRequest(DaraModel):
    def __init__(
        self,
        md_5list: List[str] = None,
        resource_directory_account_id: int = None,
        type: int = None,
    ):
        # The list of file MD5 hashes.
        # 
        # This parameter is required.
        self.md_5list = md_5list
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # >Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The file type. Valid values:
        # 
        # - **0**: unknown file type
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
        if self.md_5list is not None:
            result['Md5List'] = self.md_5list

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Md5List') is not None:
            self.md_5list = m.get('Md5List')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

