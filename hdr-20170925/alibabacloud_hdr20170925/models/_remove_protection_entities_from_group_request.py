# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveProtectionEntitiesFromGroupRequest(DaraModel):
    def __init__(
        self,
        deletion_protection: bool = None,
        entity_ids: str = None,
        group_id: str = None,
    ):
        # Specifies whether to enable deletion protection. Valid values: true and false.
        self.deletion_protection = deletion_protection
        # The protected instance IDs. Separate multiple IDs with commas. You can specify a maximum of 10 IDs.
        # 
        # This parameter is required.
        self.entity_ids = entity_ids
        # The ID of the protection group.
        # 
        # This parameter is required.
        self.group_id = group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deletion_protection is not None:
            result['DeletionProtection'] = self.deletion_protection

        if self.entity_ids is not None:
            result['EntityIds'] = self.entity_ids

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeletionProtection') is not None:
            self.deletion_protection = m.get('DeletionProtection')

        if m.get('EntityIds') is not None:
            self.entity_ids = m.get('EntityIds')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        return self

