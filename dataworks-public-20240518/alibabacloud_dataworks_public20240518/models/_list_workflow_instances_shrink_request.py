# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListWorkflowInstancesShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_date: int = None,
        env_type: str = None,
        filter: str = None,
        ids_shrink: str = None,
        name: str = None,
        owner: str = None,
        page_number: int = None,
        page_size: int = None,
        project_id: int = None,
        sort_by: str = None,
        tags_shrink: str = None,
        type: str = None,
        unified_workflow_instance_id: int = None,
        workflow_id: int = None,
    ):
        # The business date. Typically, this is 00:00:00 of the day before the scheduled time of the periodic instance, in the format of a millisecond-level timestamp, such as 1743350400000.
        # 
        # This parameter is required.
        self.biz_date = biz_date
        # The project environment. Valid values:
        # - Prod: Production.
        # - Dev: Development.
        self.env_type = env_type
        # The filter conditions, passed as a JSON string. Multiple conditions must be met simultaneously. Use `status` to filter by instance running status, and `executionDate` to filter by instance creation date. For `executionDate`, enter a 13-digit millisecond-level UNIX timestamp string.
        self.filter = filter
        # The list of workflow instance IDs. You can use this parameter to query multiple workflow instances in batches by their IDs.
        self.ids_shrink = ids_shrink
        # The name. Fuzzy match is supported.
        self.name = name
        # The account ID of the owner.
        self.owner = owner
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10.
        self.page_size = page_size
        # The ID of the DataWorks workspace.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The list of sort fields. Fields such as scheduled time and start time are supported. The format is "SortField+SortOrder(Desc/Asc)". Asc can be omitted. Valid values for sort fields:
        # - TriggerTime (Desc/Asc)
        # - StartedTime (Desc/Asc)
        # - FinishedTime (Desc/Asc)
        # - CreateTime (Desc/Asc)
        # - Id (Desc/Asc)
        # 
        # Default value: Id Desc.
        self.sort_by = sort_by
        # The list of tags. If an instance matches any of the specified tags, it is returned in the result.
        self.tags_shrink = tags_shrink
        # The type of the workflow instance. Valid values:
        # - Normal: Periodic scheduling.
        # - Manual: Manual task.
        # - SmokeTest: Test.
        # - SupplementData: Data backfill.
        # - ManualWorkflow: Manual workflow.
        # - TriggerWorkflow: Triggered workflow.
        self.type = type
        # The unified workflow instance ID. This field has the same value for all workflow instances within a specific business date under a single trigger.
        self.unified_workflow_instance_id = unified_workflow_instance_id
        # The ID of the associated workflow.
        self.workflow_id = workflow_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_date is not None:
            result['BizDate'] = self.biz_date

        if self.env_type is not None:
            result['EnvType'] = self.env_type

        if self.filter is not None:
            result['Filter'] = self.filter

        if self.ids_shrink is not None:
            result['Ids'] = self.ids_shrink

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

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.tags_shrink is not None:
            result['Tags'] = self.tags_shrink

        if self.type is not None:
            result['Type'] = self.type

        if self.unified_workflow_instance_id is not None:
            result['UnifiedWorkflowInstanceId'] = self.unified_workflow_instance_id

        if self.workflow_id is not None:
            result['WorkflowId'] = self.workflow_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizDate') is not None:
            self.biz_date = m.get('BizDate')

        if m.get('EnvType') is not None:
            self.env_type = m.get('EnvType')

        if m.get('Filter') is not None:
            self.filter = m.get('Filter')

        if m.get('Ids') is not None:
            self.ids_shrink = m.get('Ids')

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

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('Tags') is not None:
            self.tags_shrink = m.get('Tags')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UnifiedWorkflowInstanceId') is not None:
            self.unified_workflow_instance_id = m.get('UnifiedWorkflowInstanceId')

        if m.get('WorkflowId') is not None:
            self.workflow_id = m.get('WorkflowId')

        return self

