# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class CreateChatResponseBody(DaraModel):
    def __init__(
        self,
        messages: List[main_models.CreateChatResponseBodyMessages] = None,
        trace_id: str = None,
    ):
        # The list of messages pushed in the current event. Typically, it contains only one newly added message.
        self.messages = messages
        # The Tracing Analysis ID of the current session, which is used to locate the current invoke during troubleshooting.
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
        # The list of sub-agent calls initiated in the current message. This field may appear only when the role is assistant.
        self.agents = agents
        # The list of artifacts (files) produced by the current message. This field may appear only when the role is assistant.
        self.artifacts = artifacts
        # The call ID of the current execution. A message with this value as the parentCallId is its subordinate message, which can be used to restore the execution hierarchy of the agent.
        self.call_id = call_id
        # The list of contents of the current message.
        self.contents = contents
        # The supplementary description of the current message, such as the description of the action currently being executed.
        self.detail = detail
        # The list of events carried in the current message, which are used to express changes in the session state. Common types include: thinking (thinking in progress), interactive (requires you to supplement input or confirm), task_finished (the current node is completed, and the payload contains success and statistics information), stream_done (the current streaming output is completed), error (an execute fault occurs), and thread_title_updated (the session title is updated).
        self.events = events
        # The ID of the parent call, which is used to restore the execution hierarchy. An empty string indicates the root node of the current session.
        self.parent_call_id = parent_call_id
        # The producer of the message. Valid values: assistant (the reply or action of the agent), tool (the tool execution result), user (the user input), and system (the system message).
        self.role = role
        # The message sequence number, which increments within the same session and can be used to sort messages at the same level. We recommend that you also refer to the timestamp instead of strictly relying on this value.
        self.seq = seq
        # The message generation time, which is a UNIX timestamp in string format.
        self.timestamp = timestamp
        # The list of tool calling invokes initiated by the agent in the current message. This field may appear only when the role is assistant.
        self.tools = tools
        # The message type. This field may be absent for regular reply messages. It appears when the entire message is used to express a state, such as done indicating the end of the session and error indicating an error message.
        self.type = type
        # The message structure version number. The current version is v0.1.0.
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

