# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class HandleUnknownThreatDetectEventRequest(DaraModel):
    def __init__(
        self,
        event_id_list: List[str] = None,
        handle_remark: str = None,
        resource_directory_account_id: int = None,
        status: int = None,
    ):
        # The list of event IDs.
        self.event_id_list = event_id_list
        # The handling remark.
        self.handle_remark = handle_remark
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The event handling status. Valid values:
        # 
        # - **1**: Unhandled.
        # - **2**: Blocked.
        # - **3**: Ignored.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_id_list is not None:
            result['EventIdList'] = self.event_id_list

        if self.handle_remark is not None:
            result['HandleRemark'] = self.handle_remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventIdList') is not None:
            self.event_id_list = m.get('EventIdList')

        if m.get('HandleRemark') is not None:
            self.handle_remark = m.get('HandleRemark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

