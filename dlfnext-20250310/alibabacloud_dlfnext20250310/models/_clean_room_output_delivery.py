# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomOutputDelivery(DaraModel):
    def __init__(
        self,
        catalog_id: str = None,
        database_name: str = None,
        destination_type: str = None,
        table_format: str = None,
        table_id: str = None,
        table_name: str = None,
    ):
        # 结果表所在的创建者 DLF Paimon catalog ID。
        self.catalog_id = catalog_id
        # 结果表所在的数据库名称。
        self.database_name = database_name
        # 结果交付目标类型，当前取值：TABLE。
        self.destination_type = destination_type
        # 交付结果表的表格式，当前固定为 PAIMON。
        self.table_format = table_format
        # DLF 中已发布结果表的 tableId。
        self.table_id = table_id
        # 实际创建的结果表名称（由逻辑输出表名附加本次运行 ID 后缀生成）。
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_id is not None:
            result['catalogId'] = self.catalog_id

        if self.database_name is not None:
            result['databaseName'] = self.database_name

        if self.destination_type is not None:
            result['destinationType'] = self.destination_type

        if self.table_format is not None:
            result['tableFormat'] = self.table_format

        if self.table_id is not None:
            result['tableId'] = self.table_id

        if self.table_name is not None:
            result['tableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('catalogId') is not None:
            self.catalog_id = m.get('catalogId')

        if m.get('databaseName') is not None:
            self.database_name = m.get('databaseName')

        if m.get('destinationType') is not None:
            self.destination_type = m.get('destinationType')

        if m.get('tableFormat') is not None:
            self.table_format = m.get('tableFormat')

        if m.get('tableId') is not None:
            self.table_id = m.get('tableId')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        return self

