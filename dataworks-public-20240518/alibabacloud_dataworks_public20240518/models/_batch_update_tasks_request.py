# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class BatchUpdateTasksRequest(DaraModel):
    def __init__(
        self,
        comment: str = None,
        tasks: List[main_models.BatchUpdateTasksRequestTasks] = None,
    ):
        # The comment.
        self.comment = comment
        # The list of nodes to update. You can specify up to 50 nodes at a time. For each node, specify the node ID and the fields to be updated.
        self.tasks = tasks

    def validate(self):
        if self.tasks:
            for v1 in self.tasks:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        result['Tasks'] = []
        if self.tasks is not None:
            for k1 in self.tasks:
                result['Tasks'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        self.tasks = []
        if m.get('Tasks') is not None:
            for k1 in m.get('Tasks'):
                temp_model = main_models.BatchUpdateTasksRequestTasks()
                self.tasks.append(temp_model.from_map(k1))

        return self

class BatchUpdateTasksRequestTasks(DaraModel):
    def __init__(
        self,
        data_source: main_models.BatchUpdateTasksRequestTasksDataSource = None,
        description: str = None,
        env_type: str = None,
        id: int = None,
        name: str = None,
        owner: str = None,
        rerun_interval: int = None,
        rerun_mode: str = None,
        rerun_times: int = None,
        runtime_resource: main_models.BatchUpdateTasksRequestTasksRuntimeResource = None,
        tags: List[main_models.BatchUpdateTasksRequestTasksTags] = None,
        timeout: int = None,
        trigger: main_models.BatchUpdateTasksRequestTasksTrigger = None,
    ):
        # The associated data source information.
        self.data_source = data_source
        # The description.
        self.description = description
        # The workspace environment. Valid values:
        # 
        # - `Prod`: production
        # - `Dev`: development
        self.env_type = env_type
        # The ID of the node to update. You can obtain the ID from the `PagingInfo.Tasks[].Id` parameter returned by the [ListTasks](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListTasks) operation.
        # 
        # This parameter is required.
        self.id = id
        # The name.
        self.name = name
        # The account ID of the node owner.
        self.owner = owner
        # The retry interval, in seconds.
        self.rerun_interval = rerun_interval
        # The configuration that specifies whether a node can be rerun. Valid values:
        # - AllDenied: The node cannot be rerun regardless of success or failure.
        # - FailureAllowed: The node can be rerun only if it fails.
        # - AllAllowed: The node can be rerun regardless of success or failure.
        self.rerun_mode = rerun_mode
        # The number of retries. This parameter takes effect only when the node is configured to be rerunnable.
        self.rerun_times = rerun_times
        # The runtime environment configuration, such as the resource group information.
        self.runtime_resource = runtime_resource
        # The list of node tags.
        self.tags = tags
        # The timeout period for node execution, in seconds. The scheduling system uses this configuration in whole hours. The specified number of seconds is rounded down to the nearest hour.
        self.timeout = timeout
        # The trigger mode of the node.
        self.trigger = trigger

    def validate(self):
        if self.data_source:
            self.data_source.validate()
        if self.runtime_resource:
            self.runtime_resource.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.trigger:
            self.trigger.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_source is not None:
            result['DataSource'] = self.data_source.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.env_type is not None:
            result['EnvType'] = self.env_type

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.rerun_interval is not None:
            result['RerunInterval'] = self.rerun_interval

        if self.rerun_mode is not None:
            result['RerunMode'] = self.rerun_mode

        if self.rerun_times is not None:
            result['RerunTimes'] = self.rerun_times

        if self.runtime_resource is not None:
            result['RuntimeResource'] = self.runtime_resource.to_map()

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.timeout is not None:
            result['Timeout'] = self.timeout

        if self.trigger is not None:
            result['Trigger'] = self.trigger.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSource') is not None:
            temp_model = main_models.BatchUpdateTasksRequestTasksDataSource()
            self.data_source = temp_model.from_map(m.get('DataSource'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EnvType') is not None:
            self.env_type = m.get('EnvType')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('RerunInterval') is not None:
            self.rerun_interval = m.get('RerunInterval')

        if m.get('RerunMode') is not None:
            self.rerun_mode = m.get('RerunMode')

        if m.get('RerunTimes') is not None:
            self.rerun_times = m.get('RerunTimes')

        if m.get('RuntimeResource') is not None:
            temp_model = main_models.BatchUpdateTasksRequestTasksRuntimeResource()
            self.runtime_resource = temp_model.from_map(m.get('RuntimeResource'))

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.BatchUpdateTasksRequestTasksTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')

        if m.get('Trigger') is not None:
            temp_model = main_models.BatchUpdateTasksRequestTasksTrigger()
            self.trigger = temp_model.from_map(m.get('Trigger'))

        return self

class BatchUpdateTasksRequestTasksTrigger(DaraModel):
    def __init__(
        self,
        cron: str = None,
        end_time: str = None,
        recurrence: str = None,
        start_time: str = None,
        type: str = None,
    ):
        # The cron expression. This parameter takes effect only when Type is set to Scheduler.
        self.cron = cron
        # The expiration time of the periodic trigger. This parameter takes effect only when Type is set to Scheduler. The format is `yyyy-mm-dd hh:mm:ss`.
        self.end_time = end_time
        # The execution mode when triggered. This parameter takes effect only when type is set to Scheduler. Valid values:
        # - Pause: Pauses the task.
        # - Skip: Performs a dry run.
        # - Normal: Runs the task normally.
        self.recurrence = recurrence
        # The effective time of the periodic trigger. This parameter takes effect only when Type is set to Scheduler. The format is `yyyy-mm-dd hh:mm:ss`.
        self.start_time = start_time
        # The trigger type. Valid values:
        # - `Scheduler`: triggered by a scheduling cycle
        # - `Manual`: triggered manually
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cron is not None:
            result['Cron'] = self.cron

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.recurrence is not None:
            result['Recurrence'] = self.recurrence

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cron') is not None:
            self.cron = m.get('Cron')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Recurrence') is not None:
            self.recurrence = m.get('Recurrence')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class BatchUpdateTasksRequestTasksTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        # 
        # This parameter is required.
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

class BatchUpdateTasksRequestTasksRuntimeResource(DaraModel):
    def __init__(
        self,
        cu: str = None,
        image: str = None,
        resource_group_id: str = None,
    ):
        # The CU consumption configured for node execution.
        self.cu = cu
        # The ID of the image configured for node execution.
        self.image = image
        # The identifier of the scheduling resource group configured for node execution.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cu is not None:
            result['Cu'] = self.cu

        if self.image is not None:
            result['Image'] = self.image

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cu') is not None:
            self.cu = m.get('Cu')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

class BatchUpdateTasksRequestTasksDataSource(DaraModel):
    def __init__(
        self,
        name: str = None,
    ):
        # The name of the data source.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

