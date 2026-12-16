# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListProjectsShrinkRequest(DaraModel):
    def __init__(
        self,
        aliyun_resource_group_id: str = None,
        aliyun_resource_tags_shrink: str = None,
        dev_environment_enabled: bool = None,
        dev_role_disabled: bool = None,
        ids_shrink: str = None,
        names_shrink: str = None,
        page_number: int = None,
        page_size: int = None,
        pai_task_enabled: bool = None,
        status: str = None,
    ):
        # The ID of the Alibaba Cloud resource group to which the workspace belongs. You can log on to the [Resource Management console](https://resourcemanager.console.aliyun.com/resource-groups) and go to the Resource Groups page to obtain the ID. You can use this parameter to query the details of workspaces that belong to the specified resource group.
        self.aliyun_resource_group_id = aliyun_resource_group_id
        # The list of tags. You can use this parameter to query the details of workspaces that have any of the specified tag key-value pairs.
        self.aliyun_resource_tags_shrink = aliyun_resource_tags_shrink
        # Specifies whether to query only standard mode workspaces. If you set this parameter to `true`, only workspaces with an independent development environment enabled are returned. If you set this parameter to `false` or leave it empty, workspaces in both modes are returned.
        self.dev_environment_enabled = dev_environment_enabled
        # Specifies whether the development role is disabled. Valid values:
        # 
        # - false: The development role is enabled. This is the default value.
        # - true: The development role is disabled.
        # 
        # You can use this parameter to query the details of workspaces based on whether the development role is enabled or disabled.
        self.dev_role_disabled = dev_role_disabled
        # The IDs of the DataWorks workspaces. You can use this parameter to query the details of specific workspaces by their IDs.
        self.ids_shrink = ids_shrink
        # The names of the DataWorks workspaces. You can use this parameter to query the details of specific workspaces by their names.
        self.names_shrink = names_shrink
        # The page number of the requested data.
        self.page_number = page_number
        # The number of entries per page. Default value: 10. Maximum value: 100.
        self.page_size = page_size
        # Specifies whether to query only workspaces with PAI node scheduling enabled. If you set this parameter to `true`, only workspaces with this feature enabled are returned. If you set this parameter to `false` or leave it empty, a conditional query is performed based on other conditions.
        self.pai_task_enabled = pai_task_enabled
        # The workspace status. Valid values:
        # 
        # - Available: The workspace runs normally.
        # - Initializing: The workspace is being initialized.
        # - InitFailed: The workspace fails to be initialized.
        # - Forbidden: The workspace is manually disabled.
        # - Deleting: The workspace is being deleted.
        # - DeleteFailed: The workspace fails to be deleted.
        # - Frozen: The workspace is frozen due to an overdue payment.
        # - Updating: The workspace is being updated.
        # - UpdateFailed: The workspace fails to be updated.
        # 
        # You can use this parameter to query the details of workspaces that are in the specified status.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliyun_resource_group_id is not None:
            result['AliyunResourceGroupId'] = self.aliyun_resource_group_id

        if self.aliyun_resource_tags_shrink is not None:
            result['AliyunResourceTags'] = self.aliyun_resource_tags_shrink

        if self.dev_environment_enabled is not None:
            result['DevEnvironmentEnabled'] = self.dev_environment_enabled

        if self.dev_role_disabled is not None:
            result['DevRoleDisabled'] = self.dev_role_disabled

        if self.ids_shrink is not None:
            result['Ids'] = self.ids_shrink

        if self.names_shrink is not None:
            result['Names'] = self.names_shrink

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.pai_task_enabled is not None:
            result['PaiTaskEnabled'] = self.pai_task_enabled

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AliyunResourceGroupId') is not None:
            self.aliyun_resource_group_id = m.get('AliyunResourceGroupId')

        if m.get('AliyunResourceTags') is not None:
            self.aliyun_resource_tags_shrink = m.get('AliyunResourceTags')

        if m.get('DevEnvironmentEnabled') is not None:
            self.dev_environment_enabled = m.get('DevEnvironmentEnabled')

        if m.get('DevRoleDisabled') is not None:
            self.dev_role_disabled = m.get('DevRoleDisabled')

        if m.get('Ids') is not None:
            self.ids_shrink = m.get('Ids')

        if m.get('Names') is not None:
            self.names_shrink = m.get('Names')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PaiTaskEnabled') is not None:
            self.pai_task_enabled = m.get('PaiTaskEnabled')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

