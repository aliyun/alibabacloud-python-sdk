# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class TableKnowledgeInfo(DaraModel):
    def __init__(
        self,
        asset_description: str = None,
        asset_modified_gmt: str = None,
        column_list: List[main_models.ColumnKnowledgeInfo] = None,
        description: str = None,
        level: int = None,
        summary: str = None,
        table_name: str = None,
    ):
        # The usage instructions for the table.
        self.asset_description = asset_description
        # The last modification time of the business knowledge, in the yyyy-MM-dd HH:mm:ss format.
        self.asset_modified_gmt = asset_modified_gmt
        # The column list information.
        self.column_list = column_list
        # The table description in the table creation statement.
        self.description = description
        # The knowledge level. It is used to distinguish the generation, confirmation, and lock statuses of the knowledge. A value greater than 3 indicates the locked status.
        self.level = level
        # The business description of the table, which can be edited by calling EditMetaKnowledgeAsset.
        self.summary = summary
        # The table name.
        self.table_name = table_name

    def validate(self):
        if self.column_list:
            for v1 in self.column_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_description is not None:
            result['AssetDescription'] = self.asset_description

        if self.asset_modified_gmt is not None:
            result['AssetModifiedGmt'] = self.asset_modified_gmt

        result['ColumnList'] = []
        if self.column_list is not None:
            for k1 in self.column_list:
                result['ColumnList'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.level is not None:
            result['Level'] = self.level

        if self.summary is not None:
            result['Summary'] = self.summary

        if self.table_name is not None:
            result['TableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetDescription') is not None:
            self.asset_description = m.get('AssetDescription')

        if m.get('AssetModifiedGmt') is not None:
            self.asset_modified_gmt = m.get('AssetModifiedGmt')

        self.column_list = []
        if m.get('ColumnList') is not None:
            for k1 in m.get('ColumnList'):
                temp_model = main_models.ColumnKnowledgeInfo()
                self.column_list.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Summary') is not None:
            self.summary = m.get('Summary')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        return self

