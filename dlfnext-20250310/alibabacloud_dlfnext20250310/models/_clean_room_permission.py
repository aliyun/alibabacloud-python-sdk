# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomPermission(DaraModel):
    def __init__(
        self,
        principal: str = None,
        privilege: str = None,
    ):
        # The ARN of the RAM user or RAM role in the caller\"s account. The format is acs:ram::<accountId>:user/<userName> or acs:ram::<accountId>:role/<roleName>.
        self.principal = principal
        # The workspace-level permissions granted to the principal. Valid values:
        # - BROWSE_CLEAN_ROOM: Grants read-only access to view the workspace, assets, analysis, and execution records.
        # - EXECUTE_CLEAN_ROOM_TASK: Grants permission to initiate executions, which implicitly includes view permissions.
        # - NONE: Revokes permissions. This value is used only when setting permissions.
        self.privilege = privilege

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.principal is not None:
            result['principal'] = self.principal

        if self.privilege is not None:
            result['privilege'] = self.privilege

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('principal') is not None:
            self.principal = m.get('principal')

        if m.get('privilege') is not None:
            self.privilege = m.get('privilege')

        return self

