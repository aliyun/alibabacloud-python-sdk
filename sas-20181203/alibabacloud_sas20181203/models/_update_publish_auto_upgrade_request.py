# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdatePublishAutoUpgradeRequest(DaraModel):
    def __init__(
        self,
        auto_upgrade: int = None,
        resource_directory_account_id: int = None,
    ):
        # Specifies whether to enable automatic upgrades. Valid values:
        # 
        # - **1**: Enabled.
        # - **0**: Disabled.
        self.auto_upgrade = auto_upgrade
        # The ID of the member accounts in the resource folder, which is an Alibaba Cloud account.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_upgrade is not None:
            result['AutoUpgrade'] = self.auto_upgrade

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoUpgrade') is not None:
            self.auto_upgrade = m.get('AutoUpgrade')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

