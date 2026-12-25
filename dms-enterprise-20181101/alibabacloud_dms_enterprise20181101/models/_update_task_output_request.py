# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateTaskOutputRequest(DaraModel):
    def __init__(
        self,
        node_id: str = None,
        node_output: str = None,
        tid: int = None,
    ):
        # The node ID. You can call the [GetTaskInstanceRelation](https://help.aliyun.com/document_detail/424711.html) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.node_id = node_id
        # The node output variable.
        self.node_output = node_output
        # The tenant ID.
        # > You can move the pointer over the profile picture in the upper-right corner of the console and view the tenant ID. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_output is not None:
            result['NodeOutput'] = self.node_output

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeOutput') is not None:
            self.node_output = m.get('NodeOutput')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

