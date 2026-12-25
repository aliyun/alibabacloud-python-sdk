# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EditMetaKnowledgeAssetRequest(DaraModel):
    def __init__(
        self,
        asset_description: str = None,
        column_name: str = None,
        db_id: int = None,
        table_name: str = None,
        table_schema_name: str = None,
    ):
        # The business knowledge content edited by the user.
        # 
        # This parameter is required.
        self.asset_description = asset_description
        # The column name. This parameter is used when the content to be edited is a column.
        self.column_name = column_name
        # The physical database ID. You can call the [SearchDatabase](https://help.aliyun.com/document_detail/141876.html) operation to obtain this value.
        # 
        # This parameter is required.
        self.db_id = db_id
        # The table name.
        # 
        # This parameter is required.
        self.table_name = table_name
        # The table schema name. This parameter is passed as the schema name only for SQL Server.
        self.table_schema_name = table_schema_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_description is not None:
            result['AssetDescription'] = self.asset_description

        if self.column_name is not None:
            result['ColumnName'] = self.column_name

        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.table_schema_name is not None:
            result['TableSchemaName'] = self.table_schema_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetDescription') is not None:
            self.asset_description = m.get('AssetDescription')

        if m.get('ColumnName') is not None:
            self.column_name = m.get('ColumnName')

        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('TableSchemaName') is not None:
            self.table_schema_name = m.get('TableSchemaName')

        return self

