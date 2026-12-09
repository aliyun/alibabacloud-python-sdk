# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateHanaRestoreRequest(DaraModel):
    def __init__(
        self,
        backup_id: int = None,
        backup_prefix: str = None,
        check_access: bool = None,
        clear_log: bool = None,
        cluster_id: str = None,
        database_name: str = None,
        log_position: int = None,
        master_client_id: str = None,
        mode: str = None,
        recovery_point_in_time: int = None,
        sid_admin: str = None,
        source: str = None,
        source_cluster_id: str = None,
        system_copy: bool = None,
        use_catalog: bool = None,
        use_delta: bool = None,
        vault_id: str = None,
        volume_id: int = None,
    ):
        # The ID of the backup.
        self.backup_id = backup_id
        # The backup prefix.
        # 
        # This parameter is required.
        self.backup_prefix = backup_prefix
        # Specifies whether to check the availability of differential and log backups. If you enable this option, the system checks whether the required differential and log backups are available at the beginning of the restore job. If a differential or log backup is missing, the restore job stops before any data is changed.
        self.check_access = check_access
        # Specifies whether to initialize the log area. If you do not want to restore the log segments that reside in the log area, set this parameter to false. After the restore job is complete, log entries are deleted from the log area.
        self.clear_log = clear_log
        # The instance ID of the SAP HANA instance to be recovered.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The name of the database to be restored.
        # 
        # This parameter is required.
        self.database_name = database_name
        # The log position. This parameter is valid only when the Mode parameter is set to **RECOVERY_TO_LOG_POSITION**.
        self.log_position = log_position
        # The client ID of the primary HANA node.
        self.master_client_id = master_client_id
        # The restore mode. Valid values:
        # - **RECOVERY_TO_MOST_RECENT**: Most recent time. Restores the database to the most recent available state from backups.
        # - **RECOVERY_TO_POINT_IN_TIME**: Point in time. Restores the database to a specific point in time.
        # - **RECOVERY_TO_SPECIFIC_BACKUP**: Specific backup. Restores the database to a specific database backup.
        # - **RECOVERY_TO_LOG_POSITION**: Log position. Restores the database to a specific log position.
        # 
        # This parameter is required.
        self.mode = mode
        # The point in time to which you want to restore the database. This parameter is valid only when the Mode parameter is set to **RECOVERY_TO_POINT_IN_TIME**. The system restores the database to the state closest to this time.
        self.recovery_point_in_time = recovery_point_in_time
        # The SIDAdmin account, which is a system account created by SAP HANA.
        self.sid_admin = sid_admin
        # The name of the source system. This parameter specifies the name of the source database to be restored. The format is `Source database name@SID`.
        self.source = source
        # The source SAP HANA instance ID.
        self.source_cluster_id = source_cluster_id
        # Specifies whether to perform a cross-instance restore.
        self.system_copy = system_copy
        # Specifies whether to search for backups from the catalog. This parameter is valid only when the Mode parameter is set to **RECOVERY_TO_SPECIFIC_BACKUP**. If you do not use the catalog, you must specify a backup prefix. Cloud Backup restores the database based on the backup prefix.
        self.use_catalog = use_catalog
        # Specifies whether to use differential backups. Select this option if you want to use differential or incremental backups for the restore job. If you choose to perform the restore job without using differential or incremental backups, log backups are used.
        self.use_delta = use_delta
        # The ID of the backup vault.
        self.vault_id = vault_id
        # The ID of the volume to be restored. This parameter is valid only when the Mode parameter is set to **RECOVERY_TO_LOG_POSITION**.
        self.volume_id = volume_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_id is not None:
            result['BackupId'] = self.backup_id

        if self.backup_prefix is not None:
            result['BackupPrefix'] = self.backup_prefix

        if self.check_access is not None:
            result['CheckAccess'] = self.check_access

        if self.clear_log is not None:
            result['ClearLog'] = self.clear_log

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.database_name is not None:
            result['DatabaseName'] = self.database_name

        if self.log_position is not None:
            result['LogPosition'] = self.log_position

        if self.master_client_id is not None:
            result['MasterClientId'] = self.master_client_id

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.recovery_point_in_time is not None:
            result['RecoveryPointInTime'] = self.recovery_point_in_time

        if self.sid_admin is not None:
            result['SidAdmin'] = self.sid_admin

        if self.source is not None:
            result['Source'] = self.source

        if self.source_cluster_id is not None:
            result['SourceClusterId'] = self.source_cluster_id

        if self.system_copy is not None:
            result['SystemCopy'] = self.system_copy

        if self.use_catalog is not None:
            result['UseCatalog'] = self.use_catalog

        if self.use_delta is not None:
            result['UseDelta'] = self.use_delta

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        if self.volume_id is not None:
            result['VolumeId'] = self.volume_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackupId') is not None:
            self.backup_id = m.get('BackupId')

        if m.get('BackupPrefix') is not None:
            self.backup_prefix = m.get('BackupPrefix')

        if m.get('CheckAccess') is not None:
            self.check_access = m.get('CheckAccess')

        if m.get('ClearLog') is not None:
            self.clear_log = m.get('ClearLog')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('DatabaseName') is not None:
            self.database_name = m.get('DatabaseName')

        if m.get('LogPosition') is not None:
            self.log_position = m.get('LogPosition')

        if m.get('MasterClientId') is not None:
            self.master_client_id = m.get('MasterClientId')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('RecoveryPointInTime') is not None:
            self.recovery_point_in_time = m.get('RecoveryPointInTime')

        if m.get('SidAdmin') is not None:
            self.sid_admin = m.get('SidAdmin')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SourceClusterId') is not None:
            self.source_cluster_id = m.get('SourceClusterId')

        if m.get('SystemCopy') is not None:
            self.system_copy = m.get('SystemCopy')

        if m.get('UseCatalog') is not None:
            self.use_catalog = m.get('UseCatalog')

        if m.get('UseDelta') is not None:
            self.use_delta = m.get('UseDelta')

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        if m.get('VolumeId') is not None:
            self.volume_id = m.get('VolumeId')

        return self

