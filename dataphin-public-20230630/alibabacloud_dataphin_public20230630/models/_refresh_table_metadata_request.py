# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class RefreshTableMetadataRequest(DaraModel):
    def __init__(
        self,
        op_tenant_id: int = None,
        op_user_id: str = None,
        refresh_command: main_models.RefreshTableMetadataRequestRefreshCommand = None,
    ):
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator user.
        self.op_user_id = op_user_id
        # Refreshes a single table at a time, which can be used for source tables that are not yet recorded. Specify only one of ProjectName, CatalogName, or BizUnitName based on the table type. If the source table has been deleted, residual records in the asset inventory may be cleared and a response indicating that the table does not exist may be returned.
        # 
        # This parameter is required.
        self.refresh_command = refresh_command

    def validate(self):
        if self.refresh_command:
            self.refresh_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.refresh_command is not None:
            result['RefreshCommand'] = self.refresh_command.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('RefreshCommand') is not None:
            temp_model = main_models.RefreshTableMetadataRequestRefreshCommand()
            self.refresh_command = temp_model.from_map(m.get('RefreshCommand'))

        return self

class RefreshTableMetadataRequestRefreshCommand(DaraModel):
    def __init__(
        self,
        biz_unit_name: str = None,
        catalog_name: str = None,
        project_name: str = None,
        table_name: str = None,
        table_type: str = None,
    ):
        # Required only for the three types of logical tables. Specify the business unit name.
        self.biz_unit_name = biz_unit_name
        # Required only for CATALOG_TABLE. Specify the catalog name.
        self.catalog_name = catalog_name
        # Required only for PHYSICAL_TABLE. Specify the project name.
        self.project_name = project_name
        # The table name. For Catalog tables, specify the value in the schema.table format.
        # 
        # This parameter is required.
        self.table_name = table_name
        # The table type is case-sensitive. Use PHYSICAL_TABLE for physical tables and views in regular projects, and CATALOG_TABLE for OneCatalog tables. If logical table synchronization is supported, you can select DIM_NORMAL, FACT_PROCESS, or SUM_BIZ_UNIT.
        # 
        # This parameter is required.
        self.table_type = table_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_unit_name is not None:
            result['BizUnitName'] = self.biz_unit_name

        if self.catalog_name is not None:
            result['CatalogName'] = self.catalog_name

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.table_type is not None:
            result['TableType'] = self.table_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizUnitName') is not None:
            self.biz_unit_name = m.get('BizUnitName')

        if m.get('CatalogName') is not None:
            self.catalog_name = m.get('CatalogName')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('TableType') is not None:
            self.table_type = m.get('TableType')

        return self

