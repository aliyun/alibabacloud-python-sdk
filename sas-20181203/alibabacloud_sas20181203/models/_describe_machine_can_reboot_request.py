# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeMachineCanRebootRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        type: str = None,
        uuid: str = None,
    ):
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The type of vulnerability that requires a restart to take effect. Valid values:
        # - cve: Linux system vulnerability
        # - sys: Windows system vulnerability
        # 
        # This parameter is required. If you do not specify this parameter, the service returns an HTTP 400 fault with the error message "illegal parameter, param is type".
        self.type = type
        # The UUID of the machine to be restarted.
        # 
        # This parameter is required. If you do not specify this parameter, the service returns an HTTP 400 fault with the error message "illegal parameter, param is uuid".
        self.uuid = uuid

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

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

