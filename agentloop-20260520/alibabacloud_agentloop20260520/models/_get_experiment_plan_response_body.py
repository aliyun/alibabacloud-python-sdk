# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class GetExperimentPlanResponseBody(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        created_at: int = None,
        dataset_id: str = None,
        dataset_version: str = None,
        description: str = None,
        evaluators: List[main_models.Evaluator] = None,
        experiment_type: str = None,
        experiments: List[main_models.ExperimentConfig] = None,
        input: Dict[str, Any] = None,
        pipeline_name: str = None,
        plan_id: str = None,
        plan_name: str = None,
        query_sql: str = None,
        request_id: str = None,
        selected_item_ids: List[str] = None,
        status: str = None,
        updated_at: int = None,
    ):
        # The experiment-level common configuration. The evaluation.scoringCount field indicates the number of evaluations per data item.
        self.config = config
        # The creation time. The value is a UNIX timestamp in milliseconds.
        self.created_at = created_at
        # The ID of the associated dataset.
        self.dataset_id = dataset_id
        # The historical version number of the dataset.
        self.dataset_version = dataset_version
        # The description.
        self.description = description
        # The list of evaluators.
        self.evaluators = evaluators
        # The type of the experiment.
        self.experiment_type = experiment_type
        # The list of experiment configurations.
        self.experiments = experiments
        # Optional.
        self.input = input
        # The name of the associated data processing pipeline. This parameter is empty if no pipeline is associated.
        self.pipeline_name = pipeline_name
        # The ID of the experiment plan.
        self.plan_id = plan_id
        # The name of the experiment plan.
        self.plan_name = plan_name
        # The custom query SQL clause in partial dataset mode.
        self.query_sql = query_sql
        # The request ID.
        self.request_id = request_id
        # The list of selected data item IDs in partial dataset mode.
        self.selected_item_ids = selected_item_ids
        # The status of the plan.
        self.status = status
        # The update time. The value is a UNIX timestamp in milliseconds.
        self.updated_at = updated_at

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

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id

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

        if self.plan_id is not None:
            result['planId'] = self.plan_id

        if self.plan_name is not None:
            result['planName'] = self.plan_name

        if self.query_sql is not None:
            result['querySql'] = self.query_sql

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.selected_item_ids is not None:
            result['selectedItemIds'] = self.selected_item_ids

        if self.status is not None:
            result['status'] = self.status

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')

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

        if m.get('planId') is not None:
            self.plan_id = m.get('planId')

        if m.get('planName') is not None:
            self.plan_name = m.get('planName')

        if m.get('querySql') is not None:
            self.query_sql = m.get('querySql')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('selectedItemIds') is not None:
            self.selected_item_ids = m.get('selectedItemIds')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

