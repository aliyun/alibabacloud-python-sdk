# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CustomRoleBrief(DaraModel):
    def __init__(
        self,
        created_at: int = None,
        description: str = None,
        modified_at: int = None,
        namespace: str = None,
        pre_defined: bool = None,
        role_id: str = None,
        role_name: str = None,
        workspace: str = None,
    ):
        # The creation time. The value is a UNIX timestamp in seconds.
        self.created_at = created_at
        # The role description.
        self.description = description
        # The last modification time. The value is a UNIX timestamp in seconds.
        self.modified_at = modified_at
        # The project namespace name.
        self.namespace = namespace
        # Indicates whether the role is predefined.
        self.pre_defined = pre_defined
        # The role ID.
        self.role_id = role_id
        # The role name.
        # 
        # This parameter is required.
        self.role_name = role_name
        # The workspace ID.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.modified_at is not None:
            result['modifiedAt'] = self.modified_at

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.pre_defined is not None:
            result['preDefined'] = self.pre_defined

        if self.role_id is not None:
            result['roleId'] = self.role_id

        if self.role_name is not None:
            result['roleName'] = self.role_name

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('modifiedAt') is not None:
            self.modified_at = m.get('modifiedAt')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('preDefined') is not None:
            self.pre_defined = m.get('preDefined')

        if m.get('roleId') is not None:
            self.role_id = m.get('roleId')

        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

