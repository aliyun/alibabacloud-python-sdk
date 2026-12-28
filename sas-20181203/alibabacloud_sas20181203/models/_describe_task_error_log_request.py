# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeTaskErrorLogRequest(DaraModel):
    def __init__(
        self,
        build_task_id: str = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the image fix task.
        # 
        # > You can obtain the BuildTaskId by calling the [DescribeImageFixTask](~~DescribeImageFixTask~~) operation to query image vulnerability fix tasks.
        # 
        # This parameter is required.
        self.build_task_id = build_task_id
        # The ID of the member account of the resource directory (Alibaba Cloud account).
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.build_task_id is not None:
            result['BuildTaskId'] = self.build_task_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BuildTaskId') is not None:
            self.build_task_id = m.get('BuildTaskId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

