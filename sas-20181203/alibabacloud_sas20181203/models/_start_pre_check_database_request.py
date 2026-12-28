# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StartPreCheckDatabaseRequest(DaraModel):
    def __init__(
        self,
        database_type: str = None,
        instance_uuid: str = None,
        resource_directory_account_id: int = None,
        uni_region_id: str = None,
    ):
        # The database type. Valid values:
        # 
        # - **MYSQL**
        # - **MSSQL**
        # - **Oracle**
        # 
        # This parameter is required.
        self.database_type = database_type
        # The unique identifier of the database backup client on the server.
        # >You can call the [DescribeUniBackupDatabase](~~DescribeUniBackupDatabase~~) operation to retrieve this parameter.
        # 
        # This parameter is required.
        self.instance_uuid = instance_uuid
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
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
        if self.database_type is not None:
            result['DatabaseType'] = self.database_type

        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.uni_region_id is not None:
            result['UniRegionId'] = self.uni_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatabaseType') is not None:
            self.database_type = m.get('DatabaseType')

        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('UniRegionId') is not None:
            self.uni_region_id = m.get('UniRegionId')

        return self

