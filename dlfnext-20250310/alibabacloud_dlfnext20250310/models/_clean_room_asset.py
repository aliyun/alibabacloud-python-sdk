# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class CleanRoomAsset(DaraModel):
    def __init__(
        self,
        alias: str = None,
        all_columns: bool = None,
        asset_id: str = None,
        asset_type: str = None,
        asset_version: int = None,
        clean_room_id: str = None,
        columns: List[main_models.CleanRoomAssetColumn] = None,
        created_at: int = None,
        created_by: str = None,
        data_level: str = None,
        owner_alias: str = None,
        source_catalog_id: str = None,
        source_database_name: str = None,
        source_table_name: str = None,
        status: str = None,
        updated_at: int = None,
        updated_by: str = None,
    ):
        # 资产在 Clean Room 内的别名，在同一参与方内唯一，匹配 [a-z][a-z0-9_]{0,63}。
        self.alias = alias
        # 是否授权源表全部列（true 表示全部列，false 表示仅授权指定列子集）。
        self.all_columns = all_columns
        # 资产唯一标识，由服务端生成，格式为 crd- 加 UUID。
        self.asset_id = asset_id
        # 资产对象类型，当前取值：TABLE。
        self.asset_type = asset_type
        # 资产可见范围版本号，从 1 开始，每次变更可见列或源表 schema 后递增；修改资产可见列时需传入该值作为乐观锁。
        self.asset_version = asset_version
        # 资产所属 Clean Room 的 ID。
        self.clean_room_id = clean_room_id
        # 授权给 Clean Room 可见的列名称与数据类型列表。
        self.columns = columns
        # 资产注册时间，Unix 毫秒时间戳。
        self.created_at = created_at
        # 注册该资产的调用方主体 ARN。
        self.created_by = created_by
        # 资产的数据等级，当前取值：L1。
        self.data_level = data_level
        # 注册该资产的参与方别名。
        self.owner_alias = owner_alias
        # 源表所属 DLF Paimon catalog ID，仅对资产所有方返回，对其他参与方隐藏。
        self.source_catalog_id = source_catalog_id
        # 源表所属数据库名称，仅对资产所有方返回，对其他参与方隐藏。
        self.source_database_name = source_database_name
        # 源表名称，仅对资产所有方返回，对其他参与方隐藏。
        self.source_table_name = source_table_name
        # 资产当前状态，取值：ACTIVE。
        self.status = status
        # 资产最近一次更新时间，Unix 毫秒时间戳。
        self.updated_at = updated_at
        # 最近一次更新该资产的调用方主体 ARN。
        self.updated_by = updated_by

    def validate(self):
        if self.columns:
            for v1 in self.columns:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.all_columns is not None:
            result['allColumns'] = self.all_columns

        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.asset_type is not None:
            result['assetType'] = self.asset_type

        if self.asset_version is not None:
            result['assetVersion'] = self.asset_version

        if self.clean_room_id is not None:
            result['cleanRoomId'] = self.clean_room_id

        result['columns'] = []
        if self.columns is not None:
            for k1 in self.columns:
                result['columns'].append(k1.to_map() if k1 else None)

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        if self.data_level is not None:
            result['dataLevel'] = self.data_level

        if self.owner_alias is not None:
            result['ownerAlias'] = self.owner_alias

        if self.source_catalog_id is not None:
            result['sourceCatalogId'] = self.source_catalog_id

        if self.source_database_name is not None:
            result['sourceDatabaseName'] = self.source_database_name

        if self.source_table_name is not None:
            result['sourceTableName'] = self.source_table_name

        if self.status is not None:
            result['status'] = self.status

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.updated_by is not None:
            result['updatedBy'] = self.updated_by

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('allColumns') is not None:
            self.all_columns = m.get('allColumns')

        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('assetType') is not None:
            self.asset_type = m.get('assetType')

        if m.get('assetVersion') is not None:
            self.asset_version = m.get('assetVersion')

        if m.get('cleanRoomId') is not None:
            self.clean_room_id = m.get('cleanRoomId')

        self.columns = []
        if m.get('columns') is not None:
            for k1 in m.get('columns'):
                temp_model = main_models.CleanRoomAssetColumn()
                self.columns.append(temp_model.from_map(k1))

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        if m.get('dataLevel') is not None:
            self.data_level = m.get('dataLevel')

        if m.get('ownerAlias') is not None:
            self.owner_alias = m.get('ownerAlias')

        if m.get('sourceCatalogId') is not None:
            self.source_catalog_id = m.get('sourceCatalogId')

        if m.get('sourceDatabaseName') is not None:
            self.source_database_name = m.get('sourceDatabaseName')

        if m.get('sourceTableName') is not None:
            self.source_table_name = m.get('sourceTableName')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('updatedBy') is not None:
            self.updated_by = m.get('updatedBy')

        return self

