# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bdrc20230808 import models as main_models
from darabonba.model import DaraModel

class ListAgentEventsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAgentEventsResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # The request ID.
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
            temp_model = main_models.ListAgentEventsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAgentEventsResponseBodyData(DaraModel):
    def __init__(
        self,
        content: List[main_models.ListAgentEventsResponseBodyDataContent] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The response content.
        self.content = content
        # The maximum number of results requested.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token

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

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.content = []
        if m.get('Content') is not None:
            for k1 in m.get('Content'):
                temp_model = main_models.ListAgentEventsResponseBodyDataContent()
                self.content.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListAgentEventsResponseBodyDataContent(DaraModel):
    def __init__(
        self,
        content: List[main_models.AgentEventContent] = None,
        content_type: str = None,
        event_id: str = None,
        file_id: str = None,
        input: str = None,
        is_error: bool = None,
        mcp_tool_use_id: str = None,
        model_request_start_id: str = None,
        name: str = None,
        original_filename: str = None,
        processed_time: int = None,
        size: int = None,
        skill_path: str = None,
        stop_reason: main_models.AgentEventStopReason = None,
        tool_use_id: str = None,
        type: str = None,
    ):
        # The message content blocks.
        self.content = content
        # The file content type. This parameter is returned only for file-related events.
        self.content_type = content_type
        # The event ID.
        self.event_id = event_id
        # The file ID. This parameter is returned only for file-related events.
        self.file_id = file_id
        # The tool calling parameters in JSON string format. This parameter is returned only for tool calling events.
        self.input = input
        # Indicates whether the tool execution failed. This parameter is returned only for tool result events.
        self.is_error = is_error
        # The MCP tool calling ID. This parameter is returned only for MCP tool calling events.
        self.mcp_tool_use_id = mcp_tool_use_id
        # The ID of the associated model_request_start event. This parameter is returned only for span.model_request_end events.
        self.model_request_start_id = model_request_start_id
        # The tool name. This parameter is returned only for tool calling events.
        self.name = name
        # The original file name. This parameter is returned only for file-related events.
        self.original_filename = original_filename
        # The time when the event was processed. The value is a UNIX timestamp in seconds.
        self.processed_time = processed_time
        # The file size in bytes. This parameter is returned only for file-related events.
        self.size = size
        # The logical path of the skill. The format is skill name or skill name/document name, such as alibabacloud-hbr-assistant/ecs_file_backup_standard_edition. This parameter is returned only for events that read skill documents.
        self.skill_path = skill_path
        # The stop reason object. Valid values of the type field: end_turn (normal end), requires_action (waiting for user input), max_tokens (maximum length reached), max_turns (maximum turns reached), cancelled (cancelled), error (execution error), retries_exhausted (retries exhausted), and budget_reached (budget limit reached).
        self.stop_reason = stop_reason
        # The tool calling ID. This parameter is returned only for tool calling events.
        self.tool_use_id = tool_use_id
        # The event type. Valid values: user.message (user message), text (agent reply), tool_use (tool calling), tool_result (tool execution result), session.status_idle (session idle), and session.status_running (session running).
        self.type = type

    def validate(self):
        if self.content:
            for v1 in self.content:
                 if v1:
                    v1.validate()
        if self.stop_reason:
            self.stop_reason.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Content'] = []
        if self.content is not None:
            for k1 in self.content:
                result['Content'].append(k1.to_map() if k1 else None)

        if self.content_type is not None:
            result['ContentType'] = self.content_type

        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.input is not None:
            result['Input'] = self.input

        if self.is_error is not None:
            result['IsError'] = self.is_error

        if self.mcp_tool_use_id is not None:
            result['McpToolUseId'] = self.mcp_tool_use_id

        if self.model_request_start_id is not None:
            result['ModelRequestStartId'] = self.model_request_start_id

        if self.name is not None:
            result['Name'] = self.name

        if self.original_filename is not None:
            result['OriginalFilename'] = self.original_filename

        if self.processed_time is not None:
            result['ProcessedTime'] = self.processed_time

        if self.size is not None:
            result['Size'] = self.size

        if self.skill_path is not None:
            result['SkillPath'] = self.skill_path

        if self.stop_reason is not None:
            result['StopReason'] = self.stop_reason.to_map()

        if self.tool_use_id is not None:
            result['ToolUseId'] = self.tool_use_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.content = []
        if m.get('Content') is not None:
            for k1 in m.get('Content'):
                temp_model = main_models.AgentEventContent()
                self.content.append(temp_model.from_map(k1))

        if m.get('ContentType') is not None:
            self.content_type = m.get('ContentType')

        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('IsError') is not None:
            self.is_error = m.get('IsError')

        if m.get('McpToolUseId') is not None:
            self.mcp_tool_use_id = m.get('McpToolUseId')

        if m.get('ModelRequestStartId') is not None:
            self.model_request_start_id = m.get('ModelRequestStartId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OriginalFilename') is not None:
            self.original_filename = m.get('OriginalFilename')

        if m.get('ProcessedTime') is not None:
            self.processed_time = m.get('ProcessedTime')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('SkillPath') is not None:
            self.skill_path = m.get('SkillPath')

        if m.get('StopReason') is not None:
            temp_model = main_models.AgentEventStopReason()
            self.stop_reason = temp_model.from_map(m.get('StopReason'))

        if m.get('ToolUseId') is not None:
            self.tool_use_id = m.get('ToolUseId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

