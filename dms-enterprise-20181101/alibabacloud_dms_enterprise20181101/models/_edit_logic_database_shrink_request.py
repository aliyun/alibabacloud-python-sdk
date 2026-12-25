# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EditLogicDatabaseShrinkRequest(DaraModel):
    def __init__(
        self,
        alias: str = None,
        database_ids_shrink: str = None,
        logic_db_id: int = None,
        tid: int = None,
    ):
        # - To update the alias of the logical database, enter a new alias.
        # - If you do not need to update the alias, you can call the [GetLogicDatabase](https://help.aliyun.com/document_detail/141872.html) or [GetDBTopology](https://help.aliyun.com/document_detail/211425.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.alias = alias
        # The physical databases that correspond to the logical database.
        # 
        # This parameter is required.
        self.database_ids_shrink = database_ids_shrink
        # The ID of the logical database. You can call the [ListLogicDatabases](https://help.aliyun.com/document_detail/141874.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.logic_db_id = logic_db_id
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) or [ListUserTenants](https://help.aliyun.com/document_detail/198074.html) operation to obtain the value of this parameter.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['Alias'] = self.alias

        if self.database_ids_shrink is not None:
            result['DatabaseIds'] = self.database_ids_shrink

        if self.logic_db_id is not None:
            result['LogicDbId'] = self.logic_db_id

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Alias') is not None:
            self.alias = m.get('Alias')

        if m.get('DatabaseIds') is not None:
            self.database_ids_shrink = m.get('DatabaseIds')

        if m.get('LogicDbId') is not None:
            self.logic_db_id = m.get('LogicDbId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

