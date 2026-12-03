# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from darabonba.model import DaraModel

class CreateMmsTimerRequest(DaraModel):
    def __init__(
        self,
        column_mapping: Dict[str, str] = None,
        enable_data_migration: bool = None,
        enable_schema_migration: bool = None,
        enable_verification: bool = None,
        name: str = None,
        others: Dict[str, Any] = None,
        partition_filters: Dict[str, str] = None,
        partitions: List[int] = None,
        schedule_type: str = None,
        source_id: int = None,
        src_db_name: str = None,
        table_black_list: List[str] = None,
        table_mapping: Dict[str, str] = None,
        table_white_list: List[str] = None,
        tables: List[str] = None,
        value: str = None,
    ):
        # The mapping from the source column name to the destination column name.
        self.column_mapping = column_mapping
        # Specifies whether to migrate the table data.
        self.enable_data_migration = enable_data_migration
        # Specifies whether to migrate the table schema.
        self.enable_schema_migration = enable_schema_migration
        # Specifies whether to enable verification. Currently, the verification method is to execute SELECT COUNT on the source and destination ends and compare the number of rows.
        self.enable_verification = enable_verification
        # The name of the scheduled task.
        self.name = name
        # Other configuration information.
        self.others = others
        # The partition filter expression. Configure the partition filter expression corresponding to the specified table.
        self.partition_filters = partition_filters
        # When type is set to Partitions, this parameter specifies the list of partition IDs of the tables to be migrated.
        self.partitions = partitions
        # The schedule type of the scheduled task. Valid values: Daily (scheduled daily) and Hourly (scheduled hourly).
        self.schedule_type = schedule_type
        # The ID of the data source.
        self.source_id = source_id
        # The name of the source database. Note: This parameter is actually required. If it is not provided, the service returns ILLEGAL_ARGUMENT.
        self.src_db_name = src_db_name
        # When type is set to Database, this parameter specifies the tables to be excluded from migration by using tableBlackList.
        self.table_black_list = table_black_list
        # The mapping from the source table name to the destination table name.
        self.table_mapping = table_mapping
        # When type is set to Database, this parameter specifies the list of tables to be migrated. If tableWhiteList is not specified, all tables under the corresponding database are migrated.
        self.table_white_list = table_white_list
        # When type is set to Tables, this parameter specifies the list of names of the tables to be migrated.
        self.tables = tables
        # The scheduled execution time. When scheduleType is set to Daily, the value is in the HH:MM format. When scheduleType is set to Hourly, the value is in the MM format.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.column_mapping is not None:
            result['columnMapping'] = self.column_mapping

        if self.enable_data_migration is not None:
            result['enableDataMigration'] = self.enable_data_migration

        if self.enable_schema_migration is not None:
            result['enableSchemaMigration'] = self.enable_schema_migration

        if self.enable_verification is not None:
            result['enableVerification'] = self.enable_verification

        if self.name is not None:
            result['name'] = self.name

        if self.others is not None:
            result['others'] = self.others

        if self.partition_filters is not None:
            result['partitionFilters'] = self.partition_filters

        if self.partitions is not None:
            result['partitions'] = self.partitions

        if self.schedule_type is not None:
            result['scheduleType'] = self.schedule_type

        if self.source_id is not None:
            result['sourceId'] = self.source_id

        if self.src_db_name is not None:
            result['srcDbName'] = self.src_db_name

        if self.table_black_list is not None:
            result['tableBlackList'] = self.table_black_list

        if self.table_mapping is not None:
            result['tableMapping'] = self.table_mapping

        if self.table_white_list is not None:
            result['tableWhiteList'] = self.table_white_list

        if self.tables is not None:
            result['tables'] = self.tables

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('columnMapping') is not None:
            self.column_mapping = m.get('columnMapping')

        if m.get('enableDataMigration') is not None:
            self.enable_data_migration = m.get('enableDataMigration')

        if m.get('enableSchemaMigration') is not None:
            self.enable_schema_migration = m.get('enableSchemaMigration')

        if m.get('enableVerification') is not None:
            self.enable_verification = m.get('enableVerification')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('others') is not None:
            self.others = m.get('others')

        if m.get('partitionFilters') is not None:
            self.partition_filters = m.get('partitionFilters')

        if m.get('partitions') is not None:
            self.partitions = m.get('partitions')

        if m.get('scheduleType') is not None:
            self.schedule_type = m.get('scheduleType')

        if m.get('sourceId') is not None:
            self.source_id = m.get('sourceId')

        if m.get('srcDbName') is not None:
            self.src_db_name = m.get('srcDbName')

        if m.get('tableBlackList') is not None:
            self.table_black_list = m.get('tableBlackList')

        if m.get('tableMapping') is not None:
            self.table_mapping = m.get('tableMapping')

        if m.get('tableWhiteList') is not None:
            self.table_white_list = m.get('tableWhiteList')

        if m.get('tables') is not None:
            self.tables = m.get('tables')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

