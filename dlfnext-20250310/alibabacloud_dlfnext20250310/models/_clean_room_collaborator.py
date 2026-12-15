# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomCollaborator(DaraModel):
    def __init__(
        self,
        alias: str = None,
        created_at: int = None,
        created_by: str = None,
        role: str = None,
        status: str = None,
        tenant_id: int = None,
        updated_at: int = None,
        updated_by: str = None,
    ):
        # The unique alias of the participant in the Clean Room, which also serves as the database prefix for referencing assets in analytical SQL statements (<participant alias>.<asset alias>).
        self.alias = alias
        # The time when the participant record was created. The value is a UNIX timestamp in milliseconds.
        self.created_at = created_at
        # The ARN of the caller principal that invited or added the participant.
        self.created_by = created_by
        # The role of the participant. Valid values:
        # - CREATOR: The creator.
        # - COLLABORATOR: The collaborator.
        self.role = role
        # The current join status of the participant. Valid values:
        # - INVITED: The participant is invited and pending to join.
        # - JOINED: The participant has joined.
        self.status = status
        # The ID of the Alibaba Cloud account to which the participant belongs.
        self.tenant_id = tenant_id
        # The time when the participant status was last updated. The value is a UNIX timestamp in milliseconds.
        self.updated_at = updated_at
        # The ARN of the caller principal that last updated the participant record.
        self.updated_by = updated_by

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        if self.role is not None:
            result['role'] = self.role

        if self.status is not None:
            result['status'] = self.status

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.updated_by is not None:
            result['updatedBy'] = self.updated_by

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('updatedBy') is not None:
            self.updated_by = m.get('updatedBy')

        return self

