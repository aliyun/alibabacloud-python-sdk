# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTasksShrinkRequest(DaraModel):
    def __init__(
        self,
        ids_shrink: str = None,
        name: str = None,
        owner: str = None,
        page_number: int = None,
        page_size: int = None,
        project_env: str = None,
        project_id: int = None,
        runtime_resource: str = None,
        sort_by: str = None,
        task_type: str = None,
        trigger_recurrence: str = None,
        trigger_type: str = None,
        workflow_id: int = None,
    ):
        # The list of task IDs. You can use this parameter to query multiple tasks in a batch.
        self.ids_shrink = ids_shrink
        # The name. Fuzzy match is supported.
        self.name = name
        # The account ID of the task owner.
        self.owner = owner
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 10. Maximum value: 1000.
        self.page_size = page_size
        # The project environment.
        self.project_env = project_env
        # The ID of the DataWorks workspace.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The resource group information. Specify the identifier of the scheduling resource group.
        self.runtime_resource = runtime_resource
        # The sort field. Fields such as modification time and creation time are supported. The format is "Sort field + Sort order (Desc/Asc)" (Asc can be omitted). Valid values for the sort field:
        # 
        # - `ModifyTime (Desc/Asc)`
        # - `CreateTime (Desc/Asc)`
        # - `Id (Desc/Asc)`
        # 
        # Default value: `Id Desc`.
        self.sort_by = sort_by
        # The task type. Examples:
        # 
        # - ODPS_SQL
        # - SPARK
        # - PY_ODPS
        # - PY_ODPS3
        # - ODPS_SCRIPT
        # - ODPS_MR
        # - COMPONENT_SQL
        # - EMR_HIVE
        # - EMR_MR
        # - EMR_SPARK_SQL
        # - EMR_SPARK
        # - EMR_SHELL
        # - EMR_PRESTO
        # - EMR_IMPALA
        # - SPARK_STREAMING
        # - EMR_KYUUBI
        # - EMR_TRINO
        # - HOLOGRES_SQL
        # - HOLOGRES_SYNC_DDL
        # - HOLOGRES_SYNC_DATA
        self.task_type = task_type
        # The running mode upon trigger. This parameter takes effect only when TriggerType is set to Scheduler.
        self.trigger_recurrence = trigger_recurrence
        # Filters tasks by trigger type. `Scheduler` indicates a periodically scheduled task, and `Manual` indicates a manually triggered task.
        self.trigger_type = trigger_type
        # The ID of the workflow to which the task belongs.
        self.workflow_id = workflow_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        if self.project_env is not None:
            result['ProjectEnv'] = self.project_env

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.runtime_resource is not None:
            result['RuntimeResource'] = self.runtime_resource

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        if self.trigger_recurrence is not None:
            result['TriggerRecurrence'] = self.trigger_recurrence

        if self.trigger_type is not None:
            result['TriggerType'] = self.trigger_type

        if self.workflow_id is not None:
            result['WorkflowId'] = self.workflow_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        if m.get('ProjectEnv') is not None:
            self.project_env = m.get('ProjectEnv')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('RuntimeResource') is not None:
            self.runtime_resource = m.get('RuntimeResource')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        if m.get('TriggerRecurrence') is not None:
            self.trigger_recurrence = m.get('TriggerRecurrence')

        if m.get('TriggerType') is not None:
            self.trigger_type = m.get('TriggerType')

        if m.get('WorkflowId') is not None:
            self.workflow_id = m.get('WorkflowId')

        return self

