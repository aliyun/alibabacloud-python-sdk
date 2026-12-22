# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDataAgentUserPermissionsShrinkRequest(DaraModel):
    def __init__(
        self,
        database_scopes_shrink: str = None,
        user_key: str = None,
        workspace_id: str = None,
    ):
        # The query scopes specified by database and table pairs. If this parameter is not specified, the entire workspace is queried. You can specify up to 1,000 database and table scopes, and the total number of table names across all scopes cannot exceed 1,000.
        self.database_scopes_shrink = database_scopes_shrink
        # The UID of the account to be queried or the principal identifier of the role. The maximum length is 128 characters. Account identifier example: `209074723538726xxx`. Role identifier example: `209074723538726xxx:rolexxx`. Full name rules override role wildcard rules.
        self.user_key = user_key
        # The ID of the public workspace. The maximum length is 64 characters.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.database_scopes_shrink is not None:
            result['DatabaseScopes'] = self.database_scopes_shrink

        if self.user_key is not None:
            result['UserKey'] = self.user_key

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatabaseScopes') is not None:
            self.database_scopes_shrink = m.get('DatabaseScopes')

        if m.get('UserKey') is not None:
            self.user_key = m.get('UserKey')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

