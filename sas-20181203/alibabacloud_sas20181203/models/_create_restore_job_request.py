# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRestoreJobRequest(DaraModel):
    def __init__(
        self,
        includes: str = None,
        resource_directory_account_id: int = None,
        snapshot_hash: str = None,
        snapshot_id: str = None,
        snapshot_version: str = None,
        source_type: str = None,
        target: str = None,
        uuid: str = None,
        vault_id: str = None,
    ):
        # The directories included in the recovered files. These directories are specified when the anti-ransomware protection policy is created and are the directories to be protected.
        # 
        # This parameter is required.
        self.includes = includes
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # >You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The hash value of the snapshot.
        # >You can call the [DescribeSnapshots](~~DescribeSnapshots~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.snapshot_hash = snapshot_hash
        # The ID of the snapshot to be restored.
        # >You can call the [DescribeSnapshots](~~DescribeSnapshots~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.snapshot_id = snapshot_id
        # The restoration version of the server data, which is the backup version.
        # >You can call the [DescribeSnapshots](~~DescribeSnapshots~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.snapshot_version = snapshot_version
        # The type of the data source. Valid values:
        # * **ECS_FILE**: backup snapshots of ECS files
        # * **File**: backup snapshots of local servers
        self.source_type = source_type
        # The restoration path.
        # 
        # This parameter is required.
        self.target = target
        # The UUID of the server to be restored.
        # 
        # This parameter is required.
        self.uuid = uuid
        # The ID of the backup vault for the restoration task.
        # >You can call the [DescribeSnapshots](~~DescribeSnapshots~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.vault_id = vault_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.includes is not None:
            result['Includes'] = self.includes

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.snapshot_hash is not None:
            result['SnapshotHash'] = self.snapshot_hash

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.snapshot_version is not None:
            result['SnapshotVersion'] = self.snapshot_version

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.target is not None:
            result['Target'] = self.target

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Includes') is not None:
            self.includes = m.get('Includes')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SnapshotHash') is not None:
            self.snapshot_hash = m.get('SnapshotHash')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('SnapshotVersion') is not None:
            self.snapshot_version = m.get('SnapshotVersion')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        return self

