# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCrossRegionRepTablesRequest(DaraModel):
    def __init__(
        self,
        backup_region: str = None,
        page_number: int = None,
        page_size: int = None,
        schema_name: str = None,
        table_name: str = None,
        tenant_id: str = None,
    ):
        # The ID of the backup region for the replication task. This parameter is required.
        # 
        # This parameter is required.
        self.backup_region = backup_region
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The maximum number of tables to return per page. Default value: 10. The value must be greater than 0. If the value exceeds 50, it is processed as 50.
        self.page_size = page_size
        # The name of the schema to which the table belongs. The match is performed based on the full name. If this parameter is omitted or an empty string is passed, tables are not filtered by schema.
        self.schema_name = schema_name
        # The name of the table. The match is performed based on the full name. If this parameter is omitted or an empty string is passed, tables are not filtered by table name.
        self.table_name = table_name
        # The ID of the tenant to which the replication task belongs. If this parameter is omitted or an empty string is passed, the tenant ID corresponding to the current request identity is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_region is not None:
            result['backupRegion'] = self.backup_region

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        if self.table_name is not None:
            result['tableName'] = self.table_name

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backupRegion') is not None:
            self.backup_region = m.get('backupRegion')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

