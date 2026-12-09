# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitAgentToolResultRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        custom_tool_use_id: str = None,
        is_error: bool = None,
    ):
        # The text of the tool result, which is the user\"s response to the follow-up question. Maximum length: 8,000 characters.
        # 
        # This parameter is required.
        self.content = content
        # The event ID of the associated custom tool calling invoke (the event ID of agent.custom_tool_use).
        # 
        # This parameter is required.
        self.custom_tool_use_id = custom_tool_use_id
        # Specifies whether the tool execution encountered an error. Default value: false.
        self.is_error = is_error

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.custom_tool_use_id is not None:
            result['CustomToolUseId'] = self.custom_tool_use_id

        if self.is_error is not None:
            result['IsError'] = self.is_error

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('CustomToolUseId') is not None:
            self.custom_tool_use_id = m.get('CustomToolUseId')

        if m.get('IsError') is not None:
            self.is_error = m.get('IsError')

        return self

