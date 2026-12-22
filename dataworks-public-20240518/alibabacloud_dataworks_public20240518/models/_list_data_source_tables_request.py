# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDataSourceTablesRequest(DaraModel):
    def __init__(
        self,
        data_source_id: int = None,
        database: str = None,
        page_number: int = None,
        page_size: int = None,
        project_id: int = None,
        resource_group_id: str = None,
        schema: str = None,
        table: str = None,
    ):
        # The ID of the data source.
        # 
        # This parameter is required.
        self.data_source_id = data_source_id
        # The database name. Fuzzy match is supported for some data source types.
        self.database = database
        # The page number. Minimum value: 1. Default value: 1.
        self.page_number = page_number
        # The number of entries to return per page. Default value: 10. Maximum value: 100.
        self.page_size = page_size
        # The ID of the DataWorks workspace. You can click the wrench icon in the upper-right corner of the page to go to the workspace management page and view the ID.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The unique identifier of the resource group.
        # 
        # This parameter is required.
        self.resource_group_id = resource_group_id
        # The schema name. Fuzzy match is supported for some data source types.
        self.schema = schema
        # The table name. Fuzzy match is supported.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.database is not None:
            result['Database'] = self.database

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.schema is not None:
            result['Schema'] = self.schema

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('Database') is not None:
            self.database = m.get('Database')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Schema') is not None:
            self.schema = m.get('Schema')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

