# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomCollaboratorSpec(DaraModel):
    def __init__(
        self,
        alias: str = None,
        tenant_id: int = None,
    ):
        # The unique alias of the invited participant in the Clean Room. The alias must match the regular expression [a-z][a-z0-9_]{0,63}, cannot be the same as the alias of the creator or other participants, and cannot be modified after creation.
        # 
        # This parameter is required.
        self.alias = alias
        # The ID of the Alibaba Cloud account of the invited collaborator. The value must be a positive integer and cannot be the same as the ID of the creator or other invited participants.
        # 
        # This parameter is required.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

