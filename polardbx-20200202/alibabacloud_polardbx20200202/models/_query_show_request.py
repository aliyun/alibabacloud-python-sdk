# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryShowRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        database_name: str = None,
        full: bool = None,
        key: str = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        table_name: str = None,
        variable_name: str = None,
    ):
        # The ID of the PolarDB-X instance to query.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # The database name. This parameter is required for queries marked as "Database name" or "Database name, table name" in the following table. The name must be 1 to 64 characters in length and can contain letters, digits, underscores (_), and hyphens (-).
        self.database_name = database_name
        # Specifies whether to request extended results. Default value: false. For example, when querying PROCESSLIST, you can pass true to obtain the full SQL text. This option requires support from the target kernel.
        self.full = full
        # The query type. For valid values and required name parameters, see the following table.
        # 
        # This parameter is required.
        self.key = key
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The maximum number of rows to return per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The region ID of the instance.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The table name. This parameter is required when querying table definitions, topologies, table information, or metadata locks. Pass the original table name, which must be 1 to 64 characters in length.
        self.table_name = table_name
        # The global variable name. This parameter is only used for VARIABLES. Pass the full variable name of 1 to 64 characters for exact match. If omitted, all global variables are queried.
        self.variable_name = variable_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.database_name is not None:
            result['DatabaseName'] = self.database_name

        if self.full is not None:
            result['Full'] = self.full

        if self.key is not None:
            result['Key'] = self.key

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.variable_name is not None:
            result['VariableName'] = self.variable_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DatabaseName') is not None:
            self.database_name = m.get('DatabaseName')

        if m.get('Full') is not None:
            self.full = m.get('Full')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('VariableName') is not None:
            self.variable_name = m.get('VariableName')

        return self

