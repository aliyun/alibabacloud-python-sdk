# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_starops20260428 import models as main_models
from darabonba.model import DaraModel

class FetchSatelliteExtensionToolsResponseBody(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
        machine_id: str = None,
        mcp: main_models.FetchSatelliteExtensionToolsResponseBodyMcp = None,
        request_id: str = None,
        skipped_tools: List[main_models.FetchSatelliteExtensionToolsResponseBodySkippedTools] = None,
        stage: str = None,
        status: str = None,
        tools: List[main_models.FetchSatelliteExtensionToolsResponseBodyTools] = None,
    ):
        # The error code. Examples: STARTUP_TIMEOUT (retrieval timed out), FETCH_BUSY (too many ongoing retrievals on the machine). If the retrieval is successful, an empty string is returned.
        self.error_code = error_code
        # The error message. It is an English technical message of up to 2 KiB in size, in which credentials are replaced with ***. Callers must not parse its content. If the retrieval is successful, an empty string is returned.
        self.error_message = error_message
        # The ID of the machine that performs the retrieval.
        self.machine_id = machine_id
        # The connection information of the MCP server, which is for display purposes only.
        self.mcp = mcp
        # The request ID.
        self.request_id = request_id
        # The tools that are not provided.
        self.skipped_tools = skipped_tools
        # The stage where the failure occurred. Valid values: CONFIG, START, INITIALIZE, LIST_TOOLS. If the retrieval is successful, an empty string is returned.
        self.stage = stage
        # The retrieval result. Valid values: READY (retrieval succeeded), ERROR (retrieval failed), UNSUPPORTED_TYPE (the machine does not support the extension type). Failures on the MCP server side, such as connection or authentication failures, are returned in this field while the HTTP status code remains 200.
        self.status = status
        # The retrieved tool catalog. If the retrieval fails, an empty array is returned.
        self.tools = tools

    def validate(self):
        if self.mcp:
            self.mcp.validate()
        if self.skipped_tools:
            for v1 in self.skipped_tools:
                 if v1:
                    v1.validate()
        if self.tools:
            for v1 in self.tools:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.machine_id is not None:
            result['machineId'] = self.machine_id

        if self.mcp is not None:
            result['mcp'] = self.mcp.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['skippedTools'] = []
        if self.skipped_tools is not None:
            for k1 in self.skipped_tools:
                result['skippedTools'].append(k1.to_map() if k1 else None)

        if self.stage is not None:
            result['stage'] = self.stage

        if self.status is not None:
            result['status'] = self.status

        result['tools'] = []
        if self.tools is not None:
            for k1 in self.tools:
                result['tools'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('machineId') is not None:
            self.machine_id = m.get('machineId')

        if m.get('mcp') is not None:
            temp_model = main_models.FetchSatelliteExtensionToolsResponseBodyMcp()
            self.mcp = temp_model.from_map(m.get('mcp'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.skipped_tools = []
        if m.get('skippedTools') is not None:
            for k1 in m.get('skippedTools'):
                temp_model = main_models.FetchSatelliteExtensionToolsResponseBodySkippedTools()
                self.skipped_tools.append(temp_model.from_map(k1))

        if m.get('stage') is not None:
            self.stage = m.get('stage')

        if m.get('status') is not None:
            self.status = m.get('status')

        self.tools = []
        if m.get('tools') is not None:
            for k1 in m.get('tools'):
                temp_model = main_models.FetchSatelliteExtensionToolsResponseBodyTools()
                self.tools.append(temp_model.from_map(k1))

        return self

class FetchSatelliteExtensionToolsResponseBodyTools(DaraModel):
    def __init__(
        self,
        name: str = None,
        tool_json: str = None,
    ):
        # The name of the tool.
        self.name = name
        # The tool definition in the JSON text format of the MCP Tool object. Original numbers must be preserved during parsing.
        self.tool_json = tool_json

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.tool_json is not None:
            result['toolJson'] = self.tool_json

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('toolJson') is not None:
            self.tool_json = m.get('toolJson')

        return self

class FetchSatelliteExtensionToolsResponseBodySkippedTools(DaraModel):
    def __init__(
        self,
        name: str = None,
        reason: str = None,
    ):
        # The name of the tool.
        self.name = name
        # The reason why the tool is not provided. Valid values: TASK_REQUIRED, INVALID_X_MCP_HEADER, DUPLICATE_NAME, INVALID_NAME, TOO_LARGE.
        self.reason = reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.reason is not None:
            result['reason'] = self.reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        return self

class FetchSatelliteExtensionToolsResponseBodyMcp(DaraModel):
    def __init__(
        self,
        protocol_version: str = None,
        server_info: main_models.FetchSatelliteExtensionToolsResponseBodyMcpServerInfo = None,
        transport: str = None,
    ):
        # The MCP protocol version actually used.
        self.protocol_version = protocol_version
        # The service information self-reported by the MCP server.
        self.server_info = server_info
        # The transport method actually used. Valid values: streamable-http, sse.
        self.transport = transport

    def validate(self):
        if self.server_info:
            self.server_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.protocol_version is not None:
            result['protocolVersion'] = self.protocol_version

        if self.server_info is not None:
            result['serverInfo'] = self.server_info.to_map()

        if self.transport is not None:
            result['transport'] = self.transport

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('protocolVersion') is not None:
            self.protocol_version = m.get('protocolVersion')

        if m.get('serverInfo') is not None:
            temp_model = main_models.FetchSatelliteExtensionToolsResponseBodyMcpServerInfo()
            self.server_info = temp_model.from_map(m.get('serverInfo'))

        if m.get('transport') is not None:
            self.transport = m.get('transport')

        return self

class FetchSatelliteExtensionToolsResponseBodyMcpServerInfo(DaraModel):
    def __init__(
        self,
        name: str = None,
        version: str = None,
    ):
        # The name of the MCP server.
        self.name = name
        # The version of the MCP server.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

