# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDataLakePartitionByFilterRequest(DaraModel):
    def __init__(
        self,
        catalog_name: str = None,
        data_region: str = None,
        db_name: str = None,
        filter: str = None,
        max_results: int = None,
        next_token: str = None,
        table_name: str = None,
        tid: int = None,
        workspace_id: int = None,
    ):
        # The name of the data catalog.
        # 
        # This parameter is required.
        self.catalog_name = catalog_name
        # The region where the data lake is located.
        # 
        # This parameter is required.
        self.data_region = data_region
        # The name of the database.
        # 
        # This parameter is required.
        self.db_name = db_name
        # The conditional expression. The following operators are supported:
        # 
        # - Comparison operators: =, <>, !=, <, <=, >, and >=. Example: ds>20240101.
        # - Logical operators: AND, OR, and NOT. Example: ds LIKE \"20240%\".
        # - BETWEEN operator: used to specify a range. Example: ds BETWEEN 20240101 AND 20241201.
        # - IN operator: used to specify a set of specific values. Example: ds IN (20240101, 20240102).
        # 
        # This parameter is required.
        self.filter = filter
        # The page size. Maximum value: 100.
        self.max_results = max_results
        # The token for the next query.
        # - If **NextToken** is empty, no subsequent query is available.
        # - If **NextToken** has a return value, the value is the token used to start the next query.
        self.next_token = next_token
        # The name of the table.
        # 
        # This parameter is required.
        self.table_name = table_name
        # The tenant ID.
        # > You can obtain the tenant ID by moving the pointer over the profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_name is not None:
            result['CatalogName'] = self.catalog_name

        if self.data_region is not None:
            result['DataRegion'] = self.data_region

        if self.db_name is not None:
            result['DbName'] = self.db_name

        if self.filter is not None:
            result['Filter'] = self.filter

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.tid is not None:
            result['Tid'] = self.tid

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CatalogName') is not None:
            self.catalog_name = m.get('CatalogName')

        if m.get('DataRegion') is not None:
            self.data_region = m.get('DataRegion')

        if m.get('DbName') is not None:
            self.db_name = m.get('DbName')

        if m.get('Filter') is not None:
            self.filter = m.get('Filter')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

