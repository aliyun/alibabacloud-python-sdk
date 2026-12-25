# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class ExperimentPlanData(DaraModel):
    def __init__(
        self,
        config: Dict[str, Any] = None,
        created_at: int = None,
        dataset_id: str = None,
        dataset_version: str = None,
        description: str = None,
        experiment_count: int = None,
        experiment_type: str = None,
        pipeline_name: str = None,
        plan_id: str = None,
        plan_name: str = None,
        query_sql: str = None,
        status: str = None,
        updated_at: int = None,
    ):
        # The experiment-level common configuration. The experiment record returns the configuration snapshot captured when the execution was created.
        self.config = config
        # The creation time. The value is a millisecond timestamp.
        self.created_at = created_at
        # The ID of the associated dataset.
        self.dataset_id = dataset_id
        # The dataset historical version number.
        self.dataset_version = dataset_version
        # The description.
        self.description = description
        # The number of experiment executions under the plan.
        self.experiment_count = experiment_count
        # The experiment type. Valid values: offline (offline experiment) and online (online experiment).
        self.experiment_type = experiment_type
        # The name of the associated data processing pipeline. This field is empty if no pipeline is associated. After a pipeline is associated, when an experiment execution under this plan completes and writes experiment results to the Logstore, the system filters by the traceId of the current experiment trace and calls PreviewPipeline to write the pipeline-processed trace results together.
        self.pipeline_name = pipeline_name
        # The ID of the experiment plan.
        self.plan_id = plan_id
        # The name of the experiment plan.
        self.plan_name = plan_name
        # The custom query SQL clause in dataset-partial mode.
        self.query_sql = query_sql
        # The status. Valid values: pending, running, and stopped.
        self.status = status
        # The update time. The value is a millisecond timestamp.
        self.updated_at = updated_at

    def validate(self):
        pass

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

        if self.experiment_count is not None:
            result['experimentCount'] = self.experiment_count

        if self.experiment_type is not None:
            result['experimentType'] = self.experiment_type

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.plan_id is not None:
            result['planId'] = self.plan_id

        if self.plan_name is not None:
            result['planName'] = self.plan_name

        if self.query_sql is not None:
            result['querySql'] = self.query_sql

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

        if m.get('experimentCount') is not None:
            self.experiment_count = m.get('experimentCount')

        if m.get('experimentType') is not None:
            self.experiment_type = m.get('experimentType')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('planId') is not None:
            self.plan_id = m.get('planId')

        if m.get('planName') is not None:
            self.plan_name = m.get('planName')

        if m.get('querySql') is not None:
            self.query_sql = m.get('querySql')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

