# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateTaskTimeVariablesRequest(DaraModel):
    def __init__(
        self,
        node_id: str = None,
        tid: int = None,
        time_variables: str = None,
    ):
        # The node ID. You can call the [GetTaskInstanceRelation](https://help.aliyun.com/document_detail/424711.html) operation to query this parameter.
        # 
        # This parameter is required.
        self.node_id = node_id
        # The tenant ID.
        # > You can view the tenant ID by hovering over the profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid
        # The node variables and time variable configurations. The value is a JSON-formatted string.
        # 
        # This parameter is required.
        self.time_variables = time_variables

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.tid is not None:
            result['Tid'] = self.tid

        if self.time_variables is not None:
            result['TimeVariables'] = self.time_variables

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('TimeVariables') is not None:
            self.time_variables = m.get('TimeVariables')

        return self

