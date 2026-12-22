# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class BatchGetDataSourceTablesResponseBody(DaraModel):
    def __init__(
        self,
        data_source_tables: List[main_models.BatchGetDataSourceTablesResponseBodyDataSourceTables] = None,
        request_id: str = None,
    ):
        # The list of tables in the data source.
        self.data_source_tables = data_source_tables
        # The ID of the request. You can use the ID to locate logs and troubleshoot issues.
        self.request_id = request_id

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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_source_tables = []
        if m.get('DataSourceTables') is not None:
            for k1 in m.get('DataSourceTables'):
                temp_model = main_models.BatchGetDataSourceTablesResponseBodyDataSourceTables()
                self.data_source_tables.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class BatchGetDataSourceTablesResponseBodyDataSourceTables(DaraModel):
    def __init__(
        self,
        columns: List[main_models.BatchGetDataSourceTablesResponseBodyDataSourceTablesColumns] = None,
        comment: str = None,
        database: str = None,
        exist: str = None,
        properties: List[main_models.BatchGetDataSourceTablesResponseBodyDataSourceTablesProperties] = None,
        schema: str = None,
        table: str = None,
    ):
        # The column information.
        self.columns = columns
        # The comment of the table.
        self.comment = comment
        # The name of the database.
        self.database = database
        # Indicates whether the table exists. Valid values:
        # - true: The table exists.
        # - false: The table does not exist.
        self.exist = exist
        # The properties of the table.
        self.properties = properties
        # The name of the schema.
        self.schema = schema
        # The name of the table.
        self.table = table

    def validate(self):
        if self.columns:
            for v1 in self.columns:
                 if v1:
                    v1.validate()
        if self.properties:
            for v1 in self.properties:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Columns'] = []
        if self.columns is not None:
            for k1 in self.columns:
                result['Columns'].append(k1.to_map() if k1 else None)

        if self.comment is not None:
            result['Comment'] = self.comment

        if self.database is not None:
            result['Database'] = self.database

        if self.exist is not None:
            result['Exist'] = self.exist

        result['Properties'] = []
        if self.properties is not None:
            for k1 in self.properties:
                result['Properties'].append(k1.to_map() if k1 else None)

        if self.schema is not None:
            result['Schema'] = self.schema

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('Columns') is not None:
            for k1 in m.get('Columns'):
                temp_model = main_models.BatchGetDataSourceTablesResponseBodyDataSourceTablesColumns()
                self.columns.append(temp_model.from_map(k1))

        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('Database') is not None:
            self.database = m.get('Database')

        if m.get('Exist') is not None:
            self.exist = m.get('Exist')

        self.properties = []
        if m.get('Properties') is not None:
            for k1 in m.get('Properties'):
                temp_model = main_models.BatchGetDataSourceTablesResponseBodyDataSourceTablesProperties()
                self.properties.append(temp_model.from_map(k1))

        if m.get('Schema') is not None:
            self.schema = m.get('Schema')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

class BatchGetDataSourceTablesResponseBodyDataSourceTablesProperties(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The name of the property.
        self.key = key
        # The value of the property.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class BatchGetDataSourceTablesResponseBodyDataSourceTablesColumns(DaraModel):
    def __init__(
        self,
        comment: str = None,
        data_type: str = None,
        name: str = None,
        nullable: bool = None,
        partition_key: bool = None,
        primary_key: bool = None,
    ):
        # The comment of the column.
        self.comment = comment
        # The data type of the column.
        self.data_type = data_type
        # The name of the column.
        self.name = name
        # Indicates whether the column is nullable.
        self.nullable = nullable
        # Indicates whether the column is a partition key column. Valid values:
        # - true: Yes.
        # - false: No.
        self.partition_key = partition_key
        # Indicates whether the column is a primary key column. Valid values:
        # - true: Yes.
        # - false: No.
        self.primary_key = primary_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.name is not None:
            result['Name'] = self.name

        if self.nullable is not None:
            result['Nullable'] = self.nullable

        if self.partition_key is not None:
            result['PartitionKey'] = self.partition_key

        if self.primary_key is not None:
            result['PrimaryKey'] = self.primary_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Nullable') is not None:
            self.nullable = m.get('Nullable')

        if m.get('PartitionKey') is not None:
            self.partition_key = m.get('PartitionKey')

        if m.get('PrimaryKey') is not None:
            self.primary_key = m.get('PrimaryKey')

        return self

