# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AgenticResourceOwner(DaraModel):
    def __init__(
        self,
        catalog_alias: str = None,
        catalog_data_source_type: str = None,
        catalog_env_type: str = None,
        catalog_host: str = None,
        catalog_port: str = None,
        catalog_uuid: str = None,
        data_source_uuid: str = None,
        database_qualified_name: str = None,
        database_uuid: str = None,
        grant_by: str = None,
        grant_from: str = None,
        owner_principal_id: str = None,
        owner_principal_type: str = None,
        resource_type: str = None,
    ):
        # 实例别名，来自资源所属 Catalog 的展示属性，仅用于前端展示，与数据权限列表对齐。仅「我的资产 / 负责的资源」查询场景回填，其余场景为 null
        self.catalog_alias = catalog_alias
        # 实例数据源类型，仅用于前端展示。仅「我的资产 / 负责的资源」查询场景回填，其余场景为 null
        self.catalog_data_source_type = catalog_data_source_type
        # 实例环境类型，仅用于前端展示。仅「我的资产 / 负责的资源」查询场景回填，其余场景为 null
        self.catalog_env_type = catalog_env_type
        # 实例 host，仅用于前端展示；内置示例数据源会脱敏为 ******。仅「我的资产 / 负责的资源」查询场景回填，其余场景为 null
        self.catalog_host = catalog_host
        # 实例 port，仅用于前端展示；内置示例数据源会脱敏为 ******。仅「我的资产 / 负责的资源」查询场景回填，其余场景为 null
        self.catalog_port = catalog_port
        # 资源所属 Catalog 的 uuid
        self.catalog_uuid = catalog_uuid
        # 资源所属实例数据源 uuid，仅用于前端展示与实例定位，非敏感连接信息不脱敏。仅「我的资产 / 负责的资源」查询场景回填，其余场景为 null
        self.data_source_uuid = data_source_uuid
        # 库限定名，仅 ResourceType=DATABASE 且下游回填时有值，便于前端直接展示。MySQL 系为库名本身，PostgreSQL / SQL Server 系为 库名.Schema 名
        self.database_qualified_name = database_qualified_name
        # 库 uuid，仅 ResourceType=DATABASE 时有值
        self.database_uuid = database_uuid
        # 登记该归属关系的操作人主体 id。查「我的资产」场景下游不返回该字段，为 null
        self.grant_by = grant_by
        # 归属来源渠道。CONSOLE=控制台人工登记；其余值由系统内建归属写入。查「我的资产」场景下游不返回该字段，为 null
        self.grant_from = grant_from
        # Owner 主体 id（usr_ / agt_ 前缀的网关内部主体 id，非阿里云 uid）
        self.owner_principal_id = owner_principal_id
        # Owner 主体类型。USER=人类用户；AGENT=托管 Agent
        self.owner_principal_type = owner_principal_type
        # 归属层级。INSTANCE=实例级归属（坐标只有 CatalogUuid）；DATABASE=库级归属（坐标为 CatalogUuid + DatabaseUuid）
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_alias is not None:
            result['CatalogAlias'] = self.catalog_alias

        if self.catalog_data_source_type is not None:
            result['CatalogDataSourceType'] = self.catalog_data_source_type

        if self.catalog_env_type is not None:
            result['CatalogEnvType'] = self.catalog_env_type

        if self.catalog_host is not None:
            result['CatalogHost'] = self.catalog_host

        if self.catalog_port is not None:
            result['CatalogPort'] = self.catalog_port

        if self.catalog_uuid is not None:
            result['CatalogUuid'] = self.catalog_uuid

        if self.data_source_uuid is not None:
            result['DataSourceUuid'] = self.data_source_uuid

        if self.database_qualified_name is not None:
            result['DatabaseQualifiedName'] = self.database_qualified_name

        if self.database_uuid is not None:
            result['DatabaseUuid'] = self.database_uuid

        if self.grant_by is not None:
            result['GrantBy'] = self.grant_by

        if self.grant_from is not None:
            result['GrantFrom'] = self.grant_from

        if self.owner_principal_id is not None:
            result['OwnerPrincipalId'] = self.owner_principal_id

        if self.owner_principal_type is not None:
            result['OwnerPrincipalType'] = self.owner_principal_type

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CatalogAlias') is not None:
            self.catalog_alias = m.get('CatalogAlias')

        if m.get('CatalogDataSourceType') is not None:
            self.catalog_data_source_type = m.get('CatalogDataSourceType')

        if m.get('CatalogEnvType') is not None:
            self.catalog_env_type = m.get('CatalogEnvType')

        if m.get('CatalogHost') is not None:
            self.catalog_host = m.get('CatalogHost')

        if m.get('CatalogPort') is not None:
            self.catalog_port = m.get('CatalogPort')

        if m.get('CatalogUuid') is not None:
            self.catalog_uuid = m.get('CatalogUuid')

        if m.get('DataSourceUuid') is not None:
            self.data_source_uuid = m.get('DataSourceUuid')

        if m.get('DatabaseQualifiedName') is not None:
            self.database_qualified_name = m.get('DatabaseQualifiedName')

        if m.get('DatabaseUuid') is not None:
            self.database_uuid = m.get('DatabaseUuid')

        if m.get('GrantBy') is not None:
            self.grant_by = m.get('GrantBy')

        if m.get('GrantFrom') is not None:
            self.grant_from = m.get('GrantFrom')

        if m.get('OwnerPrincipalId') is not None:
            self.owner_principal_id = m.get('OwnerPrincipalId')

        if m.get('OwnerPrincipalType') is not None:
            self.owner_principal_type = m.get('OwnerPrincipalType')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        return self

