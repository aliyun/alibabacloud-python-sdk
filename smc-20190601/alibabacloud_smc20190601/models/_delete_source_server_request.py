# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteSourceServerRequest(DaraModel):
    def __init__(
        self,
        force: bool = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        source_id: str = None,
    ):
        # Specifies whether to force delete the migration source. Valid values:
        # - true: Force deletes the migration source, the associated migration tasks, and the intermediate resources of the tasks.
        # - false: The migration source cannot be deleted if it is associated with a migration task.
        self.force = force
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        # The ID of the migration source.
        # 
        # This parameter is required.
        self.source_id = source_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.force is not None:
            result['Force'] = self.force

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        return self

