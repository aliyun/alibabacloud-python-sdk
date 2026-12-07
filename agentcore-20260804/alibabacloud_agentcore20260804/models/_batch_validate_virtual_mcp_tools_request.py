# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class BatchValidateVirtualMcpToolsRequest(DaraModel):
    def __init__(
        self,
        body: main_models.BatchValidateVirtualMcpToolsRequestBody = None,
    ):
        # The batch validation request.
        # 
        # This parameter is required.
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.BatchValidateVirtualMcpToolsRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class BatchValidateVirtualMcpToolsRequestBody(DaraModel):
    def __init__(
        self,
        mcp_ids: List[str] = None,
    ):
        # The saved virtual MCP IDs in the current workspace. You can specify 1 to 20 unique IDs. The server validates the IDs based on the saved tool selections, revision numbers, and digest baselines. A single batch can involve up to 10 different source MCPs, and up to 10 sources can be checked concurrently in each round.
        # 
        # This parameter is required.
        self.mcp_ids = mcp_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mcp_ids is not None:
            result['mcpIds'] = self.mcp_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mcpIds') is not None:
            self.mcp_ids = m.get('mcpIds')

        return self

