# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCrossCloudImportPipelineRunRequest(DaraModel):
    def __init__(
        self,
        import_pipeline_run_id: str = None,
        project_id: int = None,
    ):
        # The ID of the import pipeline run in the destination workspace.
        # 
        # This parameter is required.
        self.import_pipeline_run_id = import_pipeline_run_id
        # The ID of the destination workspace.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.import_pipeline_run_id is not None:
            result['ImportPipelineRunId'] = self.import_pipeline_run_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImportPipelineRunId') is not None:
            self.import_pipeline_run_id = m.get('ImportPipelineRunId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

