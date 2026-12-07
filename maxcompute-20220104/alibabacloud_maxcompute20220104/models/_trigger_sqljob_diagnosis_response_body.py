# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class TriggerSQLJobDiagnosisResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TriggerSQLJobDiagnosisResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The information about the real-time diagnostic task.
        self.data = data
        # The error code. This parameter is empty if the request is successful.
        self.error_code = error_code
        # The error message. This parameter is empty if the request is successful.
        self.error_msg = error_msg
        # The status code in the response body. This parameter is empty if the request is successful.
        self.http_code = http_code
        # The unique ID of the request, which can be used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.TriggerSQLJobDiagnosisResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class TriggerSQLJobDiagnosisResponseBodyData(DaraModel):
    def __init__(
        self,
        job_insight_id: str = None,
    ):
        # The ID of the real-time diagnostic task. You can use this ID to call GetSQLJobDiagnosis to query the results.
        self.job_insight_id = job_insight_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_insight_id is not None:
            result['jobInsightId'] = self.job_insight_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('jobInsightId') is not None:
            self.job_insight_id = m.get('jobInsightId')

        return self

