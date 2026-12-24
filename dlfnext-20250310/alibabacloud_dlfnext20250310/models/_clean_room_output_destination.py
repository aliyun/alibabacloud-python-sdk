# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomOutputDestination(DaraModel):
    def __init__(
        self,
        catalog_id: str = None,
        catalog_name: str = None,
        database_id: str = None,
        database_name: str = None,
        destination_type: str = None,
        table_format: str = None,
    ):
        # 创建者账号下托管 Paimon catalog 的 ID。
        self.catalog_id = catalog_id
        # 创建者账号下目标 Paimon catalog 的名称。
        self.catalog_name = catalog_name
        # 目标 Paimon 数据库的 databaseId。
        self.database_id = database_id
        # 目标 Paimon 数据库名称（位于创建者账号内且非 system 库）。
        self.database_name = database_name
        # 输出目标类型，当前取值：TABLE。
        self.destination_type = destination_type
        # 结果表格式，当前固定为 PAIMON。
        self.table_format = table_format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_id is not None:
            result['catalogId'] = self.catalog_id

        if self.catalog_name is not None:
            result['catalogName'] = self.catalog_name

        if self.database_id is not None:
            result['databaseId'] = self.database_id

        if self.database_name is not None:
            result['databaseName'] = self.database_name

        if self.destination_type is not None:
            result['destinationType'] = self.destination_type

        if self.table_format is not None:
            result['tableFormat'] = self.table_format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('catalogId') is not None:
            self.catalog_id = m.get('catalogId')

        if m.get('catalogName') is not None:
            self.catalog_name = m.get('catalogName')

        if m.get('databaseId') is not None:
            self.database_id = m.get('databaseId')

        if m.get('databaseName') is not None:
            self.database_name = m.get('databaseName')

        if m.get('destinationType') is not None:
            self.destination_type = m.get('destinationType')

        if m.get('tableFormat') is not None:
            self.table_format = m.get('tableFormat')

        return self

