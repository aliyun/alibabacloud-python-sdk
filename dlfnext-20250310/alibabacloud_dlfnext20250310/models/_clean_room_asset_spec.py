# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CleanRoomAssetSpec(DaraModel):
    def __init__(
        self,
        alias: str = None,
        all_columns: bool = None,
        asset_type: str = None,
        catalog_id: str = None,
        columns: List[str] = None,
        data_level: str = None,
        database_name: str = None,
        table_name: str = None,
    ):
        # The alias of the asset in the Clean Room. The alias must be unique within the same participant and match the regular expression [a-z][a-z0-9_]{0,63}.
        # 
        # This parameter is required.
        self.alias = alias
        # Specifies whether to authorize all columns of the source table. Valid values:
        # - true: Authorizes all columns. The columns parameter must be empty.
        # - false: Authorizes only the columns specified by the columns parameter.
        self.all_columns = all_columns
        # The object type of the asset to register. Currently, only TABLE is supported.
        # 
        # This parameter is required.
        self.asset_type = asset_type
        # The ID of the DLF Paimon catalog where the source table resides. The catalog must belong to the caller\"s account, be in the RUNNING state, and be a non-shared Paimon catalog.
        # 
        # This parameter is required.
        self.catalog_id = catalog_id
        # The subset of column names authorized to be visible in the Clean Room. This parameter must be omitted or left empty when allColumns is set to true, and must not be empty when allColumns is set to false. If both allColumns and columns are omitted, all columns are authorized by default.
        self.columns = columns
        # The data security level of the asset. Currently, only L1 is supported.
        # 
        # This parameter is required.
        self.data_level = data_level
        # The name of the database where the source table resides.
        # 
        # This parameter is required.
        self.database_name = database_name
        # The name of the source managed Paimon table. External tables, branch tables, SSE-KMS encrypted tables, and tables containing BLOB columns are not supported. The caller must have the SELECT permission on the table.
        # 
        # This parameter is required.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.all_columns is not None:
            result['allColumns'] = self.all_columns

        if self.asset_type is not None:
            result['assetType'] = self.asset_type

        if self.catalog_id is not None:
            result['catalogId'] = self.catalog_id

        if self.columns is not None:
            result['columns'] = self.columns

        if self.data_level is not None:
            result['dataLevel'] = self.data_level

        if self.database_name is not None:
            result['databaseName'] = self.database_name

        if self.table_name is not None:
            result['tableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('allColumns') is not None:
            self.all_columns = m.get('allColumns')

        if m.get('assetType') is not None:
            self.asset_type = m.get('assetType')

        if m.get('catalogId') is not None:
            self.catalog_id = m.get('catalogId')

        if m.get('columns') is not None:
            self.columns = m.get('columns')

        if m.get('dataLevel') is not None:
            self.data_level = m.get('dataLevel')

        if m.get('databaseName') is not None:
            self.database_name = m.get('databaseName')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        return self

