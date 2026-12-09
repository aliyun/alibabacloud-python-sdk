# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateBackupJobShrinkRequest(DaraModel):
    def __init__(
        self,
        backup_type: str = None,
        cluster_id: str = None,
        container_cluster_id: str = None,
        container_resources: str = None,
        cross_account_role_name: str = None,
        cross_account_type: str = None,
        cross_account_user_id: int = None,
        detail_shrink: str = None,
        exclude: str = None,
        include: str = None,
        initiated_by_ack: bool = None,
        instance_id: str = None,
        job_name: str = None,
        options: str = None,
        retention: int = None,
        source_type: str = None,
        speed_limit: str = None,
        vault_id: str = None,
    ):
        # The backup type. This parameter is required when SourceType is set to UDM_ECS. Valid values:
        # * **COMPLETE**: full backup.
        self.backup_type = backup_type
        # Not required.
        self.cluster_id = cluster_id
        # Not required.
        self.container_cluster_id = container_cluster_id
        # Not required.
        self.container_resources = container_resources
        # The name of the RAM role created in the original account for the cross-account backup managed by the current account.
        self.cross_account_role_name = cross_account_role_name
        # The cross-account backup type. Valid values: 
        # - SELF_ACCOUNT: backup within the current account.
        # - CROSS_ACCOUNT: cross-account backup.
        self.cross_account_type = cross_account_type
        # The ID of the original account for the cross-account backup managed by the current account.
        self.cross_account_user_id = cross_account_user_id
        # The details of the backup job. This parameter is required when **SourceType** is set to **UDM_ECS**.
        # The value is a JSON character string.
        # 
        # * doCopy: Specifies whether to enable cross-region replication.
        # * destinationRegionId: The destination region for cross-region replication.
        # * destinationRetention: The retention period of copy backup points for cross-region replication.
        # * diskIdList: The IDs of the cloud disks to be backed up. If this parameter is left empty, all cloud disks are backed up.
        # * snapshotGroup: Specifies whether to use a consistent snapshot group. This takes effect only when all cloud disks of the instance are ESSDs.
        # * appConsistent: Specifies whether to enable application consistency. This parameter must be used together with the preScriptPath and postScriptPath parameters.
        # * preScriptPath: The path of the pre-freeze script.
        # * postScriptPath: The path of the post-thaw script.
        # * enableWriters: This parameter is required only when **AppConsistent** is set to **true**. Specifies whether to configure the Settings for application-consistent snapshots. Default value: true.
        #   * true: creates an application-consistent snapshot.
        #   * false: creates a file system-consistent snapshot.
        # * enableFsFreeze: This parameter is required only when **AppConsistent** is set to **true**. Specifies whether to use the FsFreeze mechanism of Linux to ensure read consistency of the file system before an application-consistent snapshot is created. Default value: true.
        # * timeoutSeconds: This parameter is required only when **AppConsistent** is set to **true**. The I/O freeze timeout period. Default value: 30. Unit: seconds.
        self.detail_shrink = detail_shrink
        # The paths to be excluded from the backup. All files in the specified paths are not backed up. This parameter does not take effect when **SourceType** is set to **UDM_ECS**. The value can be up to 255 characters in length.
        self.exclude = exclude
        # The paths to be backed up. All files in the specified paths are backed up. This parameter does not take effect when **SourceType** is set to **UDM_ECS**. The value can be up to 255 characters in length.
        self.include = include
        # Set this parameter to false or leave it empty.
        self.initiated_by_ack = initiated_by_ack
        # The ECS instance ID. This parameter is required when **SourceType** is set to **UDM_ECS**.
        self.instance_id = instance_id
        # The name of the backup job.
        self.job_name = job_name
        # Not required.
        self.options = options
        # The retention period of the backup. Unit: days. Valid values: 1 to 364635, which is approximately 999 years. A value of -1 indicates that the backup never expires. If you set this parameter to 0 or other invalid values, the request is rejected and a BadRequest error is returned.
        self.retention = retention
        # The type of the data source. Valid values:
        #   - **UDM_ECS**: full backup of an ECS instance.
        # 
        # This parameter is required.
        self.source_type = source_type
        # The throttling for backup traffic. This parameter does not take effect when **SourceType** is set to **UDM_ECS**. The format is `{start}|{end}|{bandwidth}`. Separate multiple throttling configurations with vertical bars (|). The time periods of different configurations cannot overlap.
        # 
        # - **start**: The start hour.
        # - **end**: The end hour.
        # - **bandwidth**: The bandwidth limit. Unit: KB/s.
        self.speed_limit = speed_limit
        # The ID of the backup vault.
        # This parameter is not required when SourceType is set to UDM_ECS.
        self.vault_id = vault_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_type is not None:
            result['BackupType'] = self.backup_type

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.container_cluster_id is not None:
            result['ContainerClusterId'] = self.container_cluster_id

        if self.container_resources is not None:
            result['ContainerResources'] = self.container_resources

        if self.cross_account_role_name is not None:
            result['CrossAccountRoleName'] = self.cross_account_role_name

        if self.cross_account_type is not None:
            result['CrossAccountType'] = self.cross_account_type

        if self.cross_account_user_id is not None:
            result['CrossAccountUserId'] = self.cross_account_user_id

        if self.detail_shrink is not None:
            result['Detail'] = self.detail_shrink

        if self.exclude is not None:
            result['Exclude'] = self.exclude

        if self.include is not None:
            result['Include'] = self.include

        if self.initiated_by_ack is not None:
            result['InitiatedByAck'] = self.initiated_by_ack

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.job_name is not None:
            result['JobName'] = self.job_name

        if self.options is not None:
            result['Options'] = self.options

        if self.retention is not None:
            result['Retention'] = self.retention

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.speed_limit is not None:
            result['SpeedLimit'] = self.speed_limit

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackupType') is not None:
            self.backup_type = m.get('BackupType')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ContainerClusterId') is not None:
            self.container_cluster_id = m.get('ContainerClusterId')

        if m.get('ContainerResources') is not None:
            self.container_resources = m.get('ContainerResources')

        if m.get('CrossAccountRoleName') is not None:
            self.cross_account_role_name = m.get('CrossAccountRoleName')

        if m.get('CrossAccountType') is not None:
            self.cross_account_type = m.get('CrossAccountType')

        if m.get('CrossAccountUserId') is not None:
            self.cross_account_user_id = m.get('CrossAccountUserId')

        if m.get('Detail') is not None:
            self.detail_shrink = m.get('Detail')

        if m.get('Exclude') is not None:
            self.exclude = m.get('Exclude')

        if m.get('Include') is not None:
            self.include = m.get('Include')

        if m.get('InitiatedByAck') is not None:
            self.initiated_by_ack = m.get('InitiatedByAck')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('JobName') is not None:
            self.job_name = m.get('JobName')

        if m.get('Options') is not None:
            self.options = m.get('Options')

        if m.get('Retention') is not None:
            self.retention = m.get('Retention')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('SpeedLimit') is not None:
            self.speed_limit = m.get('SpeedLimit')

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        return self

