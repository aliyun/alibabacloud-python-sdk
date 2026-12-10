# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetThreadDataResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.GetThreadDataResponseBodyData] = None,
        digital_employee_name: str = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        thread_id: str = None,
    ):
        # The message data.
        self.data = data
        # The name of the digital employee.
        self.digital_employee_name = digital_employee_name
        # The maximum number of results.
        self.max_results = max_results
        # The pagination cursor.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The thread ID.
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

        if self.digital_employee_name is not None:
            result['digitalEmployeeName'] = self.digital_employee_name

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

        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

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
        # The list of messages in the session.
        self.messages = messages
        # The request ID of the current message request.
        # The first request ID in the root data.
        self.request_id = request_id
        # The trace ID of the current message request.
        # The first trace ID in the root data.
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
        # The list of invoked agents.
        self.agents = agents
        # The artifact output information.
        self.artifacts = artifacts
        # The current execution ID.
        self.call_id = call_id
        # The content information.
        self.contents = contents
        # The message details.
        self.detail = detail
        # The list of events.
        self.events = events
        # The execution ID of the parent level.
        self.parent_call_id = parent_call_id
        # The role of the message initiator.
        self.role = role
        # The sequence number of the message.
        self.seq = seq
        # The timestamp in nanoseconds.
        self.timestamp = timestamp
        # The list of tools used.
        self.tools = tools
        # The specific type of the message.
        self.type = type
        # The version number of the message data.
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

