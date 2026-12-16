# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateProjectRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        dev_environment_enabled: bool = None,
        dev_role_disabled: bool = None,
        display_name: str = None,
        id: int = None,
        pai_task_enabled: bool = None,
        status: str = None,
    ):
        # The description of the workspace.
        self.description = description
        # Specifies whether to enable an independent development environment. Set this parameter to true to upgrade a workspace in basic mode to standard mode and enable an independent development environment. The development environment of a workspace in standard mode cannot be disabled.
        self.dev_environment_enabled = dev_environment_enabled
        # Specifies whether to disable the development role. Set this parameter to false to enable the development role, which allows users to edit workflows and code. After the development role is enabled, it cannot be disabled.
        self.dev_role_disabled = dev_role_disabled
        # The display name of the workspace.
        self.display_name = display_name
        # The ID of the DataWorks workspace to update. You can obtain the ID from the PagingInfo.Projects[].Id field in the response of the [ListProjects](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListProjects) operation.
        # 
        # This parameter is required.
        self.id = id
        # Specifies whether to enable Platform for AI (PAI) task scheduling. A value of true indicates that PAI task scheduling is enabled. A value of false indicates that PAI task scheduling is disabled. Before you enable this feature for the first time, PAI must be activated for the current DataWorks tenant.
        self.pai_task_enabled = pai_task_enabled
        # Disables or enables the workspace. Valid values:
        # 
        # - Available: enables the workspace.
        # 
        # - Forbidden: disables the workspace.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.dev_environment_enabled is not None:
            result['DevEnvironmentEnabled'] = self.dev_environment_enabled

        if self.dev_role_disabled is not None:
            result['DevRoleDisabled'] = self.dev_role_disabled

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.id is not None:
            result['Id'] = self.id

        if self.pai_task_enabled is not None:
            result['PaiTaskEnabled'] = self.pai_task_enabled

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DevEnvironmentEnabled') is not None:
            self.dev_environment_enabled = m.get('DevEnvironmentEnabled')

        if m.get('DevRoleDisabled') is not None:
            self.dev_role_disabled = m.get('DevRoleDisabled')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('PaiTaskEnabled') is not None:
            self.pai_task_enabled = m.get('PaiTaskEnabled')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

