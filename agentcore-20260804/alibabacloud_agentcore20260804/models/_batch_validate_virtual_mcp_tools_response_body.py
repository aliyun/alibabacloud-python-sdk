# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class BatchValidateVirtualMcpToolsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.BatchValidateVirtualMcpToolsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code.
        self.code = code
        # The validation result.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.BatchValidateVirtualMcpToolsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class BatchValidateVirtualMcpToolsResponseBodyData(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        failure_code: str = None,
        failure_message: str = None,
        finished_at: str = None,
        items: List[main_models.BatchValidateVirtualMcpToolsResponseBodyDataItems] = None,
        status: str = None,
        validation_id: str = None,
    ):
        # The validation submission time in UTC ISO 8601 format.
        self.created_at = created_at
        # Returned only when the status is FAILED. Workspace.NotFound indicates that the workspace no longer exists during execution. ValidationFailed indicates a task execution exception. Source MCP read failures are returned through items.sources.reasonCode, and the corresponding task status is PARTIAL_FAILED.
        self.failure_code = failure_code
        # The secure reason description returned only when the status is FAILED. It does not contain internal exceptions, credentials, or upstream raw responses. When querying a failed task, the API itself still returns a success response. You need to read data.status and this field.
        self.failure_message = failure_message
        # The validation completion time in UTC ISO 8601 format.
        self.finished_at = finished_at
        # The itemized validation report. Tool selections are not modified.
        self.items = items
        # The validation status. Valid values: PENDING, RUNNING, COMPLETED, PARTIAL_FAILED, and FAILED.
        self.status = status
        # The validation task ID.
        self.validation_id = validation_id

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.failure_code is not None:
            result['failureCode'] = self.failure_code

        if self.failure_message is not None:
            result['failureMessage'] = self.failure_message

        if self.finished_at is not None:
            result['finishedAt'] = self.finished_at

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['status'] = self.status

        if self.validation_id is not None:
            result['validationId'] = self.validation_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('failureCode') is not None:
            self.failure_code = m.get('failureCode')

        if m.get('failureMessage') is not None:
            self.failure_message = m.get('failureMessage')

        if m.get('finishedAt') is not None:
            self.finished_at = m.get('finishedAt')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.BatchValidateVirtualMcpToolsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('validationId') is not None:
            self.validation_id = m.get('validationId')

        return self

class BatchValidateVirtualMcpToolsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        checked_revision: int = None,
        sources: List[main_models.BatchValidateVirtualMcpToolsResponseBodyDataItemsSources] = None,
        virtual_mcp_server_id: str = None,
    ):
        # The revision number checked in this validation.
        self.checked_revision = checked_revision
        # The results returned by source.
        self.sources = sources
        # The checked virtual MCP ID.
        self.virtual_mcp_server_id = virtual_mcp_server_id

    def validate(self):
        if self.sources:
            for v1 in self.sources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.checked_revision is not None:
            result['checkedRevision'] = self.checked_revision

        result['sources'] = []
        if self.sources is not None:
            for k1 in self.sources:
                result['sources'].append(k1.to_map() if k1 else None)

        if self.virtual_mcp_server_id is not None:
            result['virtualMcpServerId'] = self.virtual_mcp_server_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('checkedRevision') is not None:
            self.checked_revision = m.get('checkedRevision')

        self.sources = []
        if m.get('sources') is not None:
            for k1 in m.get('sources'):
                temp_model = main_models.BatchValidateVirtualMcpToolsResponseBodyDataItemsSources()
                self.sources.append(temp_model.from_map(k1))

        if m.get('virtualMcpServerId') is not None:
            self.virtual_mcp_server_id = m.get('virtualMcpServerId')

        return self

class BatchValidateVirtualMcpToolsResponseBodyDataItemsSources(DaraModel):
    def __init__(
        self,
        affected_virtual_mcps: List[str] = None,
        checked_at: str = None,
        mcp_server_id: str = None,
        reason_code: str = None,
        status: str = None,
        tools: List[main_models.BatchValidateVirtualMcpToolsResponseBodyDataItemsSourcesTools] = None,
    ):
        # The virtual MCP IDs that reference this source. This field is for display purposes only.
        self.affected_virtual_mcps = affected_virtual_mcps
        # The source check time in UTC ISO 8601 format.
        self.checked_at = checked_at
        # The source MCP ID.
        self.mcp_server_id = mcp_server_id
        # The reason code for an unreadable source. A read failure is not treated as a tool deletion.
        self.reason_code = reason_code
        # The source read status. Valid values: AVAILABLE and UNKNOWN.
        self.status = status
        # The validation results of the selected tools.
        self.tools = tools

    def validate(self):
        if self.tools:
            for v1 in self.tools:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.affected_virtual_mcps is not None:
            result['affectedVirtualMcps'] = self.affected_virtual_mcps

        if self.checked_at is not None:
            result['checkedAt'] = self.checked_at

        if self.mcp_server_id is not None:
            result['mcpServerId'] = self.mcp_server_id

        if self.reason_code is not None:
            result['reasonCode'] = self.reason_code

        if self.status is not None:
            result['status'] = self.status

        result['tools'] = []
        if self.tools is not None:
            for k1 in self.tools:
                result['tools'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('affectedVirtualMcps') is not None:
            self.affected_virtual_mcps = m.get('affectedVirtualMcps')

        if m.get('checkedAt') is not None:
            self.checked_at = m.get('checkedAt')

        if m.get('mcpServerId') is not None:
            self.mcp_server_id = m.get('mcpServerId')

        if m.get('reasonCode') is not None:
            self.reason_code = m.get('reasonCode')

        if m.get('status') is not None:
            self.status = m.get('status')

        self.tools = []
        if m.get('tools') is not None:
            for k1 in m.get('tools'):
                temp_model = main_models.BatchValidateVirtualMcpToolsResponseBodyDataItemsSourcesTools()
                self.tools.append(temp_model.from_map(k1))

        return self

class BatchValidateVirtualMcpToolsResponseBodyDataItemsSourcesTools(DaraModel):
    def __init__(
        self,
        current_definition: main_models.BatchValidateVirtualMcpToolsResponseBodyDataItemsSourcesToolsCurrentDefinition = None,
        current_digest: str = None,
        name: str = None,
        saved_digest: str = None,
        status: str = None,
    ):
        # The current definition. This field is not returned if the read operation fails or the tool does not exist.
        self.current_definition = current_definition
        # The digest of the current definition.
        self.current_digest = current_digest
        # The source tool name.
        self.name = name
        # The digest saved at the time of selection.
        self.saved_digest = saved_digest
        # The tool status. Valid values: UNCHANGED, CHANGED, REMOVED, and UNKNOWN.
        self.status = status

    def validate(self):
        if self.current_definition:
            self.current_definition.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_definition is not None:
            result['currentDefinition'] = self.current_definition.to_map()

        if self.current_digest is not None:
            result['currentDigest'] = self.current_digest

        if self.name is not None:
            result['name'] = self.name

        if self.saved_digest is not None:
            result['savedDigest'] = self.saved_digest

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currentDefinition') is not None:
            temp_model = main_models.BatchValidateVirtualMcpToolsResponseBodyDataItemsSourcesToolsCurrentDefinition()
            self.current_definition = temp_model.from_map(m.get('currentDefinition'))

        if m.get('currentDigest') is not None:
            self.current_digest = m.get('currentDigest')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('savedDigest') is not None:
            self.saved_digest = m.get('savedDigest')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class BatchValidateVirtualMcpToolsResponseBodyDataItemsSourcesToolsCurrentDefinition(DaraModel):
    def __init__(
        self,
        input_schema: str = None,
        output_schema: str = None,
        tool_description: str = None,
        tool_name: str = None,
    ):
        # The JSON schema for input parameters.
        self.input_schema = input_schema
        # The JSON schema for output results.
        self.output_schema = output_schema
        # The tool description.
        self.tool_description = tool_description
        # The tool name.
        self.tool_name = tool_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input_schema is not None:
            result['inputSchema'] = self.input_schema

        if self.output_schema is not None:
            result['outputSchema'] = self.output_schema

        if self.tool_description is not None:
            result['toolDescription'] = self.tool_description

        if self.tool_name is not None:
            result['toolName'] = self.tool_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('inputSchema') is not None:
            self.input_schema = m.get('inputSchema')

        if m.get('outputSchema') is not None:
            self.output_schema = m.get('outputSchema')

        if m.get('toolDescription') is not None:
            self.tool_description = m.get('toolDescription')

        if m.get('toolName') is not None:
            self.tool_name = m.get('toolName')

        return self

