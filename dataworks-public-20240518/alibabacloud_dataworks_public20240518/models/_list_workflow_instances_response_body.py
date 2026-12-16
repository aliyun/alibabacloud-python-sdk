# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class ListWorkflowInstancesResponseBody(DaraModel):
    def __init__(
        self,
        paging_info: main_models.ListWorkflowInstancesResponseBodyPagingInfo = None,
        request_id: str = None,
    ):
        # The pagination information.
        self.paging_info = paging_info
        # The request ID. You can use this ID to locate logs and troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.paging_info:
            self.paging_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.paging_info is not None:
            result['PagingInfo'] = self.paging_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PagingInfo') is not None:
            temp_model = main_models.ListWorkflowInstancesResponseBodyPagingInfo()
            self.paging_info = temp_model.from_map(m.get('PagingInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListWorkflowInstancesResponseBodyPagingInfo(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
        workflow_instances: List[main_models.ListWorkflowInstancesResponseBodyPagingInfoWorkflowInstances] = None,
    ):
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of workflow instances that meet the query conditions.
        self.total_count = total_count
        # The list of workflow instances.
        self.workflow_instances = workflow_instances

    def validate(self):
        if self.workflow_instances:
            for v1 in self.workflow_instances:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        result['WorkflowInstances'] = []
        if self.workflow_instances is not None:
            for k1 in self.workflow_instances:
                result['WorkflowInstances'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        self.workflow_instances = []
        if m.get('WorkflowInstances') is not None:
            for k1 in m.get('WorkflowInstances'):
                temp_model = main_models.ListWorkflowInstancesResponseBodyPagingInfoWorkflowInstances()
                self.workflow_instances.append(temp_model.from_map(k1))

        return self

class ListWorkflowInstancesResponseBodyPagingInfoWorkflowInstances(DaraModel):
    def __init__(
        self,
        biz_date: int = None,
        create_time: int = None,
        create_user: str = None,
        env_type: str = None,
        finished_time: int = None,
        id: int = None,
        modify_time: int = None,
        modify_user: str = None,
        name: str = None,
        owner: str = None,
        project_id: int = None,
        started_time: int = None,
        status: str = None,
        tags: List[main_models.ListWorkflowInstancesResponseBodyPagingInfoWorkflowInstancesTags] = None,
        type: str = None,
        unified_workflow_instance_id: int = None,
        workflow_id: int = None,
        workflow_parameters: str = None,
        workflow_task_instance_id: int = None,
    ):
        # The business date. The value is a UNIX timestamp in milliseconds.
        self.biz_date = biz_date
        # The creation time of the workflow instance. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The account ID of the user who created the workflow instance.
        self.create_user = create_user
        # The project environment. Valid values:
        # - Prod: Production.
        # - Dev: Development.
        self.env_type = env_type
        # The time when the workflow instance finished running. The value is a UNIX timestamp in milliseconds.
        self.finished_time = finished_time
        # The unique identifier of the workflow instance.
        self.id = id
        # The last modification time of the workflow instance. The value is a UNIX timestamp in milliseconds.
        self.modify_time = modify_time
        # The account ID of the user who last modified the workflow instance.
        self.modify_user = modify_user
        # The name.
        self.name = name
        # The account ID of the workflow owner.
        self.owner = owner
        # The ID of the DataWorks workspace.
        self.project_id = project_id
        # The time when the workflow instance started running. The value is a UNIX timestamp in milliseconds.
        self.started_time = started_time
        # The running status of the workflow instance. Valid values:
        # - NotRun: Not run.
        # - Running: Running.
        # - WaitTime: Waiting for the trigger time.
        # - CheckingCondition: Checking branch conditions.
        # - WaitResource: Waiting for resources.
        # - Failure: Failed.
        # - Success: Successful.
        # - Checking: Submitted for data quality check.
        self.status = status
        # The task tags.
        self.tags = tags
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
        # The workflow parameters.
        self.workflow_parameters = workflow_parameters
        # The task instance ID corresponding to the workflow instance.
        self.workflow_task_instance_id = workflow_task_instance_id

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_date is not None:
            result['BizDate'] = self.biz_date

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.create_user is not None:
            result['CreateUser'] = self.create_user

        if self.env_type is not None:
            result['EnvType'] = self.env_type

        if self.finished_time is not None:
            result['FinishedTime'] = self.finished_time

        if self.id is not None:
            result['Id'] = self.id

        if self.modify_time is not None:
            result['ModifyTime'] = self.modify_time

        if self.modify_user is not None:
            result['ModifyUser'] = self.modify_user

        if self.name is not None:
            result['Name'] = self.name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.started_time is not None:
            result['StartedTime'] = self.started_time

        if self.status is not None:
            result['Status'] = self.status

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['Type'] = self.type

        if self.unified_workflow_instance_id is not None:
            result['UnifiedWorkflowInstanceId'] = self.unified_workflow_instance_id

        if self.workflow_id is not None:
            result['WorkflowId'] = self.workflow_id

        if self.workflow_parameters is not None:
            result['WorkflowParameters'] = self.workflow_parameters

        if self.workflow_task_instance_id is not None:
            result['WorkflowTaskInstanceId'] = self.workflow_task_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizDate') is not None:
            self.biz_date = m.get('BizDate')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CreateUser') is not None:
            self.create_user = m.get('CreateUser')

        if m.get('EnvType') is not None:
            self.env_type = m.get('EnvType')

        if m.get('FinishedTime') is not None:
            self.finished_time = m.get('FinishedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ModifyTime') is not None:
            self.modify_time = m.get('ModifyTime')

        if m.get('ModifyUser') is not None:
            self.modify_user = m.get('ModifyUser')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('StartedTime') is not None:
            self.started_time = m.get('StartedTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.ListWorkflowInstancesResponseBodyPagingInfoWorkflowInstancesTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UnifiedWorkflowInstanceId') is not None:
            self.unified_workflow_instance_id = m.get('UnifiedWorkflowInstanceId')

        if m.get('WorkflowId') is not None:
            self.workflow_id = m.get('WorkflowId')

        if m.get('WorkflowParameters') is not None:
            self.workflow_parameters = m.get('WorkflowParameters')

        if m.get('WorkflowTaskInstanceId') is not None:
            self.workflow_task_instance_id = m.get('WorkflowTaskInstanceId')

        return self

class ListWorkflowInstancesResponseBodyPagingInfoWorkflowInstancesTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

