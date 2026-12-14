# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSnapshotExpireTimeRequest(DaraModel):
    def __init__(
        self,
        expire_time: int = None,
        snapshot_id: str = None,
        source_type: str = None,
        vault_id: str = None,
    ):
        # The updated expiration time of the backup point. The value is a UNIX timestamp in seconds.
        # 
        # This parameter is required.
        self.expire_time = expire_time
        # The ID of the backup point.
        # 
        # This parameter is required.
        self.snapshot_id = snapshot_id
        # The data source type. The supported data source types are listed in the valid values.
        # 
        # This parameter is required.
        self.source_type = source_type
        # The ID of the backup vault.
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
        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.vault_id is not None:
            result['VaultId'] = self.vault_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('VaultId') is not None:
            self.vault_id = m.get('VaultId')

        return self

