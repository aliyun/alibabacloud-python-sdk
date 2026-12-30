# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAccountShrinkRequest(DaraModel):
    def __init__(
        self,
        account_description: str = None,
        account_name: str = None,
        account_password: str = None,
        account_type: str = None,
        dbcluster_id: str = None,
        engine: str = None,
        promql_insert_privileges_shrink: str = None,
        promql_select_node_percentage: float = None,
        promql_select_privileges_shrink: str = None,
        ram_user_list_shrink: str = None,
        resource_group_name: str = None,
    ):
        # The description of the account. The description must meet the following requirements:
        # - It cannot start with `http://` or `https://`.
        # - It can be up to 256 characters in length.
        self.account_description = account_description
        # The name of the database account. The name must meet the following requirements:
        # - It must start with a lowercase letter and end with a lowercase letter or a digit.
        # - It can contain only lowercase letters, digits, and underscores (_).
        # 
        # This parameter is required.
        self.account_name = account_name
        # The password of the database account. The password must meet the following requirements:
        # - It must contain at least three of the following character types: uppercase letters, lowercase letters, digits, and special characters.
        # - Special characters include: `!@#$%^&*()_+-=`
        # - It must be 8 to 32 characters in length.
        # 
        # This parameter is required.
        self.account_password = account_password
        # The type of the account. Valid values:
        # - **Normal**: regular account.
        # - **Super**: privileged account.
        # 
        # This parameter is required.
        self.account_type = account_type
        # <props="china">The ID of the Enterprise Edition, Basic Edition, or Data Lakehouse Edition cluster.
        # <props="intl">The ID of the Data Lakehouse Edition cluster.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The database engine. Valid values:
        # 
        # - **AnalyticDB** (default): AnalyticDB for MySQL engine.
        # - **Clickhouse**: wide table engine.
        self.engine = engine
        # The list of PromQL write permissions.
        self.promql_insert_privileges_shrink = promql_insert_privileges_shrink
        # The percentage of PromQL query nodes.
        self.promql_select_node_percentage = promql_select_node_percentage
        # The list of PromQL query permissions.
        self.promql_select_privileges_shrink = promql_select_privileges_shrink
        # The list of IDs of the Alibaba Cloud Resource Access Management (RAM) users to be bound. Currently, only one RAM user can be bound.
        self.ram_user_list_shrink = ram_user_list_shrink
        # The name of the resource group.
        self.resource_group_name = resource_group_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_description is not None:
            result['AccountDescription'] = self.account_description

        if self.account_name is not None:
            result['AccountName'] = self.account_name

        if self.account_password is not None:
            result['AccountPassword'] = self.account_password

        if self.account_type is not None:
            result['AccountType'] = self.account_type

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.promql_insert_privileges_shrink is not None:
            result['PromqlInsertPrivileges'] = self.promql_insert_privileges_shrink

        if self.promql_select_node_percentage is not None:
            result['PromqlSelectNodePercentage'] = self.promql_select_node_percentage

        if self.promql_select_privileges_shrink is not None:
            result['PromqlSelectPrivileges'] = self.promql_select_privileges_shrink

        if self.ram_user_list_shrink is not None:
            result['RamUserList'] = self.ram_user_list_shrink

        if self.resource_group_name is not None:
            result['ResourceGroupName'] = self.resource_group_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountDescription') is not None:
            self.account_description = m.get('AccountDescription')

        if m.get('AccountName') is not None:
            self.account_name = m.get('AccountName')

        if m.get('AccountPassword') is not None:
            self.account_password = m.get('AccountPassword')

        if m.get('AccountType') is not None:
            self.account_type = m.get('AccountType')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('PromqlInsertPrivileges') is not None:
            self.promql_insert_privileges_shrink = m.get('PromqlInsertPrivileges')

        if m.get('PromqlSelectNodePercentage') is not None:
            self.promql_select_node_percentage = m.get('PromqlSelectNodePercentage')

        if m.get('PromqlSelectPrivileges') is not None:
            self.promql_select_privileges_shrink = m.get('PromqlSelectPrivileges')

        if m.get('RamUserList') is not None:
            self.ram_user_list_shrink = m.get('RamUserList')

        if m.get('ResourceGroupName') is not None:
            self.resource_group_name = m.get('ResourceGroupName')

        return self

