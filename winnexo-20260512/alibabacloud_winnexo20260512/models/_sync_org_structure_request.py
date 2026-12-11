# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class SyncOrgStructureRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        corp_id: str = None,
        departments: List[main_models.SyncOrgStructureRequestDepartments] = None,
        members: List[main_models.SyncOrgStructureRequestMembers] = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        platform_type: str = None,
        sso_settings_id: str = None,
        sync_members: bool = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is performed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The enterprise identifier. The value must be the same as the corpId returned by listAvailableConfigs.
        # 
        # This parameter is required.
        self.corp_id = corp_id
        # The list of departments. The list must contain at least one root department.
        # 
        # This parameter is required.
        self.departments = departments
        # The list of members. This parameter is required when syncMembers is set to true.
        self.members = members
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). You must specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). You must specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The platform type. Valid values: saml, oauth2, and custom.
        # 
        # This parameter is required.
        self.platform_type = platform_type
        # The SSO configuration ID. This parameter is optional for SAML and OAuth2. If not specified, it is automatically derived based on corpId. If multiple IdPs use the same corpId, you must explicitly specify this parameter. Otherwise, an AMBIGUOUS error is returned. This parameter is not required for custom.
        self.sso_settings_id = sso_settings_id
        # Specifies whether to synchronize member relationships. This parameter is forcibly set to false in custom mode.
        self.sync_members = sync_members
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id

    def validate(self):
        if self.departments:
            for v1 in self.departments:
                 if v1:
                    v1.validate()
        if self.members:
            for v1 in self.members:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.corp_id is not None:
            result['corpId'] = self.corp_id

        result['departments'] = []
        if self.departments is not None:
            for k1 in self.departments:
                result['departments'].append(k1.to_map() if k1 else None)

        result['members'] = []
        if self.members is not None:
            for k1 in self.members:
                result['members'].append(k1.to_map() if k1 else None)

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.platform_type is not None:
            result['platformType'] = self.platform_type

        if self.sso_settings_id is not None:
            result['ssoSettingsId'] = self.sso_settings_id

        if self.sync_members is not None:
            result['syncMembers'] = self.sync_members

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')

        self.departments = []
        if m.get('departments') is not None:
            for k1 in m.get('departments'):
                temp_model = main_models.SyncOrgStructureRequestDepartments()
                self.departments.append(temp_model.from_map(k1))

        self.members = []
        if m.get('members') is not None:
            for k1 in m.get('members'):
                temp_model = main_models.SyncOrgStructureRequestMembers()
                self.members.append(temp_model.from_map(k1))

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('platformType') is not None:
            self.platform_type = m.get('platformType')

        if m.get('ssoSettingsId') is not None:
            self.sso_settings_id = m.get('ssoSettingsId')

        if m.get('syncMembers') is not None:
            self.sync_members = m.get('syncMembers')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

class SyncOrgStructureRequestMembers(DaraModel):
    def __init__(
        self,
        account_id: str = None,
        dept_id: str = None,
        name: str = None,
    ):
        # The user identifier. In SAML scenarios, this is the email address or UPN, and it must match rbj_user_account.account_id.
        self.account_id = account_id
        # The ID of the department to which the member belongs. The value must correspond to a deptId in departments.
        self.dept_id = dept_id
        # The user name. This parameter is optional and used for display purposes.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_id is not None:
            result['accountId'] = self.account_id

        if self.dept_id is not None:
            result['deptId'] = self.dept_id

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accountId') is not None:
            self.account_id = m.get('accountId')

        if m.get('deptId') is not None:
            self.dept_id = m.get('deptId')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class SyncOrgStructureRequestDepartments(DaraModel):
    def __init__(
        self,
        dept_id: str = None,
        dept_name: str = None,
        order: int = None,
        parent_dept_id: str = None,
    ):
        # The department ID. This is an external identifier, and the client must ensure its uniqueness.
        self.dept_id = dept_id
        # The department name.
        self.dept_name = dept_name
        # The sort order. A smaller value indicates a higher priority.
        self.order = order
        # The parent department ID. A value of null indicates a level-1 or root department.
        self.parent_dept_id = parent_dept_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dept_id is not None:
            result['deptId'] = self.dept_id

        if self.dept_name is not None:
            result['deptName'] = self.dept_name

        if self.order is not None:
            result['order'] = self.order

        if self.parent_dept_id is not None:
            result['parentDeptId'] = self.parent_dept_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deptId') is not None:
            self.dept_id = m.get('deptId')

        if m.get('deptName') is not None:
            self.dept_name = m.get('deptName')

        if m.get('order') is not None:
            self.order = m.get('order')

        if m.get('parentDeptId') is not None:
            self.parent_dept_id = m.get('parentDeptId')

        return self

