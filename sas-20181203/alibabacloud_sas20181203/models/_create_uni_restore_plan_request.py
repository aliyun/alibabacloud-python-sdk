# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateUniRestorePlanRequest(DaraModel):
    def __init__(
        self,
        database: str = None,
        instance_uuid: str = None,
        policy_id: int = None,
        reset_scn: str = None,
        reset_time: str = None,
        resource_directory_account_id: int = None,
        restore_info: str = None,
        time_point: int = None,
    ):
        # The name of the database.
        self.database = database
        # The unique identifier of the database backup client on the target server for restoration.
        # > You can call the [DescribeUniBackupDatabase](~~DescribeUniBackupDatabase~~) operation to obtain this parameter.
        self.instance_uuid = instance_uuid
        # The ID of the database anti-ransomware backup policy.
        # > You can call the [DescribeUniBackupPolicies](~~DescribeUniBackupPolicies~~) operation to obtain this parameter.
        # 
        # Before you call this operation, complete the following steps in sequence:
        # 
        # 1. Install the Security Center agent on the ECS instance and deploy a MySQL, Oracle, or MSSQL database.
        # 2. Call the StartDiscoverDatabaseTask operation to discover the database.
        # 3. Call the CreateUniBackupPolicy operation to create a backup policy and obtain the PolicyId.
        # 4. Wait for the policy to complete at least one successful backup.
        # 
        # Dependency sequence: Database and agent preparation → Database discovery → Backup policy creation → Successful backup → Restoration plan creation.
        # 
        # This parameter is required.
        self.policy_id = policy_id
        # The **reset_scn** value of the selected record in the queried restorable points in time for an Oracle database backup.
        # > You can call the [DescribeUniRecoverableList](~~DescribeUniRecoverableList~~) operation to obtain this parameter.
        self.reset_scn = reset_scn
        # The **reset_time** value of the selected record in the queried restorable points in time for an Oracle database backup.
        # > You can call the [DescribeUniRecoverableList](~~DescribeUniRecoverableList~~) operation to obtain this parameter. The format is YYYY-MM-DD HH:mm:ss.
        self.reset_time = reset_time
        # The ID of the member accounts (Alibaba Cloud account) in the resource folder.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The database restoration information when the restored database type is MSSQL. The value is a JSON string that contains the following fields:
        # - **name**: The name of the database.
        # - **files**: The path of the database files.
        # > You can call the [DescribeUniRecoverableList](~~DescribeUniRecoverableList~~) operation to obtain this parameter.
        self.restore_info = restore_info
        # The restoration point in time.
        # > You can call the [DescribeRestorePlans](~~DescribeRestorePlans~~) operation to obtain this parameter. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.time_point = time_point

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.database is not None:
            result['Database'] = self.database

        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.reset_scn is not None:
            result['ResetScn'] = self.reset_scn

        if self.reset_time is not None:
            result['ResetTime'] = self.reset_time

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.restore_info is not None:
            result['RestoreInfo'] = self.restore_info

        if self.time_point is not None:
            result['TimePoint'] = self.time_point

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Database') is not None:
            self.database = m.get('Database')

        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('ResetScn') is not None:
            self.reset_scn = m.get('ResetScn')

        if m.get('ResetTime') is not None:
            self.reset_time = m.get('ResetTime')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RestoreInfo') is not None:
            self.restore_info = m.get('RestoreInfo')

        if m.get('TimePoint') is not None:
            self.time_point = m.get('TimePoint')

        return self

