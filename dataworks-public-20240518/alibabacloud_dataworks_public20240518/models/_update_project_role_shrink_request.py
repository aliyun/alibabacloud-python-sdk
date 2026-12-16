# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateProjectRoleShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        code: str = None,
        module_permissions_shrink: str = None,
        project_id: int = None,
    ):
        # Reserved field.
        self.client_token = client_token
        # The identifier of the custom role in the target workspace. You can call the [ListProjectRoles](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListProjectRoles) operation and obtain the value from `PagingInfo.ProjectRoles[].Code`.
        # 
        # This parameter is required.
        self.code = code
        # The list of DataWorks module permissions to update. For each item, specify the module identifier `ModuleId` and the permission type `PermissionType`.
        # 
        # This parameter is required.
        self.module_permissions_shrink = module_permissions_shrink
        # The ID of the DataWorks workspace. You can log on to the [DataWorks console](https://dataworks.console.aliyun.com/workspace/list) and go to the workspace management page to obtain the ID.
        # 
        # This parameter specifies the DataWorks workspace used for this API call.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.code is not None:
            result['Code'] = self.code

        if self.module_permissions_shrink is not None:
            result['ModulePermissions'] = self.module_permissions_shrink

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ModulePermissions') is not None:
            self.module_permissions_shrink = m.get('ModulePermissions')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

