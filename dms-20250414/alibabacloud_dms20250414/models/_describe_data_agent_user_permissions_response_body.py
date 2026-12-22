# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class DescribeDataAgentUserPermissionsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeDataAgentUserPermissionsResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The computed data permissions of the user, including the default data access policy, table permissions, and row and column permissions.
        self.data = data
        # The returned status code. A value of Success indicates success, and other values indicate errors.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values: true and false.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DescribeDataAgentUserPermissionsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeDataAgentUserPermissionsResponseBodyData(DaraModel):
    def __init__(
        self,
        data_permission_default_policy: str = None,
        row_column_permissions: List[main_models.DescribeDataAgentUserPermissionsResponseBodyDataRowColumnPermissions] = None,
        table_permissions: List[main_models.DescribeDataAgentUserPermissionsResponseBodyDataTablePermissions] = None,
    ):
        # The default data access policy. Valid values: DENY and ALLOW. This policy is used only when the database has no explicit table permission records.
        self.data_permission_default_policy = data_permission_default_policy
        # The list of row and column permissions organized by database and table. If a column matches both allow and deny rules, the deny rule takes precedence.
        self.row_column_permissions = row_column_permissions
        # The list of table permissions organized by database. If a table matches both allow and deny rules, the deny rule takes precedence.
        self.table_permissions = table_permissions

    def validate(self):
        if self.row_column_permissions:
            for v1 in self.row_column_permissions:
                 if v1:
                    v1.validate()
        if self.table_permissions:
            for v1 in self.table_permissions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_permission_default_policy is not None:
            result['DataPermissionDefaultPolicy'] = self.data_permission_default_policy

        result['RowColumnPermissions'] = []
        if self.row_column_permissions is not None:
            for k1 in self.row_column_permissions:
                result['RowColumnPermissions'].append(k1.to_map() if k1 else None)

        result['TablePermissions'] = []
        if self.table_permissions is not None:
            for k1 in self.table_permissions:
                result['TablePermissions'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataPermissionDefaultPolicy') is not None:
            self.data_permission_default_policy = m.get('DataPermissionDefaultPolicy')

        self.row_column_permissions = []
        if m.get('RowColumnPermissions') is not None:
            for k1 in m.get('RowColumnPermissions'):
                temp_model = main_models.DescribeDataAgentUserPermissionsResponseBodyDataRowColumnPermissions()
                self.row_column_permissions.append(temp_model.from_map(k1))

        self.table_permissions = []
        if m.get('TablePermissions') is not None:
            for k1 in m.get('TablePermissions'):
                temp_model = main_models.DescribeDataAgentUserPermissionsResponseBodyDataTablePermissions()
                self.table_permissions.append(temp_model.from_map(k1))

        return self

class DescribeDataAgentUserPermissionsResponseBodyDataTablePermissions(DaraModel):
    def __init__(
        self,
        allowed_tables: List[str] = None,
        database_key: str = None,
        denied_tables: List[str] = None,
    ):
        # The list of table names that are allowed to be accessed in this database permission record. Wildcard `*` is supported. An empty value indicates that this list is not configured.
        self.allowed_tables = allowed_tables
        # The database identifier for this table permission. Wildcard `*` is supported.
        self.database_key = database_key
        # The list of table names that are denied access in this database permission record. Wildcard `*` is supported. An empty value indicates that this list is not configured.
        self.denied_tables = denied_tables

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allowed_tables is not None:
            result['AllowedTables'] = self.allowed_tables

        if self.database_key is not None:
            result['DatabaseKey'] = self.database_key

        if self.denied_tables is not None:
            result['DeniedTables'] = self.denied_tables

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowedTables') is not None:
            self.allowed_tables = m.get('AllowedTables')

        if m.get('DatabaseKey') is not None:
            self.database_key = m.get('DatabaseKey')

        if m.get('DeniedTables') is not None:
            self.denied_tables = m.get('DeniedTables')

        return self

class DescribeDataAgentUserPermissionsResponseBodyDataRowColumnPermissions(DaraModel):
    def __init__(
        self,
        allowed_columns: List[str] = None,
        database_key: str = None,
        denied_columns: List[str] = None,
        row_filter: str = None,
        table_name: str = None,
    ):
        # The list of column names that are allowed to be accessed in this row and column permission record. Wildcard `*` is supported. An empty value indicates that this list is not configured.
        self.allowed_columns = allowed_columns
        # The database identifier for this row and column permission. Wildcard `*` is supported.
        self.database_key = database_key
        # The list of column names that are denied access in this row and column permission record. Wildcard `*` is supported. An empty value indicates that this list is not configured.
        self.denied_columns = denied_columns
        # The row filter condition for this row and column permission. For example, `month=\"b\"` indicates filtering by the month field. An empty value indicates that no row filtering is performed.
        self.row_filter = row_filter
        # The table name for this row and column permission. Wildcard `*` is supported.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allowed_columns is not None:
            result['AllowedColumns'] = self.allowed_columns

        if self.database_key is not None:
            result['DatabaseKey'] = self.database_key

        if self.denied_columns is not None:
            result['DeniedColumns'] = self.denied_columns

        if self.row_filter is not None:
            result['RowFilter'] = self.row_filter

        if self.table_name is not None:
            result['TableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowedColumns') is not None:
            self.allowed_columns = m.get('AllowedColumns')

        if m.get('DatabaseKey') is not None:
            self.database_key = m.get('DatabaseKey')

        if m.get('DeniedColumns') is not None:
            self.denied_columns = m.get('DeniedColumns')

        if m.get('RowFilter') is not None:
            self.row_filter = m.get('RowFilter')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        return self

