# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeArchiveTableListRequest(DaraModel):
    def __init__(
        self,
        dbinstance_name: str = None,
        page_index: int = None,
        page_size: int = None,
        region_id: str = None,
        schema_name: str = None,
        status: str = None,
        table_name: str = None,
    ):
        # The name of the PolarDB-X instance.
        # 
        # This parameter is required.
        self.dbinstance_name = dbinstance_name
        # The page number. Pages start from 1.
        # 
        # This parameter is required.
        self.page_index = page_index
        # The number of tables to return on each page. Default value: 20.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The database name used to filter archived tables.
        self.schema_name = schema_name
        # The archiving status used to filter tables. Valid values: SUCCESS, PAUSE, and RUNNING.
        self.status = status
        # The table name used to filter archived tables.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_name is not None:
            result['DBInstanceName'] = self.dbinstance_name

        if self.page_index is not None:
            result['PageIndex'] = self.page_index

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.schema_name is not None:
            result['SchemaName'] = self.schema_name

        if self.status is not None:
            result['Status'] = self.status

        if self.table_name is not None:
            result['TableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceName') is not None:
            self.dbinstance_name = m.get('DBInstanceName')

        if m.get('PageIndex') is not None:
            self.page_index = m.get('PageIndex')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SchemaName') is not None:
            self.schema_name = m.get('SchemaName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        return self

