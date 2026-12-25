# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ChangeColumnSecLevelRequest(DaraModel):
    def __init__(
        self,
        column_name: str = None,
        db_id: int = None,
        is_logic: bool = None,
        new_level: str = None,
        schema_name: str = None,
        table_name: str = None,
        tid: int = None,
    ):
        # The column name. You can call the [ListSensitiveColumns](https://help.aliyun.com/document_detail/188103.html) operation to obtain the value of this parameter.
        # > You can also call the [ListColumns](https://help.aliyun.com/document_detail/141870.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.column_name = column_name
        # The database ID. You can call the [SearchDatabase](https://help.aliyun.com/document_detail/141876.html) operation to obtain the value of this parameter.
        # > You can also call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) operation to obtain the DatabaseId value of a physical database, or call the [ListLogicDatabases](https://help.aliyun.com/document_detail/141874.html) operation to obtain the DatabaseId value of a logical database.
        # 
        # This parameter is required.
        self.db_id = db_id
        # Specifies whether the database is a logical database. Valid values:
        # - true: physical database
        # - false: logical database
        # 
        # This parameter is required.
        self.is_logic = is_logic
        # The new sensitivity level of the column. Valid values:
        # 
        # - INNER: low sensitivity
        # - SENSITIVE: medium sensitivity
        # - CONFIDENTIAL: high sensitivity
        # 
        # This parameter is required.
        self.new_level = new_level
        # The database name. You can call the [ListSensitiveColumns](https://help.aliyun.com/document_detail/188103.html) operation to obtain the value of this parameter.
        # 
        # - You can also call the [SearchDatabase](https://help.aliyun.com/document_detail/141876.html) operation to obtain the value of this parameter.
        # - You can also call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) operation to obtain the SchemaName value of a physical database, or call the [ListLogicDatabases](https://help.aliyun.com/document_detail/141874.html) operation to obtain the SchemaName value of a logical database.
        # 
        # This parameter is required.
        self.schema_name = schema_name
        # The table name. You can call the [ListSensitiveColumns](https://help.aliyun.com/document_detail/188103.html) operation to obtain the value of this parameter.
        # > You can also call the [ListTables](https://help.aliyun.com/document_detail/141878.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.table_name = table_name
        # The tenant ID.
        # > Move the pointer over the profile picture in the upper-right corner of the console to view the tenant ID. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.column_name is not None:
            result['ColumnName'] = self.column_name

        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.is_logic is not None:
            result['IsLogic'] = self.is_logic

        if self.new_level is not None:
            result['NewLevel'] = self.new_level

        if self.schema_name is not None:
            result['SchemaName'] = self.schema_name

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ColumnName') is not None:
            self.column_name = m.get('ColumnName')

        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('IsLogic') is not None:
            self.is_logic = m.get('IsLogic')

        if m.get('NewLevel') is not None:
            self.new_level = m.get('NewLevel')

        if m.get('SchemaName') is not None:
            self.schema_name = m.get('SchemaName')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

