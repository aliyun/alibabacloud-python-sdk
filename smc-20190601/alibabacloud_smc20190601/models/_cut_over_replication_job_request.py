# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CutOverReplicationJobRequest(DaraModel):
    def __init__(
        self,
        job_id: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        sync_data: bool = None,
    ):
        # The ID of the incremental migration job.
        # 
        # This parameter is required.
        self.job_id = job_id
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        # Specifies whether to perform a final full data migration. Valid values:
        # 
        # - true: Performs a final full data migration.
        # 
        # - false: Does not perform a final full data migration.
        # 
        # Default value: false.
        self.sync_data = sync_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.sync_data is not None:
            result['SyncData'] = self.sync_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('SyncData') is not None:
            self.sync_data = m.get('SyncData')

        return self

