# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCrossCloudExportPipelineRunRequest(DaraModel):
    def __init__(
        self,
        export_pipeline_run_id: str = None,
        project_id: int = None,
    ):
        # The ID of the export run in the source workspace.
        # 
        # This parameter is required.
        self.export_pipeline_run_id = export_pipeline_run_id
        # The ID of the source workspace.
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
        if self.export_pipeline_run_id is not None:
            result['ExportPipelineRunId'] = self.export_pipeline_run_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExportPipelineRunId') is not None:
            self.export_pipeline_run_id = m.get('ExportPipelineRunId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

