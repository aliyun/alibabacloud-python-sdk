# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePropertyCountRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        type: str = None,
        uuid_list: str = None,
    ):
        self.resource_directory_account_id = resource_directory_account_id
        # The fingerprint type. Separate multiple values with commas. Valid values:
        # 
        # - **port**: Port.
        # - **process**: Process.
        # - **software**: Software.
        # - **user**: Account.
        # - **cron**: Scheduled task.
        # - **sca**: Middleware.
        # - **web**: Website.
        # - **database**: Database.
        # - **lkm**: Kernel module.
        # - **autorun**: Startup item.
        # - **web_server**: Web service.
        self.type = type
        # The UUIDs of the assets to query. Separate multiple UUIDs with commas.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

