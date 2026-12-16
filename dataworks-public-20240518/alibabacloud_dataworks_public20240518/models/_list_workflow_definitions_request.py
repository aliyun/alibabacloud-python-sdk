# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListWorkflowDefinitionsRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        owner: str = None,
        page_number: int = None,
        page_size: int = None,
        project_id: int = None,
        type: str = None,
    ):
        # The name of the workflow. Fuzzy match is supported.
        self.name = name
        # The ID of the owner, which is the UID of the workspace administrator account. Upon logon to the Alibaba Cloud Management Console, you can view the account UID in the Security Settings section of Account Management.
        self.owner = owner
        # The page number of the page to return.
        self.page_number = page_number
        # The number of entries to return on each page. Default value: 10. Maximum value: 100.
        self.page_size = page_size
        # The ID of the DataWorks workspace. You can log on to the [DataWorks console](https://workbench.data.aliyun.com/console) and go to the Workspace Configuration page to obtain the workspace ID.
        # 
        # This parameter specifies the DataWorks workspace for the current API call.
        # 
        # Before you call this operation, make sure that the account used for the call is added to the workspace. After you obtain the workspace ID by querying the associated resource group, you must still verify that the calling account has access permissions to the workspace.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The type of the workflow. This parameter is used as a filter condition. If this parameter is not specified, the default value is CycleWorkflow. Valid values:
        # 
        # - CycleWorkflow
        # - ManualWorkflow
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

