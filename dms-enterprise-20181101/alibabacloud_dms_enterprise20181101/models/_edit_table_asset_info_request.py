# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EditTableAssetInfoRequest(DaraModel):
    def __init__(
        self,
        asset_description: str = None,
        db_id: str = None,
        summary: str = None,
        table_name: str = None,
        tid: int = None,
        title: str = None,
    ):
        # The business description of the table (AI-enhanced description), which is used for semantic table search. If you leave this parameter empty, the original description is cleared.
        self.asset_description = asset_description
        # The database ID. You can call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) operation to obtain the ID.
        # 
        # This parameter is required.
        self.db_id = db_id
        # The business summary of the table, which is used for semantic table search. If you leave this parameter empty, the original summary is cleared.
        self.summary = summary
        # The table name.
        # 
        # This parameter is required.
        self.table_name = table_name
        # The tenant ID.
        # > Move the pointer over the profile picture in the upper-right corner of the console to view the tenant ID. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid
        # The Chinese name of the table. If you leave this parameter empty, the original value remains unchanged.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_description is not None:
            result['AssetDescription'] = self.asset_description

        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.summary is not None:
            result['Summary'] = self.summary

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.tid is not None:
            result['Tid'] = self.tid

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetDescription') is not None:
            self.asset_description = m.get('AssetDescription')

        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('Summary') is not None:
            self.summary = m.get('Summary')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

