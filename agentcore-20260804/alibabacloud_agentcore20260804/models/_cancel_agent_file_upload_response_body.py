# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CancelAgentFileUploadResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CancelAgentFileUploadResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code.
        self.code = code
        # The business result of stopping the agent file upload.
        self.data = data
        # The HTTP status code returned by the operation.
        self.http_status_code = http_status_code
        # The description of the call result.
        self.message = message
        # The unique identifier of the request, which can be used to locate the call record.
        self.request_id = request_id
        # Indicates whether the call was successful.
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
            temp_model = main_models.CancelAgentFileUploadResponseBodyData()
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

class CancelAgentFileUploadResponseBodyData(DaraModel):
    def __init__(
        self,
        state: str = None,
        task_id: str = None,
        upload_id: str = None,
    ):
        # The state of the current file upload session.
        self.state = state
        # The ID of the asynchronous task. You can call the GetAgentFileTask operation in the same file space to query the progress and result.
        self.task_id = task_id
        # The ID of the upload session for a single file, used to submit and publish or stop the upload.
        self.upload_id = upload_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.state is not None:
            result['state'] = self.state

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.upload_id is not None:
            result['uploadId'] = self.upload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('uploadId') is not None:
            self.upload_id = m.get('uploadId')

        return self

