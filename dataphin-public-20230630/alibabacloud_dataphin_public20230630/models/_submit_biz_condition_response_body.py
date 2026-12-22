# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class SubmitBizConditionResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.SubmitBizConditionResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, check the Message parameter to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The acceptance result. Save the SubmissionId and call the GetModelAsyncResult operation to query the final status.
        self.data = data
        # The HTTP status code of the request. The success of the business operation is determined by the Success parameter and the specific operation result.
        self.http_status_code = http_status_code
        # The description of the request result. For asynchronous operations, refer to the Items[].ErrorMessage field returned by the GetModelAsyncResult operation for the failure cause of each object.
        self.message = message
        # The tracking ID of the request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the request is successful. If the value is false, check the Code and Message parameters. After an asynchronous operation is accepted, you must query the final status.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.SubmitBizConditionResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class SubmitBizConditionResponseBodyData(DaraModel):
    def __init__(
        self,
        submission_id: str = None,
    ):
        # The asynchronous query credential for this operation. Keep the S_ or T_ prefix and the subsequent characters intact, and pass it to the GetModelAsyncResult operation along with the original ProjectId, tenant ID, and operator ID.
        self.submission_id = submission_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.submission_id is not None:
            result['SubmissionId'] = self.submission_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SubmissionId') is not None:
            self.submission_id = m.get('SubmissionId')

        return self

