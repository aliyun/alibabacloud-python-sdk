# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class CreateChatResponseBody(DaraModel):
    def __init__(
        self,
        messages: List[main_models.CreateChatResponseBodyMessages] = None,
        request_id: str = None,
        trace_id: str = None,
    ):
        # The messages contained in the current event. It may contain only partial text, so you must continue to read subsequent events.
        self.messages = messages
        # The ID of the current request.
        self.request_id = request_id
        # The trace ID of the conversation.
        self.trace_id = trace_id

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

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.trace_id is not None:
            result['traceId'] = self.trace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.CreateChatResponseBodyMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')

        return self

class CreateChatResponseBodyMessages(DaraModel):
    def __init__(
        self,
        agents: List[Dict[str, Any]] = None,
        artifacts: List[Dict[str, Any]] = None,
        call_id: str = None,
        contents: List[Dict[str, Any]] = None,
        detail: str = None,
        events: List[Dict[str, Any]] = None,
        parent_call_id: str = None,
        role: str = None,
        seq: int = None,
        timestamp: str = None,
        tools: List[Dict[str, Any]] = None,
        type: str = None,
        version: str = None,
    ):
        # The list of agents involved in the processing.
        self.agents = agents
        # The list of generated artifacts.
        self.artifacts = artifacts
        # The ID of the current call.
        self.call_id = call_id
        # The list of message contents. Read the value field in the fragment where type is text to obtain the text.
        self.contents = contents
        # The supplementary description of the message, which may not be returned.
        self.detail = detail
        # The list of events carried in the message.
        self.events = events
        # The ID of the parent call.
        self.parent_call_id = parent_call_id
        # The role of the message sender.
        self.role = role
        # The legacy message sequence number, which may not be returned. Process messages in the order they arrive.
        self.seq = seq
        # The message timestamp, represented as a string in nanoseconds.
        self.timestamp = timestamp
        # The list of tools involved in the current message.
        self.tools = tools
        # The message type, which may not be returned. Determine the content type based on the type field in contents.
        self.type = type
        # The protocol version of the message.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agents is not None:
            result['agents'] = self.agents

        if self.artifacts is not None:
            result['artifacts'] = self.artifacts

        if self.call_id is not None:
            result['callId'] = self.call_id

        if self.contents is not None:
            result['contents'] = self.contents

        if self.detail is not None:
            result['detail'] = self.detail

        if self.events is not None:
            result['events'] = self.events

        if self.parent_call_id is not None:
            result['parentCallId'] = self.parent_call_id

        if self.role is not None:
            result['role'] = self.role

        if self.seq is not None:
            result['seq'] = self.seq

        if self.timestamp is not None:
            result['timestamp'] = self.timestamp

        if self.tools is not None:
            result['tools'] = self.tools

        if self.type is not None:
            result['type'] = self.type

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agents') is not None:
            self.agents = m.get('agents')

        if m.get('artifacts') is not None:
            self.artifacts = m.get('artifacts')

        if m.get('callId') is not None:
            self.call_id = m.get('callId')

        if m.get('contents') is not None:
            self.contents = m.get('contents')

        if m.get('detail') is not None:
            self.detail = m.get('detail')

        if m.get('events') is not None:
            self.events = m.get('events')

        if m.get('parentCallId') is not None:
            self.parent_call_id = m.get('parentCallId')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('seq') is not None:
            self.seq = m.get('seq')

        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')

        if m.get('tools') is not None:
            self.tools = m.get('tools')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

