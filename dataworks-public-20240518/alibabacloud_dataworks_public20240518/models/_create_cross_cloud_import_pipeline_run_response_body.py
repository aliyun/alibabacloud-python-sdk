# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class CreateCrossCloudImportPipelineRunResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.CreateCrossCloudImportPipelineRunResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business response.
        self.data = data
        # The request ID.
        self.request_id = request_id
        # Indicates whether the API request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.CreateCrossCloudImportPipelineRunResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class CreateCrossCloudImportPipelineRunResponseBodyData(DaraModel):
    def __init__(
        self,
        import_pipeline_run_id: str = None,
        request_id: str = None,
    ):
        # The ID of the import pipeline run in the destination workspace.
        self.import_pipeline_run_id = import_pipeline_run_id
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.import_pipeline_run_id is not None:
            result['ImportPipelineRunId'] = self.import_pipeline_run_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImportPipelineRunId') is not None:
            self.import_pipeline_run_id = m.get('ImportPipelineRunId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

