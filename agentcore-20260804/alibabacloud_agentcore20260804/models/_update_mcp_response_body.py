# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateMcpResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateMcpResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code.
        self.code = code
        # For the VIRTUAL type, the update status, revision number, and publish task ID are returned. For a standard MCP, the original empty data response is retained.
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
            temp_model = main_models.UpdateMcpResponseBodyData()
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

class UpdateMcpResponseBodyData(DaraModel):
    def __init__(
        self,
        applied_revision: int = None,
        mcp_server_id: str = None,
        operation_task_id: str = None,
        revision: int = None,
        status: str = None,
    ):
        # The currently applied revision number of the virtual MCP.
        self.applied_revision = applied_revision
        # The ID of the MCP service updated in this request.
        self.mcp_server_id = mcp_server_id
        # The ID of the most recent publish task for the virtual MCP.
        self.operation_task_id = operation_task_id
        # The target revision number of the virtual MCP.
        self.revision = revision
        # The resource status after the update is accepted. The UPDATING status does not indicate that the update has taken effect.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.applied_revision is not None:
            result['appliedRevision'] = self.applied_revision

        if self.mcp_server_id is not None:
            result['mcpServerId'] = self.mcp_server_id

        if self.operation_task_id is not None:
            result['operationTaskId'] = self.operation_task_id

        if self.revision is not None:
            result['revision'] = self.revision

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appliedRevision') is not None:
            self.applied_revision = m.get('appliedRevision')

        if m.get('mcpServerId') is not None:
            self.mcp_server_id = m.get('mcpServerId')

        if m.get('operationTaskId') is not None:
            self.operation_task_id = m.get('operationTaskId')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

