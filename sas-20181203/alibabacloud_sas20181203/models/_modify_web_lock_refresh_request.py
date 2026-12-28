# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyWebLockRefreshRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        uuid: str = None,
    ):
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The UUID of the server for which you want to refresh the web tamper-proofing configuration.
        # 
        # > You can call the [DescribeWebLockBindList](~~DescribeWebLockBindList~~) operation to query the list of servers that are configured with web tamper-proofing.
        # 
        # This parameter is required. If this parameter is not specified, the service returns an HTTP 500 InternalError.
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

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

