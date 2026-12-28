# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PauseClientRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        uuids: str = None,
        value: str = None,
    ):
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The list of servers for which you want to start or pause the agent.
        # > The value of this parameter must be in the standard UUID format (8-4-4-4-12) and must reference an asset registered in the Security Center asset list. You can call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to obtain the UUID from the Instances[].Uuid field in the response.
        # 
        # This parameter is required.
        self.uuids = uuids
        # The enabling status of the agent. Valid values:
        # - **0**: Shutdown.
        # - **1**: Enabled.
        # 
        # This parameter is required.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

