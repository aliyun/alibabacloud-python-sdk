# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class AgenticDatabase(DaraModel):
    def __init__(
        self,
        catalog_name: str = None,
        catalog_type: str = None,
        catalog_uuid: str = None,
        database_biz_attrs: Dict[str, Any] = None,
        database_uuid: str = None,
        db_type: str = None,
        description: str = None,
        engine_meta: main_models.AgenticDatabaseEngineMeta = None,
        name: str = None,
        properties: Dict[str, Any] = None,
        qualified_name: str = None,
        region_id: str = None,
        search_name: str = None,
        state: int = None,
        storage_location: str = None,
    ):
        # The name of the catalog to which the database belongs.
        self.catalog_name = catalog_name
        # The type of the catalog to which the database belongs. Valid values:
        # 
        # - **JDBC**: relational database catalog.
        # - **DataLake**: data lake catalog.
        # - **Dataset**: knowledge base catalog.
        self.catalog_type = catalog_type
        # The UUID of the catalog to which the database belongs.
        self.catalog_uuid = catalog_uuid
        # The business attributes of the database, returned as key-value pairs. Currently, this may include **ENV_TYPE**, which indicates the environment type of the database.
        self.database_biz_attrs = database_biz_attrs
        # The unique identifier of the database.
        self.database_uuid = database_uuid
        # The database type inherited from the catalog to which the database belongs. The value is the uppercase name of the database type, such as MYSQL.
        self.db_type = db_type
        # The description of the database.
        self.description = description
        # The metadata of the database engine. This parameter is returned only for databases under JDBC catalogs.
        self.engine_meta = engine_meta
        # The name of the database. For databases that distinguish schemas, such as PostgreSQL, this is the schema name.
        self.name = name
        # The extended properties of the database, returned as key-value pairs. This parameter is returned only for databases under DataLake catalogs.
        self.properties = properties
        # The fully qualified name of the database. For databases that distinguish schemas, such as PostgreSQL, the format is database name.schema name.
        self.qualified_name = qualified_name
        # The region ID of the database.
        self.region_id = region_id
        # The search name of the database. SearchAgenticDatabase matches search keywords based on this name.
        self.search_name = search_name
        # The status of the database. Valid values:
        # 
        # - **0**: normal.
        # - **-1**: deleted.
        self.state = state
        # The storage location. This parameter is returned only for databases under DataLake catalogs.
        self.storage_location = storage_location

    def validate(self):
        if self.engine_meta:
            self.engine_meta.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_name is not None:
            result['CatalogName'] = self.catalog_name

        if self.catalog_type is not None:
            result['CatalogType'] = self.catalog_type

        if self.catalog_uuid is not None:
            result['CatalogUuid'] = self.catalog_uuid

        if self.database_biz_attrs is not None:
            result['DatabaseBizAttrs'] = self.database_biz_attrs

        if self.database_uuid is not None:
            result['DatabaseUuid'] = self.database_uuid

        if self.db_type is not None:
            result['DbType'] = self.db_type

        if self.description is not None:
            result['Description'] = self.description

        if self.engine_meta is not None:
            result['EngineMeta'] = self.engine_meta.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.properties is not None:
            result['Properties'] = self.properties

        if self.qualified_name is not None:
            result['QualifiedName'] = self.qualified_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.search_name is not None:
            result['SearchName'] = self.search_name

        if self.state is not None:
            result['State'] = self.state

        if self.storage_location is not None:
            result['StorageLocation'] = self.storage_location

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CatalogName') is not None:
            self.catalog_name = m.get('CatalogName')

        if m.get('CatalogType') is not None:
            self.catalog_type = m.get('CatalogType')

        if m.get('CatalogUuid') is not None:
            self.catalog_uuid = m.get('CatalogUuid')

        if m.get('DatabaseBizAttrs') is not None:
            self.database_biz_attrs = m.get('DatabaseBizAttrs')

        if m.get('DatabaseUuid') is not None:
            self.database_uuid = m.get('DatabaseUuid')

        if m.get('DbType') is not None:
            self.db_type = m.get('DbType')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EngineMeta') is not None:
            temp_model = main_models.AgenticDatabaseEngineMeta()
            self.engine_meta = temp_model.from_map(m.get('EngineMeta'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Properties') is not None:
            self.properties = m.get('Properties')

        if m.get('QualifiedName') is not None:
            self.qualified_name = m.get('QualifiedName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SearchName') is not None:
            self.search_name = m.get('SearchName')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('StorageLocation') is not None:
            self.storage_location = m.get('StorageLocation')

        return self

