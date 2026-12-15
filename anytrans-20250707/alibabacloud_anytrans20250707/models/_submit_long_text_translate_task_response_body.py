# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_anytrans20250707 import models as main_models
from darabonba.model import DaraModel

class SubmitLongTextTranslateTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.SubmitLongTextTranslateTaskResponseBodyData = None,
        http_status_code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The response status code.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The response message.
        self.message = message
        # The request ID used to trace the API call chain.
        self.request_id = request_id
        # Indicates whether the API call was successful.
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
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.SubmitLongTextTranslateTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class SubmitLongTextTranslateTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        status: str = None,
        task_id: str = None,
        tracking_data: str = None,
    ):
        # The translation status.
        self.status = status
        # The ID of the long-text translation task.
        self.task_id = task_id
        # The user-defined pass-through data. The translation service does not process this data and returns it as is for scenarios such as instrumentation.
        self.tracking_data = tracking_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['status'] = self.status

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.tracking_data is not None:
            result['trackingData'] = self.tracking_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('trackingData') is not None:
            self.tracking_data = m.get('trackingData')

        return self

