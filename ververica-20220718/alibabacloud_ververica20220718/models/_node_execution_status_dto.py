# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class NodeExecutionStatusDTO(DaraModel):
    def __init__(
        self,
        execution_id: str = None,
        namespace: str = None,
        resource_id: str = None,
        status: str = None,
        type: str = None,
        workspace: str = None,
    ):
        # The ID of the execution instance for the workflow node.
        self.execution_id = execution_id
        # The name of the project workspace.
        self.namespace = namespace
        # The ID of the resource associated with the workflow node.
        self.resource_id = resource_id
        # The execution status of the workflow node.
        self.status = status
        # The type of the workflow node.
        self.type = type
        # The workspace ID.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.execution_id is not None:
            result['executionId'] = self.execution_id

        if self.namespace is not None:
            result['namespace'] = self.namespace

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('executionId') is not None:
            self.execution_id = m.get('executionId')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

