# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyLoginSwitchConfigRequest(DaraModel):
    def __init__(
        self,
        item: str = None,
        resource_directory_account_id: int = None,
        status: int = None,
    ):
        # Specifies the type of the switch to enable or disable. Valid values:
        # - **login_common_ip**: Unusual logon IP address alerts.
        # - **login_common_time**: Unusual logon time alerts.
        # - **login_common_account**: Unusual logon account alerts.
        # 
        # This parameter is required.
        self.item = item
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies the status of the switch to configure. Valid values:
        # - **0**: Disabled.
        # - **1**: Enabled.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.item is not None:
            result['Item'] = self.item

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Item') is not None:
            self.item = m.get('Item')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

