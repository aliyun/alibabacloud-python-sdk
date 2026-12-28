# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class OperateUnknownThreatDetectMachineRequest(DaraModel):
    def __init__(
        self,
        operate_type: str = None,
        resource_directory_account_id: int = None,
        status: str = None,
        uuid_list: List[str] = None,
    ):
        # The operation type. Valid values:
        # - **restart_study**: Restarts learning.
        # - **increment_study**: Performs incremental learning.
        # - **change_status**: Changes the status.
        # 
        # This parameter is required. If it is not provided, the service returns an InvalidOperateType fault (HTTP 400) with the error message "operateType must not be null!".
        self.operate_type = operate_type
        # The ID of the member accounts in the resource folder (Alibaba Cloud account). You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The target status. Valid values:
        # - **monitoring**: Monitoring.
        # - **blocking**: Blocking.
        self.status = status
        # The list of server UUIDs. This parameter is required. If it is not provided, the service returns an InvalidUuid fault (HTTP 400) with the error message "uuid must not be null!". The UUIDs must belong to registered server assets under the current account. You can obtain the UUIDs by invoking the DescribeCloudCenterInstances operation. The assets must be connected to intelligent behavior analytics (unknown threat detection). The server verifies that each UUID has a corresponding server record under the current account. You cannot perform operations on assets that are not connected.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.operate_type is not None:
            result['OperateType'] = self.operate_type

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OperateType') is not None:
            self.operate_type = m.get('OperateType')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

