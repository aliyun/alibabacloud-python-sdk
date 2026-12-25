# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class UpdateExperimentPlanRequest(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        dataset_id: str = None,
        dataset_project: str = None,
        dataset_version: str = None,
        description: str = None,
        evaluators: List[main_models.Evaluator] = None,
        experiment_type: str = None,
        experiments: List[main_models.ExperimentConfig] = None,
        input: Dict[str, Any] = None,
        pipeline_name: str = None,
        plan_name: str = None,
        query_sql: str = None,
        selected_item_ids: List[str] = None,
    ):
        # The experiment-level common configuration. evaluation.scoringCount specifies the number of evaluations per data entry. Valid values: 1, 3, and 5. Default value: 1. If config is omitted during an update, the original value is retained. If an empty object is passed, the default settings are restored.
        self.config = config
        # The ID of the associated dataset.
        self.dataset_id = dataset_id
        # Optional.
        self.dataset_project = dataset_project
        # Optional. If omitted, the original value is retained. If an empty string or an explicit null is specified, the system reverts to the current real-time data.
        self.dataset_version = dataset_version
        # The description.
        self.description = description
        # The list of evaluators. If omitted, the list is not modified. If an empty array is passed, the list is cleared.
        self.evaluators = evaluators
        # The type of the experiment.
        self.experiment_type = experiment_type
        # The list of experiment configurations. When passed, the entire list is replaced. The number of items must be 1 to 5.
        self.experiments = experiments
        # Optional.
        self.input = input
        # The name of the associated data processing pipeline. This parameter is optional. If it is not passed, the pipeline is not updated. If an empty character string is passed, the pipeline is dissociated. After association, when an experiment under this plan executes and completes writing experiment results to the Logstore, it filters by the traceId of the current experiment trace and invokes PreviewPipeline to write the results processed by the pipeline together.
        self.pipeline_name = pipeline_name
        # The name of the experiment plan.
        self.plan_name = plan_name
        # The custom query SQL clause in partial dataset mode.
        self.query_sql = query_sql
        # The list of selected data item IDs in partial dataset mode. If an empty array is passed, the list is cleared.
        self.selected_item_ids = selected_item_ids

    def validate(self):
        if self.evaluators:
            for v1 in self.evaluators:
                 if v1:
                    v1.validate()
        if self.experiments:
            for v1 in self.experiments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config

        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id

        if self.dataset_project is not None:
            result['datasetProject'] = self.dataset_project

        if self.dataset_version is not None:
            result['datasetVersion'] = self.dataset_version

        if self.description is not None:
            result['description'] = self.description

        result['evaluators'] = []
        if self.evaluators is not None:
            for k1 in self.evaluators:
                result['evaluators'].append(k1.to_map() if k1 else None)

        if self.experiment_type is not None:
            result['experimentType'] = self.experiment_type

        result['experiments'] = []
        if self.experiments is not None:
            for k1 in self.experiments:
                result['experiments'].append(k1.to_map() if k1 else None)

        if self.input is not None:
            result['input'] = self.input

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.plan_name is not None:
            result['planName'] = self.plan_name

        if self.query_sql is not None:
            result['querySql'] = self.query_sql

        if self.selected_item_ids is not None:
            result['selectedItemIds'] = self.selected_item_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')

        if m.get('datasetProject') is not None:
            self.dataset_project = m.get('datasetProject')

        if m.get('datasetVersion') is not None:
            self.dataset_version = m.get('datasetVersion')

        if m.get('description') is not None:
            self.description = m.get('description')

        self.evaluators = []
        if m.get('evaluators') is not None:
            for k1 in m.get('evaluators'):
                temp_model = main_models.Evaluator()
                self.evaluators.append(temp_model.from_map(k1))

        if m.get('experimentType') is not None:
            self.experiment_type = m.get('experimentType')

        self.experiments = []
        if m.get('experiments') is not None:
            for k1 in m.get('experiments'):
                temp_model = main_models.ExperimentConfig()
                self.experiments.append(temp_model.from_map(k1))

        if m.get('input') is not None:
            self.input = m.get('input')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('planName') is not None:
            self.plan_name = m.get('planName')

        if m.get('querySql') is not None:
            self.query_sql = m.get('querySql')

        if m.get('selectedItemIds') is not None:
            self.selected_item_ids = m.get('selectedItemIds')

        return self

