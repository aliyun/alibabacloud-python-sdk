# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class CreateCompositeBizConditionResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateCompositeBizConditionResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, check this parameter together with Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The identifier of the composite business condition draft saved in this request.
        self.data = data
        # The HTTP status code of the request. The business success depends on the Success parameter and the specific operation result.
        self.http_status_code = http_status_code
        # The result message of the request. If the request fails, check this parameter together with Code and RequestId to locate the issue.
        self.message = message
        # The trace ID of the request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the request is successful. If the value is false, check Code and Message. If the value is true, read Data.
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
            temp_model = main_models.CreateCompositeBizConditionResponseBodyData()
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

class CreateCompositeBizConditionResponseBodyData(DaraModel):
    def __init__(
        self,
        biz_condition_id: int = None,
    ):
        # The ID of the composite business condition. Pass this value to BizConditionId when calling SubmitBizCondition.
        self.biz_condition_id = biz_condition_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        return self

