# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bdrc20230808 import models as main_models
from darabonba.model import DaraModel

class SubmitAgentToolResultResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.SubmitAgentToolResultResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # The unique ID of the request.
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.SubmitAgentToolResultResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SubmitAgentToolResultResponseBodyData(DaraModel):
    def __init__(
        self,
        content: List[main_models.SubmitAgentToolResultResponseBodyDataContent] = None,
        custom_tool_use_id: str = None,
        event_id: str = None,
        is_error: bool = None,
        model_request_start_id: str = None,
        processed_time: int = None,
        session_id: str = None,
        type: str = None,
    ):
        # The list of message content blocks.
        self.content = content
        # The event ID of the associated custom tool calling invoke.
        self.custom_tool_use_id = custom_tool_use_id
        # The event ID.
        self.event_id = event_id
        # Indicates whether an execution error occurred.
        self.is_error = is_error
        # The event ID of the associated model_request_start event.
        self.model_request_start_id = model_request_start_id
        # The time when the event processing was completed, in epoch seconds.
        self.processed_time = processed_time
        # The session ID.
        self.session_id = session_id
        # The event type.
        self.type = type

    def validate(self):
        if self.content:
            for v1 in self.content:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Content'] = []
        if self.content is not None:
            for k1 in self.content:
                result['Content'].append(k1.to_map() if k1 else None)

        if self.custom_tool_use_id is not None:
            result['CustomToolUseId'] = self.custom_tool_use_id

        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.is_error is not None:
            result['IsError'] = self.is_error

        if self.model_request_start_id is not None:
            result['ModelRequestStartId'] = self.model_request_start_id

        if self.processed_time is not None:
            result['ProcessedTime'] = self.processed_time

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.content = []
        if m.get('Content') is not None:
            for k1 in m.get('Content'):
                temp_model = main_models.SubmitAgentToolResultResponseBodyDataContent()
                self.content.append(temp_model.from_map(k1))

        if m.get('CustomToolUseId') is not None:
            self.custom_tool_use_id = m.get('CustomToolUseId')

        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('IsError') is not None:
            self.is_error = m.get('IsError')

        if m.get('ModelRequestStartId') is not None:
            self.model_request_start_id = m.get('ModelRequestStartId')

        if m.get('ProcessedTime') is not None:
            self.processed_time = m.get('ProcessedTime')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class SubmitAgentToolResultResponseBodyDataContent(DaraModel):
    def __init__(
        self,
        text: str = None,
        type: str = None,
    ):
        # The text content.
        self.text = text
        # The content block type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.text is not None:
            result['Text'] = self.text

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

