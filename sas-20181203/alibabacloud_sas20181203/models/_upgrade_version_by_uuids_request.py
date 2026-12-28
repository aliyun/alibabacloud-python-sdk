# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpgradeVersionByUuidsRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        upgrade_version: str = None,
        uuid_list: List[str] = None,
    ):
        # The ID of the member accounts in the resource folder. The member accounts are Alibaba Cloud accounts.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies the target version for the upgrade.
        # 
        # This parameter is required.
        self.upgrade_version = upgrade_version
        # Specifies the list of UUIDs of the assets to be checked.
        # 
        # This parameter is required.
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

        if self.upgrade_version is not None:
            result['UpgradeVersion'] = self.upgrade_version

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('UpgradeVersion') is not None:
            self.upgrade_version = m.get('UpgradeVersion')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

