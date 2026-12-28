# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyUniBackupPolicyShrinkRequest(DaraModel):
    def __init__(
        self,
        account_name: str = None,
        account_password: str = None,
        full_plan_shrink: str = None,
        inc_plan_shrink: str = None,
        policy_id: int = None,
        policy_name: str = None,
        policy_status: str = None,
        resource_directory_account_id: int = None,
        retention: int = None,
        speed_limiter: int = None,
    ):
        # The name of the database account.
        self.account_name = account_name
        # The password of the database account.
        self.account_password = account_password
        # The full backup policy. The value is in JSON format and contains the following fields:
        # 
        # - **start**: the backup start time.
        # - **interval**: the interval.
        # - **type**: the unit of the interval.
        # - **days**: the days of the week when the backup is performed.
        self.full_plan_shrink = full_plan_shrink
        # The incremental backup policy. The value is in JSON format and contains the following fields:
        # - **start**: the backup start time.
        # - **interval**: the interval.
        # - **type**: the unit of the interval.
        # - **days**: the days of the week when the backup is performed.
        self.inc_plan_shrink = inc_plan_shrink
        # The ID of the database anti-ransomware backup policy.
        # > You can call the [DescribeUniBackupPolicies](~~DescribeUniBackupPolicies~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.policy_id = policy_id
        # The name of the database anti-ransomware backup policy.
        self.policy_name = policy_name
        # The status of the policy. Valid values:
        # - **enabled**: The policy is enabled.
        # - **disabled**: The policy is disabled.
        self.policy_status = policy_status
        # The ID of the member accounts (Alibaba Cloud account) in the resource folder.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The retention period of backup snapshots, in days.
        self.retention = retention
        # The network bandwidth throttling for backups. Unit: bytes.
        self.speed_limiter = speed_limiter

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.account_password is not None:
            result['AccountPassword'] = self.account_password

        if self.full_plan_shrink is not None:
            result['FullPlan'] = self.full_plan_shrink

        if self.inc_plan_shrink is not None:
            result['IncPlan'] = self.inc_plan_shrink

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.policy_name is not None:
            result['PolicyName'] = self.policy_name

        if self.policy_status is not None:
            result['PolicyStatus'] = self.policy_status

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.retention is not None:
            result['Retention'] = self.retention

        if self.speed_limiter is not None:
            result['SpeedLimiter'] = self.speed_limiter

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('AccountPassword') is not None:
            self.account_password = m.get('AccountPassword')

        if m.get('FullPlan') is not None:
            self.full_plan_shrink = m.get('FullPlan')

        if m.get('IncPlan') is not None:
            self.inc_plan_shrink = m.get('IncPlan')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('PolicyName') is not None:
            self.policy_name = m.get('PolicyName')

        if m.get('PolicyStatus') is not None:
            self.policy_status = m.get('PolicyStatus')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Retention') is not None:
            self.retention = m.get('Retention')

        if m.get('SpeedLimiter') is not None:
            self.speed_limiter = m.get('SpeedLimiter')

        return self

