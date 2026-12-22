# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class ListDataSourceTablesResponseBody(DaraModel):
    def __init__(
        self,
        paging_info: main_models.ListDataSourceTablesResponseBodyPagingInfo = None,
        request_id: str = None,
    ):
        # The pagination information.
        self.paging_info = paging_info
        # The request ID. You can use the ID to locate logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.paging_info:
            self.paging_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.paging_info is not None:
            result['PagingInfo'] = self.paging_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PagingInfo') is not None:
            temp_model = main_models.ListDataSourceTablesResponseBodyPagingInfo()
            self.paging_info = temp_model.from_map(m.get('PagingInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListDataSourceTablesResponseBodyPagingInfo(DaraModel):
    def __init__(
        self,
        data_source_tables: List[main_models.ListDataSourceTablesResponseBodyPagingInfoDataSourceTables] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of tables in the data source.
        self.data_source_tables = data_source_tables
        # The page number.
        self.page_number = page_number
        # The number of entries returned per page.
        self.page_size = page_size
        # The total number of entries. Some data source types do not return the total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.data_source_tables:
            for v1 in self.data_source_tables:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DataSourceTables'] = []
        if self.data_source_tables is not None:
            for k1 in self.data_source_tables:
                result['DataSourceTables'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_source_tables = []
        if m.get('DataSourceTables') is not None:
            for k1 in m.get('DataSourceTables'):
                temp_model = main_models.ListDataSourceTablesResponseBodyPagingInfoDataSourceTables()
                self.data_source_tables.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListDataSourceTablesResponseBodyPagingInfoDataSourceTables(DaraModel):
    def __init__(
        self,
        database: str = None,
        schema: str = None,
        table: str = None,
    ):
        # The database name.
        self.database = database
        # The schema name.
        self.schema = schema
        # The table name.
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

