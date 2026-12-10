# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateApplicationAssignmentRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        principal_name: str = None,
        principal_type: str = None,
    ):
        # The application ID.
        # 
        # Before calling this operation, the assignment type (`AssignmentType`) of the target application must be set to `OnDemand` (on-demand assignment). Valid values of the assignment type:
        # 
        # - `AllowAll`: No assignment is required. All RAM users and roles are allowed to access the application.
        # - `OnDemand`: On-demand assignment. RAM users and roles can access the application only after it is assigned to them.
        # 
        # If the current assignment type of the target application is `AllowAll`, you must first call `SetApplicationAssignmentType` to switch it to `OnDemand`, and then call this operation to assign the application to the specified principal. You can call `GetApplicationProvisionInfo` or `ListApplicationProvisionInfos` to query the current assignment type of the target application.
        # 
        # This parameter is required.
        self.app_id = app_id
        # The principal name of the RAM user or the role name.
        # 
        # - User principal name: The format is `<username>@<account-id>.onaliyun.com`. You can obtain it by calling the `GetUser` or `ListUsers` operation.
        # - Role name: You can obtain it by calling the RAM `ListRoles` operation.
        # 
        # This parameter is required.
        self.principal_name = principal_name
        # The type of the principal to which the application is assigned.
        # 
        # - user: The principal is a RAM user. In this case, PrincipalName must be the user principal name.
        # - role: The principal is a RAM role. In this case, PrincipalName must be the role name.
        # 
        # This parameter is required.
        self.principal_type = principal_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.principal_name is not None:
            result['PrincipalName'] = self.principal_name

        if self.principal_type is not None:
            result['PrincipalType'] = self.principal_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('PrincipalName') is not None:
            self.principal_name = m.get('PrincipalName')

        if m.get('PrincipalType') is not None:
            self.principal_type = m.get('PrincipalType')

        return self

