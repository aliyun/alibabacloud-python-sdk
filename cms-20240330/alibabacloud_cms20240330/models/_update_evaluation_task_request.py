# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateEvaluationTaskRequest(DaraModel):
    def __init__(
        self,
        channel: str = None,
        config: Dict[str, str] = None,
        data_filter: str = None,
        description: str = None,
        evaluators: List[main_models.Evaluator] = None,
        run_strategies: str = None,
        status: str = None,
        tags: Dict[str, str] = None,
    ):
        # The channel identifier associated with the evaluation task, which corresponds to the channel filter field in list queries.
        self.channel = channel
        # The configuration items of the evaluation task. The key is the configuration item name and the value is a string. In the example, `dataScope` is set to `trace`, indicating that the entire call chain is used as the evaluation scope.
        self.config = config
        # The filter conditions for the evaluation data, used to limit the scope of data included in the evaluation. Passed as a JSON string. The example filters by service name and specifies the maximum number of records and the sampling ratio.
        self.data_filter = data_filter
        # The description of the evaluation task, used to record the purpose of the task.
        self.description = description
        # The list of evaluators used by the evaluation task. Each item is the configuration of an evaluator.
        self.evaluators = evaluators
        # The run strategies for the evaluation task, used to set the execution method of the task. Passed as a JSON string. The example performs continuous evaluation on new data every hour with a data delay of 5 minutes.
        self.run_strategies = run_strategies
        # The status of the evaluation task. The example value `Terminated` indicates that the task is manually terminated. Confirm your intent to terminate the task before passing this value.
        self.status = status
        # The tags of the evaluation task. The key is the tag name and the value is a string.
        self.tags = tags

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

        if self.description is not None:
            result['description'] = self.description

        result['evaluators'] = []
        if self.evaluators is not None:
            for k1 in self.evaluators:
                result['evaluators'].append(k1.to_map() if k1 else None)

        if self.run_strategies is not None:
            result['runStrategies'] = self.run_strategies

        if self.status is not None:
            result['status'] = self.status

        if self.tags is not None:
            result['tags'] = self.tags

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('dataFilter') is not None:
            self.data_filter = m.get('dataFilter')

        if m.get('description') is not None:
            self.description = m.get('description')

        self.evaluators = []
        if m.get('evaluators') is not None:
            for k1 in m.get('evaluators'):
                temp_model = main_models.Evaluator()
                self.evaluators.append(temp_model.from_map(k1))

        if m.get('runStrategies') is not None:
            self.run_strategies = m.get('runStrategies')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        return self

