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
        # 资产在 Clean Room 内的别名，在同一参与方内唯一，匹配 [a-z][a-z0-9_]{0,63}。
        # 
        # This parameter is required.
        self.alias = alias
        # 显式指定是否授权源表全部列（true 表示全部列且 columns 必须为空；false 表示仅授权 columns 指定的列）。
        self.all_columns = all_columns
        # 要注册的资产对象类型，当前仅支持 TABLE。
        # 
        # This parameter is required.
        self.asset_type = asset_type
        # 源表所在的 DLF Paimon catalog ID，必须属于调用方账号且处于 RUNNING 状态的非共享 Paimon catalog。
        # 
        # This parameter is required.
        self.catalog_id = catalog_id
        # 授权给 Clean Room 可见的列名子集。传入 allColumns=true 时必须省略或为空；传入 allColumns=false 时必须非空；省略 allColumns 且省略 columns 时默认授权全部列。
        self.columns = columns
        # 资产的数据等级，当前仅支持 L1。
        # 
        # This parameter is required.
        self.data_level = data_level
        # 源表所在的数据库名称。
        # 
        # This parameter is required.
        self.database_name = database_name
        # 源托管 Paimon 表名称（不支持外表、分支表、SSE-KMS 加密表及含 BLOB 列的表；调用方须具备该表的 SELECT 权限）。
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

