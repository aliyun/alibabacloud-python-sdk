# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAppNetworkRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        end_time: int = None,
        resource_directory_account_id: int = None,
        start_time: int = None,
    ):
        # The ID of the container cluster to query.
        # > You can call the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to obtain this parameter.
        # This parameter is required. If it is not provided, the API returns HTTP 400 with error code -101.
        self.cluster_id = cluster_id
        # The timestamp of the end time. Unit: milliseconds.
        # 
        # > Both **StartTime** and **EndTime** are required. **StartTime** must be earlier than **EndTime**, and the interval between them cannot exceed 7 days. If either parameter is missing or the requirements are not met, the API returns HTTP 400 with error code -101.
        self.end_time = end_time
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The timestamp of the start time. Unit: milliseconds.
        # 
        # > Both **StartTime** and **EndTime** are required. **StartTime** must be earlier than **EndTime**, and the interval between them cannot exceed 7 days. If either parameter is missing or the requirements are not met, the API returns HTTP 400 with error code -101.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

