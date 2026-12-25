# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeClusterNetworkRequest(DaraModel):
    def __init__(
        self,
        end_time: int = None,
        resource_directory_account_id: int = None,
        start_time: int = None,
    ):
        # The end timestamp. Unit: milliseconds.
        # 
        # > The difference between the start timestamp and end timestamp cannot exceed **7** days.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The ID of the member account in the resource folder (Alibaba Cloud account).
        # >You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The start timestamp. Unit: milliseconds.
        # 
        # > The difference between the start timestamp and end timestamp cannot exceed **7** days.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

