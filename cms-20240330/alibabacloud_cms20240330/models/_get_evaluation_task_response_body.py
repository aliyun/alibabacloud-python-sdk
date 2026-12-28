# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetEvaluationTaskResponseBody(DaraModel):
    def __init__(
        self,
        channel: str = None,
        config: Dict[str, str] = None,
        created_at: int = None,
        data_filter: str = None,
        data_type: str = None,
        description: str = None,
        evaluators: List[main_models.Evaluator] = None,
        region_id: str = None,
        request_id: str = None,
        run_strategies: str = None,
        status: str = None,
        tags: Dict[str, str] = None,
        task_id: str = None,
        task_mode: str = None,
        task_name: str = None,
        updated_at: int = None,
        workspace: str = None,
    ):
        # The channel identifier of the evaluation task, which can be used to filter the evaluation task list.
        self.channel = channel
        # The configuration items of the evaluation task, returned as a map of configuration keys to string values.
        self.config = config
        # The creation time of the evaluation task, represented as a UNIX timestamp in seconds.
        self.created_at = created_at
        # The conditions used to filter the data to be evaluated, returned as a JSON string.
        self.data_filter = data_filter
        # The data type processed by the evaluation task.
        self.data_type = data_type
        # The description provided by the user for the evaluation task.
        self.description = description
        # The list of evaluators used by the task.
        self.evaluators = evaluators
        # The ID of the region where the evaluation task resides.
        self.region_id = region_id
        # Id of the request
        self.request_id = request_id
        # The run strategies of the evaluation task, returned as a JSON string, which describes how the task continuously evaluates new data or retrospectively evaluates historical data.
        self.run_strategies = run_strategies
        # The current execution status of the evaluation task.
        self.status = status
        # The tags of the evaluation task, returned as a map of tag keys to string values.
        self.tags = tags
        # The ID of the evaluation task.
        self.task_id = task_id
        # The execution mode adopted by the evaluation task.
        self.task_mode = task_mode
        # The name of the evaluation task.
        self.task_name = task_name
        # The time when the evaluation task was last modified, represented as a UNIX timestamp in seconds.
        self.updated_at = updated_at
        # The name of the workspace to which the evaluation task belongs.
        self.workspace = workspace

    def validate(self):
        if self.evaluators:
            for v1 in self.evaluators:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel is not None:
            result['channel'] = self.channel

        if self.config is not None:
            result['config'] = self.config

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.data_filter is not None:
            result['dataFilter'] = self.data_filter

        if self.data_type is not None:
            result['dataType'] = self.data_type

        if self.description is not None:
            result['description'] = self.description

        result['evaluators'] = []
        if self.evaluators is not None:
            for k1 in self.evaluators:
                result['evaluators'].append(k1.to_map() if k1 else None)

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.run_strategies is not None:
            result['runStrategies'] = self.run_strategies

        if self.status is not None:
            result['status'] = self.status

        if self.tags is not None:
            result['tags'] = self.tags

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_mode is not None:
            result['taskMode'] = self.task_mode

        if self.task_name is not None:
            result['taskName'] = self.task_name

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('dataFilter') is not None:
            self.data_filter = m.get('dataFilter')

        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')

        if m.get('description') is not None:
            self.description = m.get('description')

        self.evaluators = []
        if m.get('evaluators') is not None:
            for k1 in m.get('evaluators'):
                temp_model = main_models.Evaluator()
                self.evaluators.append(temp_model.from_map(k1))

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('runStrategies') is not None:
            self.run_strategies = m.get('runStrategies')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskMode') is not None:
            self.task_mode = m.get('taskMode')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

