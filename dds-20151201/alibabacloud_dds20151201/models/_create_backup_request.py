# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateBackupRequest(DaraModel):
    def __init__(
        self,
        backup_method: str = None,
        backup_retention_period: int = None,
        comment: str = None,
        dbinstance_id: str = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The backup method of the instance. Valid values:
        # - **Snapshot**: snapshot backup.
        # - **Logical**: logical backup.
        # - **Physical** (default): physical backup.
        # 
        # > - Cloud disk instances support only snapshot backups.
        # > - Only replica set and sharded cluster instances support selecting a backup method. For standalone instances, you do not need to specify this parameter, and snapshot backup is used by default.
        self.backup_method = backup_method
        # The retention period of the backup. This parameter is applicable only to cloud disk replica set and cloud disk sharded cluster instances.
        # 
        # > If you do not specify this parameter, the retention period remains the same as that in the default backup policy. Valid values: 
        # > - 7 to 730: The backup is retained for 7 to 730 days.
        # > - -1: The backup is permanently retained.
        self.backup_retention_period = backup_retention_period
        # The backup note. It cannot start with http:// or https://. It can contain uppercase and lowercase letters, Chinese characters, digits, underscores (_), and hyphens (-). The value must be 2 to 256 characters in length.
        self.comment = comment
        # The instance ID.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_method is not None:
            result['BackupMethod'] = self.backup_method

        if self.backup_retention_period is not None:
            result['BackupRetentionPeriod'] = self.backup_retention_period

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackupMethod') is not None:
            self.backup_method = m.get('BackupMethod')

        if m.get('BackupRetentionPeriod') is not None:
            self.backup_retention_period = m.get('BackupRetentionPeriod')

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

