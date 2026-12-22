# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class BatchGetDataSourceTablesRequest(DaraModel):
    def __init__(
        self,
        data_source_id: int = None,
        project_id: int = None,
        resource_group_id: str = None,
        tables: List[main_models.BatchGetDataSourceTablesRequestTables] = None,
    ):
        # The ID of the data source.
        # 
        # This parameter is required.
        self.data_source_id = data_source_id
        # The ID of the DataWorks workspace. You can click the wrench icon in the upper-right corner of the page to go to the workspace management page and view the ID.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The unique identifier of the resource group.
        # 
        # This parameter is required.
        self.resource_group_id = resource_group_id
        # The table query conditions. Some data source types such as MySQL, Hologres, and MaxCompute support batch queries, with a maximum of 100 tables per batch. Some data source types support only single-table queries.
        self.tables = tables

    def validate(self):
        if self.tables:
            for v1 in self.tables:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        result['Tables'] = []
        if self.tables is not None:
            for k1 in self.tables:
                result['Tables'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        self.tables = []
        if m.get('Tables') is not None:
            for k1 in m.get('Tables'):
                temp_model = main_models.BatchGetDataSourceTablesRequestTables()
                self.tables.append(temp_model.from_map(k1))

        return self

class BatchGetDataSourceTablesRequestTables(DaraModel):
    def __init__(
        self,
        database: str = None,
        schema: str = None,
        table: str = None,
    ):
        # The name of the database. Exact match.
        self.database = database
        # The name of the schema. Exact match.
        self.schema = schema
        # The name of the table. Exact match.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.database is not None:
            result['Database'] = self.database

        if self.schema is not None:
            result['Schema'] = self.schema

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Database') is not None:
            self.database = m.get('Database')

        if m.get('Schema') is not None:
            self.schema = m.get('Schema')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

