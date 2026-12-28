# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryPreCheckDatabaseRequest(DaraModel):
    def __init__(
        self,
        instance_uuid: str = None,
        resource_directory_account_id: int = None,
        task_id: str = None,
        uni_region_id: str = None,
    ):
        # The unique identifier of the database backup client on the server.
        # > You can call the [DescribeUniBackupDatabase](~~DescribeUniBackupDatabase~~) operation to obtain this parameter.
        # 
        # You must specify at least one of TaskId and InstanceUuid. If neither is specified, the API returns HTTP 400 with the error code -106.
        self.instance_uuid = instance_uuid
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the database precheck task.
        # > You can call the [StartPreCheckDatabase](~~StartPreCheckDatabase~~) operation to obtain this parameter.
        # 
        # You must specify at least one of TaskId and InstanceUuid. If neither is specified, the API returns HTTP 400 with the error code -106.
        # 
        # Call DescribeUniBackupDatabase to obtain the InstanceUuid, and then pass it to StartPreCheckDatabase. The CreateMark returned by StartPreCheckDatabase is the TaskId required for this operation.
        self.task_id = task_id
        # The region ID of the database server.
        # 
        # This parameter is required.
        self.uni_region_id = uni_region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.uni_region_id is not None:
            result['UniRegionId'] = self.uni_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UniRegionId') is not None:
            self.uni_region_id = m.get('UniRegionId')

        return self

