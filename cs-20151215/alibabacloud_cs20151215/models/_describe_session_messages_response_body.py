# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cs20151215 import models as main_models
from darabonba.model import DaraModel

class DescribeSessionMessagesResponseBody(DaraModel):
    def __init__(
        self,
        messages: List[main_models.DescribeSessionMessagesResponseBodyMessages] = None,
        next_token: str = None,
        session_id: str = None,
    ):
        # The list of messages. An empty array is returned if no visible messages exist.
        self.messages = messages
        # The pagination token used to query earlier messages. If this field is empty or not returned, no earlier messages exist.
        self.next_token = next_token
        # The session ID, which is the same as the SessionID in the request.
        self.session_id = session_id

    def validate(self):
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['messages'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['next_token'] = self.next_token

        if self.session_id is not None:
            result['session_id'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.DescribeSessionMessagesResponseBodyMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('next_token') is not None:
            self.next_token = m.get('next_token')

        if m.get('session_id') is not None:
            self.session_id = m.get('session_id')

        return self

class DescribeSessionMessagesResponseBodyMessages(DaraModel):
    def __init__(
        self,
        arguments: str = None,
        content: str = None,
        id: str = None,
        reasoning_content: str = None,
        tool_name: str = None,
        type: str = None,
    ):
        # The tool calling parameters, returned as a string. This field may be empty if no tool is invoked or the parameters are invisible.
        self.arguments = arguments
        # The message body. The content of a tool message may be truncated or hidden.
        self.content = content
        # The message ID.
        self.id = id
        # The reasoning content in the assistant message. This field is empty if no reasoning content is provided.
        self.reasoning_content = reasoning_content
        # The tool name. This field may be empty for non-tool messages.
        self.tool_name = tool_name
        # The type of the historical message. A value of human indicates a user message, ai indicates an assistant message, and tool indicates a tool message. The values of this field differ from those of the role field in the messages parameter of the InvokeAgent request.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.arguments is not None:
            result['arguments'] = self.arguments

        if self.content is not None:
            result['content'] = self.content

        if self.id is not None:
            result['id'] = self.id

        if self.reasoning_content is not None:
            result['reasoning_content'] = self.reasoning_content

        if self.tool_name is not None:
            result['tool_name'] = self.tool_name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('arguments') is not None:
            self.arguments = m.get('arguments')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('reasoning_content') is not None:
            self.reasoning_content = m.get('reasoning_content')

        if m.get('tool_name') is not None:
            self.tool_name = m.get('tool_name')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

