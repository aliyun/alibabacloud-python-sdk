# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hbr20170908 import models as main_models
from darabonba.model import DaraModel

class CreatePolicyV2Request(DaraModel):
    def __init__(
        self,
        policy_description: str = None,
        policy_name: str = None,
        policy_type: str = None,
        rules: List[main_models.CreatePolicyV2RequestRules] = None,
    ):
        # The policy description.
        self.policy_description = policy_description
        # The policy name.
        self.policy_name = policy_name
        # The policy type. Valid values:
        # - **STANDARD**: general backup policy that supports backing up data sources other than ECS instances.
        # - **UDM_ECS_ONLY**: ECS instance backup policy that supports backing up only ECS instances.
        # 
        # If you do not specify the policy type, Cloud Backup automatically sets the policy type based on whether a backup vault is specified in the policy rules:
        # - If a backup vault is specified in the policy rules: **STANDARD**.
        # - If no backup vault is specified in the policy rules: **UDM_ECS_ONLY**.
        self.policy_type = policy_type
        # The list of policy rules.
        self.rules = rules

    def validate(self):
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy_description is not None:
            result['PolicyDescription'] = self.policy_description

        if self.policy_name is not None:
            result['PolicyName'] = self.policy_name

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        result['Rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['Rules'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PolicyDescription') is not None:
            self.policy_description = m.get('PolicyDescription')

        if m.get('PolicyName') is not None:
            self.policy_name = m.get('PolicyName')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.CreatePolicyV2RequestRules()
                self.rules.append(temp_model.from_map(k1))

        return self

class CreatePolicyV2RequestRules(DaraModel):
    def __init__(
        self,
        archive_days: int = None,
        backup_type: str = None,
        data_source_filters: List[main_models.CreatePolicyV2RequestRulesDataSourceFilters] = None,
        immutable: bool = None,
        keep_latest_snapshots: int = None,
        replication_region_id: str = None,
        retention: int = None,
        retention_rules: List[main_models.CreatePolicyV2RequestRulesRetentionRules] = None,
        rule_type: str = None,
        schedule: str = None,
        tag_filters: List[main_models.CreatePolicyV2RequestRulesTagFilters] = None,
        vault_id: str = None,
    ):
        # The number of days after a backup is completed before it is automatically transitioned to the archive tier. This parameter is required only when **RuleType** is set to **TRANSITION**. The backup must be retained in the standard tier for at least 30 days and in the archive tier for at least 60 days after the transition. Unit: days.
        self.archive_days = archive_days
        # The backup type. This parameter is required only when **RuleType** is set to **BACKUP**. A value of **COMPLETE** indicates a full backup.
        self.backup_type = backup_type
        # The data source filtering rules. This parameter is required only when **RuleType** is set to **TAG**.
        self.data_source_filters = data_source_filters
        # Specifies whether to enable backup locking. This parameter is required only when **PolicyType** is set to **UDM_ECS_ONLY** and **RuleType** is set to **SECURITY**.
        self.immutable = immutable
        # Specifies whether to retain at least one backup version. Valid values:
        # - 0: do not retain.
        # - 1: retain.
        self.keep_latest_snapshots = keep_latest_snapshots
        # The ID of the destination region for replication. This parameter is required only when **RuleType** is set to **REPLICATION**.
        self.replication_region_id = replication_region_id
        # The retention period. This parameter is required only when **RuleType** is set to **BACKUP**, **TRANSITION**, or **REPLICATION**.
        # - If **RuleType** is set to **BACKUP**: the retention period of the backup. The priority is lower than the Retention parameter of the rule where **RuleType** is set to **TRANSITION**. Minimum value: 1. Maximum value: 364635. Unit: days.
        # - If **RuleType** is set to **TRANSITION**: the retention period of the backup. Minimum value: 1. Maximum value: 364635. Unit: days.
        # - If **RuleType** is set to **REPLICATION**: the retention period for cross-region backup. Minimum value: 1. Maximum value: 364635. Unit: days.
        self.retention = retention
        # The special retention rules. This parameter is required only when **RuleType** is set to **TRANSITION**.
        self.retention_rules = retention_rules
        # The rule type. Each policy must contain at least one **BACKUP** rule and exactly one **TRANSITION** rule. Valid values:
        # - **BACKUP**: backup rule.
        # - **TRANSITION**: lifecycle rule.
        # - **REPLICATION**: replication rule.
        # - **TAG**: tag-based resource association rule.
        # 
        # This parameter is required.
        self.rule_type = rule_type
        # The backup schedule. This parameter is required only when **RuleType** is set to **BACKUP**. Valid formats:
        # - `I|{startTime}|{interval}`: executes a backup job at an interval of {interval} starting from {startTime}. For example, `I|1631685600|P1D` indicates that a backup is performed every day starting from 14:00:00 on September 15, 2021.
        # 
        #   * startTime: the start time of the backup. The value is a UNIX timestamp in seconds.
        #   * interval: the ISO 8601 time interval. For example, `PT1H` indicates an interval of one hour, and `P1D` indicates an interval of one day.
        # - `C|{startTime}|{crontab}`: executes a backup job based on the {crontab} expression starting from {startTime}. For example, `C|1631685600|0 0 2 ? * 3,5,7` indicates that a backup is performed at 02:00:00 every Tuesday, Thursday, and Saturday starting from 14:00:00 on September 15, 2021.
        #   * startTime: the start time of the backup. The value is a UNIX timestamp in seconds.
        #   * crontab: the crontab expression. For example, `0 0 2 ? * 3,5,7` indicates 02:00:00 every Tuesday, Thursday, and Saturday.
        # 
        # Missed backup jobs are not compensated. If the previous backup job is not completed, the next backup job is not triggered.
        self.schedule = schedule
        # The resource tag filtering rules. This parameter is required only when **RuleType** is set to **TAG**.
        self.tag_filters = tag_filters
        # The ID of the backup vault. This parameter is required only when **RuleType** is set to **BACKUP**.
        self.vault_id = vault_id

    def validate(self):
        if self.data_source_filters:
            for v1 in self.data_source_filters:
                 if v1:
                    v1.validate()
        if self.retention_rules:
            for v1 in self.retention_rules:
                 if v1:
                    v1.validate()
        if self.tag_filters:
            for v1 in self.tag_filters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.archive_days is not None:
            result['ArchiveDays'] = self.archive_days

        if self.backup_type is not None:
            result['BackupType'] = self.backup_type

        result['DataSourceFilters'] = []
        if self.data_source_filters is not None:
            for k1 in self.data_source_filters:
                result['DataSourceFilters'].append(k1.to_map() if k1 else None)

        if self.immutable is not None:
            result['Immutable'] = self.immutable

        if self.keep_latest_snapshots is not None:
            result['KeepLatestSnapshots'] = self.keep_latest_snapshots

        if self.replication_region_id is not None:
            result['ReplicationRegionId'] = self.replication_region_id

        if self.retention is not None:
            result['Retention'] = self.retention

        result['RetentionRules'] = []
        if self.retention_rules is not None:
            for k1 in self.retention_rules:
                result['RetentionRules'].append(k1.to_map() if k1 else None)

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        if self.schedule is not None:
            result['Schedule'] = self.schedule

        result['TagFilters'] = []
        if self.tag_filters is not None:
            for k1 in self.tag_filters:
                result['TagFilters'].append(k1.to_map() if k1 else None)

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArchiveDays') is not None:
            self.archive_days = m.get('ArchiveDays')

        if m.get('BackupType') is not None:
            self.backup_type = m.get('BackupType')

        self.data_source_filters = []
        if m.get('DataSourceFilters') is not None:
            for k1 in m.get('DataSourceFilters'):
                temp_model = main_models.CreatePolicyV2RequestRulesDataSourceFilters()
                self.data_source_filters.append(temp_model.from_map(k1))

        if m.get('Immutable') is not None:
            self.immutable = m.get('Immutable')

        if m.get('KeepLatestSnapshots') is not None:
            self.keep_latest_snapshots = m.get('KeepLatestSnapshots')

        if m.get('ReplicationRegionId') is not None:
            self.replication_region_id = m.get('ReplicationRegionId')

        if m.get('Retention') is not None:
            self.retention = m.get('Retention')

        self.retention_rules = []
        if m.get('RetentionRules') is not None:
            for k1 in m.get('RetentionRules'):
                temp_model = main_models.CreatePolicyV2RequestRulesRetentionRules()
                self.retention_rules.append(temp_model.from_map(k1))

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        if m.get('Schedule') is not None:
            self.schedule = m.get('Schedule')

        self.tag_filters = []
        if m.get('TagFilters') is not None:
            for k1 in m.get('TagFilters'):
                temp_model = main_models.CreatePolicyV2RequestRulesTagFilters()
                self.tag_filters.append(temp_model.from_map(k1))

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        return self

class CreatePolicyV2RequestRulesTagFilters(DaraModel):
    def __init__(
        self,
        key: str = None,
        operator: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag matching rule. Valid values:
        # - **EQUAL**: matches the tag key and tag value.
        # - **NOT**: matches the tag key but not the tag value.
        self.operator = operator
        # The tag value. An empty value indicates any value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreatePolicyV2RequestRulesRetentionRules(DaraModel):
    def __init__(
        self,
        advanced_retention_type: str = None,
        retention: int = None,
        which_snapshot: int = None,
    ):
        # The type of the special retention rule. Valid values:
        # - **DAILY**: daily backup.
        # - **WEEKLY**: weekly backup.
        # - **MONTHLY**: monthly backup.
        # - **YEARLY**: yearly backup.
        self.advanced_retention_type = advanced_retention_type
        # The special retention period of the backup. Minimum value: 1. Unit: days.
        self.retention = retention
        # The sequence number of the backup to which the rule applies. Currently, only the first backup is supported. Set the value to 1.
        self.which_snapshot = which_snapshot

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.advanced_retention_type is not None:
            result['AdvancedRetentionType'] = self.advanced_retention_type

        if self.retention is not None:
            result['Retention'] = self.retention

        if self.which_snapshot is not None:
            result['WhichSnapshot'] = self.which_snapshot

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdvancedRetentionType') is not None:
            self.advanced_retention_type = m.get('AdvancedRetentionType')

        if m.get('Retention') is not None:
            self.retention = m.get('Retention')

        if m.get('WhichSnapshot') is not None:
            self.which_snapshot = m.get('WhichSnapshot')

        return self

class CreatePolicyV2RequestRulesDataSourceFilters(DaraModel):
    def __init__(
        self,
        account_scope: str = None,
        accounts: List[main_models.CreatePolicyV2RequestRulesDataSourceFiltersAccounts] = None,
        data_source_ids: List[str] = None,
        source_type: str = None,
    ):
        # The account scope to which the policy applies.
        self.account_scope = account_scope
        # The list of account information in the data source filtering conditions.
        self.accounts = accounts
        # **[Deprecated]**
        self.data_source_ids = data_source_ids
        # The data source type. Valid values:
        # - **UDM_ECS**: ECS instance backup, supported only when **PolicyType** is set to **UDM_ECS_ONLY**.
        # - **OSS**: OSS backup, supported only when **PolicyType** is set to **STANDARD**.
        # - **NAS**: NAS backup, supported only when **PolicyType** is set to **STANDARD**.
        # - **ECS_FILE**: ECS File Backup Standard Edition, supported only when **PolicyType** is set to **STANDARD**.
        # - **OTS**: Tablestore backup, supported only when **PolicyType** is set to **STANDARD**.
        # - **CPFS**: agentless CPFS backup, supported only when **PolicyType** is set to **STANDARD**.
        self.source_type = source_type

    def validate(self):
        if self.accounts:
            for v1 in self.accounts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_scope is not None:
            result['AccountScope'] = self.account_scope

        result['Accounts'] = []
        if self.accounts is not None:
            for k1 in self.accounts:
                result['Accounts'].append(k1.to_map() if k1 else None)

        if self.data_source_ids is not None:
            result['DataSourceIds'] = self.data_source_ids

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountScope') is not None:
            self.account_scope = m.get('AccountScope')

        self.accounts = []
        if m.get('Accounts') is not None:
            for k1 in m.get('Accounts'):
                temp_model = main_models.CreatePolicyV2RequestRulesDataSourceFiltersAccounts()
                self.accounts.append(temp_model.from_map(k1))

        if m.get('DataSourceIds') is not None:
            self.data_source_ids = m.get('DataSourceIds')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        return self

class CreatePolicyV2RequestRulesDataSourceFiltersAccounts(DaraModel):
    def __init__(
        self,
        cross_account_role_name: str = None,
        cross_account_type: str = None,
        cross_account_user_id: int = None,
    ):
        # The name of the RAM role created in the account that owns the resources to be backed up.
        self.cross_account_role_name = cross_account_role_name
        # The account association type, which is used to distinguish between the current account and cross-account.
        self.cross_account_type = cross_account_type
        # The Alibaba Cloud account ID of the account that owns the resources to be backed up.
        self.cross_account_user_id = cross_account_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cross_account_role_name is not None:
            result['CrossAccountRoleName'] = self.cross_account_role_name

        if self.cross_account_type is not None:
            result['CrossAccountType'] = self.cross_account_type

        if self.cross_account_user_id is not None:
            result['CrossAccountUserId'] = self.cross_account_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CrossAccountRoleName') is not None:
            self.cross_account_role_name = m.get('CrossAccountRoleName')

        if m.get('CrossAccountType') is not None:
            self.cross_account_type = m.get('CrossAccountType')

        if m.get('CrossAccountUserId') is not None:
            self.cross_account_user_id = m.get('CrossAccountUserId')

        return self

