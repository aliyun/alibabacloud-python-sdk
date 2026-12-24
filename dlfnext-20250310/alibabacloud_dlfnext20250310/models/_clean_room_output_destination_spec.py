# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomOutputDestinationSpec(DaraModel):
    def __init__(
        self,
        catalog_id: str = None,
        database_name: str = None,
        destination_type: str = None,
        table_format: str = None,
    ):
        # 创建者账号下的非共享托管 Paimon catalog ID（最长 64 个字符；destinationType 为 TABLE 时必填）。
        self.catalog_id = catalog_id
        # 目标 Paimon catalog 中已存在的非 system 数据库名称（最长 128 个字符；destinationType 为 TABLE 时必填）。
        self.database_name = database_name
        # 输出目标类型，当前仅支持 TABLE。
        # 
        # This parameter is required.
        self.destination_type = destination_type
        # 目标表格式（可选），仅支持 PAIMON，省略时默认为 PAIMON。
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

        if m.get('databaseName') is not None:
            self.database_name = m.get('databaseName')

        if m.get('destinationType') is not None:
            self.destination_type = m.get('destinationType')

        if m.get('tableFormat') is not None:
            self.table_format = m.get('tableFormat')

        return self

