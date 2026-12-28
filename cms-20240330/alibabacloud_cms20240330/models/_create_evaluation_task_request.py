# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class CreateEvaluationTaskRequest(DaraModel):
    def __init__(
        self,
        channel: str = None,
        config: Dict[str, str] = None,
        data_filter: str = None,
        data_type: str = None,
        description: str = None,
        evaluators: List[main_models.Evaluator] = None,
        run_strategies: str = None,
        tags: Dict[str, str] = None,
        task_mode: str = None,
        task_name: str = None,
    ):
        # The source channel of the evaluation task.
        self.channel = channel
        # The configuration items of the evaluation task, passed as key-value pairs. The value of a configuration item is a string. In the example, `dataScope` indicates the level of trace evaluation.
        self.config = config
        # Filters the data to be evaluated to limit the scope of data involved in the current evaluation. Trace evaluation can be filtered by service name. The example is represented as a JSON string.
        self.data_filter = data_filter
        # The type of data to be evaluated. `trace` indicates application trace data.
        self.data_type = data_type
        # The description of the evaluation task, which can be used to record the evaluation purpose.
        self.description = description
        # The list of evaluators to execute the current evaluation. Each element configures one evaluator.
        self.evaluators = evaluators
        # The run strategies of the evaluation task, used to configure when to evaluate the selected data. Continuous evaluation processes new data at configured intervals. The example is represented as a JSON string.
        self.run_strategies = run_strategies
        # The tags of the evaluation task, passed as key-value pairs with string values. For example, you can use the key `env` and the value `dev` to indicate the development environment.
        self.tags = tags
        # The execution mode adopted by the evaluation task.
        self.task_mode = task_mode
        # The name of the evaluation task, used to identify the task in the task list.
        self.task_name = task_name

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

        if self.run_strategies is not None:
            result['runStrategies'] = self.run_strategies

        if self.tags is not None:
            result['tags'] = self.tags

        if self.task_mode is not None:
            result['taskMode'] = self.task_mode

        if self.task_name is not None:
            result['taskName'] = self.task_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('config') is not None:
            self.config = m.get('config')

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

        if m.get('runStrategies') is not None:
            self.run_strategies = m.get('runStrategies')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('taskMode') is not None:
            self.task_mode = m.get('taskMode')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        return self

