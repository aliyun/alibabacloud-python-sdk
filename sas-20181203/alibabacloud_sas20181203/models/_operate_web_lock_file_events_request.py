# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class OperateWebLockFileEventsRequest(DaraModel):
    def __init__(
        self,
        deal_all: int = None,
        event_ids: List[int] = None,
        operation_code: str = None,
        resource_directory_account_id: int = None,
    ):
        # Specifies whether to process all events. Valid values:
        # - **1**: Yes.
        # - **0**: No.
        # 
        # This parameter is required.
        self.deal_all = deal_all
        # The list of alert event IDs.
        # 
        # This parameter is required.
        self.event_ids = event_ids
        # Specifies the processing method for the alert event. Valid values:
        # 
        # - **mark_mis_info**: Marks the event as a false positive.
        # - **rm_mark_mis_info**: Unmarks the false positive.
        # - **offline_handled**: Indicates that the event is processed offline.
        # - **whitelist**: Adds the event to the whitelist.
        # - **rm_whitelist**: Removes the event from the whitelist.
        # 
        # This parameter is required.
        self.operation_code = operation_code
        # The ID of the Resource Directory member account (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deal_all is not None:
            result['DealAll'] = self.deal_all

        if self.event_ids is not None:
            result['EventIds'] = self.event_ids

        if self.operation_code is not None:
            result['OperationCode'] = self.operation_code

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DealAll') is not None:
            self.deal_all = m.get('DealAll')

        if m.get('EventIds') is not None:
            self.event_ids = m.get('EventIds')

        if m.get('OperationCode') is not None:
            self.operation_code = m.get('OperationCode')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

