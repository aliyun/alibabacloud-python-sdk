# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListUnfinishedOnceTaskRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        target: str = None,
        task_type: str = None,
    ):
        # The ID of the member account in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The value of the target object. This parameter is required for all TaskType values. If this parameter is not provided, the service returns HTTP 400 with the error code -101 (ILLEGAL_PARAM). The semantics of the value vary based on TaskType:
        # 
        # - If TaskType is set to IMAGE_SCAN, provide the image digest.
        # - If TaskType is set to ASSETS_COLLECTION, provide the machine UUID.
        self.target = target
        # The task type. Valid values:
        # - **ASSETS_COLLECTION**: asset collection task
        # - **IMAGE_SCAN**: image scan task
        # 
        # This parameter is required.
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.target is not None:
            result['Target'] = self.target

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

