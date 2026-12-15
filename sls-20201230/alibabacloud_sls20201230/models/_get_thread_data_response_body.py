# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class GetThreadDataResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.GetThreadDataResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        thread_id: str = None,
    ):
        # The thread data returned in the current response. The data is paginated and sorted in chronological order of the conversation turns.
        self.data = data
        # The actual number of items per page that takes effect for the current request.
        self.max_results = max_results
        # The cursor for the next page. If this field is not returned, it indicates that the last page is reached. Pass this value as nextToken in the request to retrieve the next page.
        self.next_token = next_token
        # The ID of the current request. This ID is used to locate the call during troubleshooting.
        self.request_id = request_id
        # The session ID of the current query. The value is the same as the threadId passed in the request path.
        self.thread_id = thread_id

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
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.GetThreadDataResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        return self

class GetThreadDataResponseBodyData(DaraModel):
    def __init__(
        self,
        messages: List[main_models.GetThreadDataResponseBodyDataMessages] = None,
        request_id: str = None,
        trace_id: str = None,
    ):
        # The list of messages generated in the current turn, including user inputs, agent replies, tool invocations, and status events.
        self.messages = messages
        # The request ID that generated the current conversation turn. This ID can be used to associate the turn with the CreateChat call that initiated it.
        self.request_id = request_id
        # The Tracing Analysis ID of the current conversation turn. This ID is used to locate the invoke during troubleshooting.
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
                temp_model = main_models.GetThreadDataResponseBodyDataMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('traceId') is not None:
            self.trace_id = m.get('traceId')

        return self

class GetThreadDataResponseBodyDataMessages(DaraModel):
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
        # The list of sub-agent calls initiated in the current message. This field may appear only when role is assistant.
        self.agents = agents
        # The list of artifacts (files) produced by the current message. This field may appear only when role is assistant.
        self.artifacts = artifacts
        # The call ID of the current execution. Messages that use this value as parentCallId are its child messages. This field can be used to reconstruct the execution hierarchy of the agent.
        self.call_id = call_id
        # The list of contents in the current message.
        self.contents = contents
        # The supplementary description of the current message, such as the description of the action currently being executed.
        self.detail = detail
        # The list of events carried in the current message, which indicates changes in the session status. Common type values: thinking (the agent is thinking), interactive (additional input or confirmation is required from you), task_finished (the current node is completed, and the payload contains success status and statistics information), stream_done (the current streaming output is completed), error (an execute error occurred), and thread_title_updated (the session title is updated).
        self.events = events
        # The ID of the parent call, which is used to reconstruct the execution hierarchy. An empty string indicates the root node of the current thread.
        self.parent_call_id = parent_call_id
        # The sender of the message. Valid values: assistant (a reply or action from the agent), tool (the result of a tool execution), user (user input), and system (a system message).
        self.role = role
        # The sequence number of the message. This number increments within the same thread and can be used to sort messages at the same level. We recommend that you also refer to timestamp and do not rely solely on this value.
        self.seq = seq
        # The time when the message was generated. The value is a UNIX timestamp in string format.
        self.timestamp = timestamp
        # The list of tool invocations initiated by the agent in the current message. This field may appear only when role is assistant.
        self.tools = tools
        # The message type. Regular reply messages may not have this field. This field appears when the entire message is used to express a status. For example, done indicates that the thread is ended, and error indicates an error message.
        self.type = type
        # The version number of the message structure. Current value: v0.1.0.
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

