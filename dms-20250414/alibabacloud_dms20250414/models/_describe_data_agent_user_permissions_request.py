# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class DescribeDataAgentUserPermissionsRequest(DaraModel):
    def __init__(
        self,
        database_scopes: List[main_models.DescribeDataAgentUserPermissionsRequestDatabaseScopes] = None,
        user_key: str = None,
        workspace_id: str = None,
    ):
        # The query scopes specified by database and table pairs. If this parameter is not specified, the entire workspace is queried. You can specify up to 1,000 database and table scopes, and the total number of table names across all scopes cannot exceed 1,000.
        self.database_scopes = database_scopes
        # The UID of the account to be queried or the principal identifier of the role. The maximum length is 128 characters. Account identifier example: `209074723538726xxx`. Role identifier example: `209074723538726xxx:rolexxx`. Full name rules override role wildcard rules.
        self.user_key = user_key
        # The ID of the public workspace. The maximum length is 64 characters.
        self.workspace_id = workspace_id

    def validate(self):
        if self.database_scopes:
            for v1 in self.database_scopes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DatabaseScopes'] = []
        if self.database_scopes is not None:
            for k1 in self.database_scopes:
                result['DatabaseScopes'].append(k1.to_map() if k1 else None)

        if self.user_key is not None:
            result['UserKey'] = self.user_key

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.database_scopes = []
        if m.get('DatabaseScopes') is not None:
            for k1 in m.get('DatabaseScopes'):
                temp_model = main_models.DescribeDataAgentUserPermissionsRequestDatabaseScopes()
                self.database_scopes.append(temp_model.from_map(k1))

        if m.get('UserKey') is not None:
            self.user_key = m.get('UserKey')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class DescribeDataAgentUserPermissionsRequestDatabaseScopes(DaraModel):
    def __init__(
        self,
        database_key: str = None,
        table_names: List[str] = None,
    ):
        # The database identifier for this query scope. Wildcard `*` is supported.
        self.database_key = database_key
        # The list of table names to query permissions for in this database. Wildcard `*` is supported. If this parameter is empty, tables are not filtered by name.
        self.table_names = table_names

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.database_key is not None:
            result['DatabaseKey'] = self.database_key

        if self.table_names is not None:
            result['TableNames'] = self.table_names

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatabaseKey') is not None:
            self.database_key = m.get('DatabaseKey')

        if m.get('TableNames') is not None:
            self.table_names = m.get('TableNames')

        return self

