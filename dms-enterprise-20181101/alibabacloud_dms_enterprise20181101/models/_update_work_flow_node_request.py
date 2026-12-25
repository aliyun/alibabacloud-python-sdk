# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateWorkFlowNodeRequest(DaraModel):
    def __init__(
        self,
        comment: str = None,
        node_id: int = None,
        node_name: str = None,
        user_id_list: str = None,
    ):
        # The description of the approval node.
        # 
        # This parameter is required.
        self.comment = comment
        # The node ID.
        # 
        # This parameter is required.
        self.node_id = node_id
        # The name of the approval node.
        # 
        # This parameter is required.
        self.node_name = node_name
        # The list of DMS user IDs. Separate multiple user IDs with commas (,). You can call ListUsers to obtain user IDs.
        # 
        # This parameter is required.
        self.user_id_list = user_id_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.user_id_list is not None:
            result['UserIdList'] = self.user_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('UserIdList') is not None:
            self.user_id_list = m.get('UserIdList')

        return self

