# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetCrossCloudImportPipelineRunResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetCrossCloudImportPipelineRunResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business response.
        self.data = data
        # The ID of the request.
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
            temp_model = main_models.GetCrossCloudImportPipelineRunResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetCrossCloudImportPipelineRunResponseBodyData(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
        import_pipeline_run_id: str = None,
        request_id: str = None,
        status: str = None,
    ):
        # The error code returned when the operation fails.
        self.error_code = error_code
        # The reason returned when the operation fails.
        self.error_message = error_message
        # The ID of the import pipeline run in the destination workspace.
        self.import_pipeline_run_id = import_pipeline_run_id
        # The ID of the request.
        self.request_id = request_id
        # The status of the deployment pipeline run in the destination workspace.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.import_pipeline_run_id is not None:
            result['ImportPipelineRunId'] = self.import_pipeline_run_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('ImportPipelineRunId') is not None:
            self.import_pipeline_run_id = m.get('ImportPipelineRunId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

