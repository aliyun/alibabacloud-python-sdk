# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GrantResourcePermissionRequest(DaraModel):
    def __init__(
        self,
        grant_command: main_models.GrantResourcePermissionRequestGrantCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
    ):
        # The grant request.
        # 
        # This parameter is required.
        self.grant_command = grant_command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator ID.
        self.op_user_id = op_user_id

    def validate(self):
        if self.grant_command:
            self.grant_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.grant_command is not None:
            result['GrantCommand'] = self.grant_command.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GrantCommand') is not None:
            temp_model = main_models.GrantResourcePermissionRequestGrantCommand()
            self.grant_command = temp_model.from_map(m.get('GrantCommand'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        return self

class GrantResourcePermissionRequestGrantCommand(DaraModel):
    def __init__(
        self,
        account_type: str = None,
        auth_scope: str = None,
        effective_end: str = None,
        operate_list: List[str] = None,
        reason: str = None,
        resource_env: str = None,
        resource_list: List[main_models.GrantResourcePermissionRequestGrantCommandResourceList] = None,
        resource_type: str = None,
        user_id_list: List[str] = None,
    ):
        # Specifies the account type for the entire UserIdList. Valid values: PERSONAL for individual accounts, USER_GROUP for user groups, and PRODUCE for production accounts. If omitted, the server identifies individual and production accounts one by one. When granting permissions to a user group, you must explicitly pass USER_GROUP. For full-scope authorization, you can omit this field or pass PRODUCE, and the server will still verify the actual account type for each ID. Example: `"PRODUCE"` corresponds to a production account, `"USER_GROUP"` corresponds to a user group, and `"PERSONAL"` corresponds to an individual account.
        self.account_type = account_type
        # If omitted, permissions are granted based on the specific resources listed in ResourceList. For single-engine tenants, you can pass projectAllTable to grant permissions on all tables in the selected environment of the project, or pass bizUnitAllLogicTable to grant permissions on all logical tables in the selected environment of the data block. Both full-scope authorizations require that every ID in UserIdList corresponds to a real production account. If any account does not meet this requirement, the entire batch is rejected. Example: `"projectAllTable"` grants full-scope permissions for the project, `"bizUnitAllLogicTable"` grants full-scope permissions for the block, and this field can be omitted when authorizing only a single table.
        self.auth_scope = auth_scope
        # The expiration timestamp in milliseconds.
        self.effective_end = effective_end
        # The operation type.
        # 
        # This parameter is required.
        self.operate_list = operate_list
        # The reason for authorization.
        self.reason = reason
        # The request-level default environment for full-scope authorization of a project or block. Valid values: DEV for the development environment and PROD for the production environment. Each resource item prioritizes its own ResourceEnv. If omitted at the item level, this field is used. If omitted in both places, PROD is used. Example: `"DEV"` authorizes resources without item-specific environments to the development environment, and `"PROD"` authorizes them to the production environment.
        self.resource_env = resource_env
        # The resources.
        # 
        # This parameter is required.
        self.resource_list = resource_list
        # The resource type.
        # 
        # This parameter is required.
        self.resource_type = resource_type
        # The users pending authorization.
        # 
        # This parameter is required.
        self.user_id_list = user_id_list

    def validate(self):
        if self.resource_list:
            for v1 in self.resource_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_type is not None:
            result['AccountType'] = self.account_type

        if self.auth_scope is not None:
            result['AuthScope'] = self.auth_scope

        if self.effective_end is not None:
            result['EffectiveEnd'] = self.effective_end

        if self.operate_list is not None:
            result['OperateList'] = self.operate_list

        if self.reason is not None:
            result['Reason'] = self.reason

        if self.resource_env is not None:
            result['ResourceEnv'] = self.resource_env

        result['ResourceList'] = []
        if self.resource_list is not None:
            for k1 in self.resource_list:
                result['ResourceList'].append(k1.to_map() if k1 else None)

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.user_id_list is not None:
            result['UserIdList'] = self.user_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountType') is not None:
            self.account_type = m.get('AccountType')

        if m.get('AuthScope') is not None:
            self.auth_scope = m.get('AuthScope')

        if m.get('EffectiveEnd') is not None:
            self.effective_end = m.get('EffectiveEnd')

        if m.get('OperateList') is not None:
            self.operate_list = m.get('OperateList')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        if m.get('ResourceEnv') is not None:
            self.resource_env = m.get('ResourceEnv')

        self.resource_list = []
        if m.get('ResourceList') is not None:
            for k1 in m.get('ResourceList'):
                temp_model = main_models.GrantResourcePermissionRequestGrantCommandResourceList()
                self.resource_list.append(temp_model.from_map(k1))

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('UserIdList') is not None:
            self.user_id_list = m.get('UserIdList')

        return self

class GrantResourcePermissionRequestGrantCommandResourceList(DaraModel):
    def __init__(
        self,
        resource_env: str = None,
        resource_id: str = None,
    ):
        # The authorization environment for the current project or data block. Valid values: DEV and PROD. This field takes precedence over GrantCommand.ResourceEnv. For example, if DEV is specified at the request level and PROD is specified for a specific resource item, the item is authorized in the PROD environment. To grant both DEV and PROD permissions for the same project or block, include two identical ResourceIds in ResourceList and specify DEV and PROD for each. Example: `{"ResourceId":"20001","ResourceEnv":"PROD"}` authorizes the item in the PROD environment.
        self.resource_env = resource_env
        # The resource ID.
        self.resource_id = resource_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_env is not None:
            result['ResourceEnv'] = self.resource_env

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceEnv') is not None:
            self.resource_env = m.get('ResourceEnv')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        return self

