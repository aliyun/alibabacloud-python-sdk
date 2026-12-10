# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class GetAgentFilePreviewResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetAgentFilePreviewResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code.
        self.code = code
        # The business result of previewing the text file of the agent.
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
            temp_model = main_models.GetAgentFilePreviewResponseBodyData()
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

class GetAgentFilePreviewResponseBodyData(DaraModel):
    def __init__(
        self,
        content: str = None,
        path: str = None,
        truncated: bool = None,
    ):
        # The plain text content of the previewed file.
        self.content = content
        # The path of the entry in the selected file space. Directory paths end with a forward slash (/).
        self.path = path
        # Indicates whether only a portion of the file content is returned.
        self.truncated = truncated

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.path is not None:
            result['path'] = self.path

        if self.truncated is not None:
            result['truncated'] = self.truncated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('truncated') is not None:
            self.truncated = m.get('truncated')

        return self

