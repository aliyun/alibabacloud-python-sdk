# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteInterceptionTargetRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        target_ids: str = None,
    ):
        # The ID of the member accounts in the resource folder (Alibaba Cloud accounts).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The list of IDs of the network objects to be deleted.
        # > You can call the [ListInterceptionTargetPage](~~ListInterceptionTargetPage~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.target_ids = target_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.target_ids is not None:
            result['TargetIds'] = self.target_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TargetIds') is not None:
            self.target_ids = m.get('TargetIds')

        return self

