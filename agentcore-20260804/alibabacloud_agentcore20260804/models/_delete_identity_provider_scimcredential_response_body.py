# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteIdentityProviderSCIMCredentialResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code. If the request fails, troubleshoot the issue based on the HTTP status code and the message.
        self.code = code
        # The HTTP status code of the request. This code indicates the processing status of the current request and does not represent the final result of the background task.
        self.http_status_code = http_status_code
        # The message indicating request acceptance or an error. For asynchronous tasks, check the task result by calling the corresponding query operation.
        self.message = message
        # The request ID. You can use this ID to troubleshoot issues. Keep the ID for future reference if the request fails.
        self.request_id = request_id
        # Indicates whether the request was successful. A value of true indicates that the request was processed successfully. For asynchronous write operations, you must continue to query the task result.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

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

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

