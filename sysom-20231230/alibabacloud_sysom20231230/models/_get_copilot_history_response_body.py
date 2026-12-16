# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sysom20231230 import models as main_models
from darabonba.model import DaraModel

class GetCopilotHistoryResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.GetCopilotHistoryResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
    ):
        # The error code.
        self.code = code
        # The list of chat records. The length of the list is equal to the requested number. If the actual number of chat records is less than the requested number, the list contains only the actual chat records. Format: [{"user":"","content":"","question":"","time":""},{...}].
        self.data = data
        # The error message. If code is Success, this field is empty. Otherwise, this field contains the error message of the request.
        self.message = message
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.GetCopilotHistoryResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetCopilotHistoryResponseBodyData(DaraModel):
    def __init__(
        self,
        content: str = None,
        time: str = None,
        user: str = None,
    ):
        # The text content of the chat.
        self.content = content
        # The time of the chat record. The value is a string.
        self.time = time
        # The sender of the message. Valid values: user (the user) and copilot (the chatbot).
        self.user = user

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.time is not None:
            result['time'] = self.time

        if self.user is not None:
            result['user'] = self.user

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('time') is not None:
            self.time = m.get('time')

        if m.get('user') is not None:
            self.user = m.get('user')

        return self

