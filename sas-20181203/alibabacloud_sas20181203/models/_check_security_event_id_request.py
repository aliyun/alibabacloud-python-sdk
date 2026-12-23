# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CheckSecurityEventIdRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        security_event_ids: List[str] = None,
        uuid: str = None,
    ):
        # The ID of the member accounts (Alibaba Cloud account) in the resource folder.
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The IDs of the alert events to verify. You can specify up to 100 alert event IDs. If this parameter is left empty, the verification result **Data** defaults to **false**, which indicates that the events do not belong to the server.
        # > Call the [DescribeSuspEvents](~~DescribeSuspEvents~~) operation to query this parameter.
        self.security_event_ids = security_event_ids
        # The UUID of the server to verify.
        # > Call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to query this parameter.
        # 
        # This parameter is required.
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

        if self.security_event_ids is not None:
            result['SecurityEventIds'] = self.security_event_ids

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SecurityEventIds') is not None:
            self.security_event_ids = m.get('SecurityEventIds')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

