# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetLineageObjectNameRequest(DaraModel):
    def __init__(
        self,
        catalog: str = None,
        column: str = None,
        dbcluster_id: str = None,
        region_id: str = None,
        schema: str = None,
        table: str = None,
    ):
        # The name of the catalog to which the object belongs. Default value: adb.
        self.catalog = catalog
        # The name of the column. If specified, the physical identifier of the column is queried. If omitted, the physical identifier of the table or view is queried.
        self.column = column
        # The ID of the AnalyticDB for MySQL Data Lakehouse Edition cluster for which you want to query lineage information.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The ID of the region where the target cluster is deployed. You can call the DescribeRegions operation to query supported regions.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The name of the database where the table or view resides.
        # 
        # This parameter is required.
        self.schema = schema
        # The name of the table or view.
        # 
        # This parameter is required.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog is not None:
            result['Catalog'] = self.catalog

        if self.column is not None:
            result['Column'] = self.column

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.schema is not None:
            result['Schema'] = self.schema

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Catalog') is not None:
            self.catalog = m.get('Catalog')

        if m.get('Column') is not None:
            self.column = m.get('Column')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Schema') is not None:
            self.schema = m.get('Schema')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

