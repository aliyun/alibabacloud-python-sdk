# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AddFileProtectBindMachineRequest(DaraModel):
    def __init__(
        self,
        alert_uuids: List[str] = None,
        block_uuids: List[str] = None,
        none_uuids: List[str] = None,
        resource_directory_account_id: int = None,
    ):
        # The list of servers for which the alert protection level is enabled.
        self.alert_uuids = alert_uuids
        # The list of servers for which tamper-proofing is enabled.
        self.block_uuids = block_uuids
        # The list of servers for which the file protection feature is disabled.
        self.none_uuids = none_uuids
        # The ID of member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_uuids is not None:
            result['AlertUuids'] = self.alert_uuids

        if self.block_uuids is not None:
            result['BlockUuids'] = self.block_uuids

        if self.none_uuids is not None:
            result['NoneUuids'] = self.none_uuids

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertUuids') is not None:
            self.alert_uuids = m.get('AlertUuids')

        if m.get('BlockUuids') is not None:
            self.block_uuids = m.get('BlockUuids')

        if m.get('NoneUuids') is not None:
            self.none_uuids = m.get('NoneUuids')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

