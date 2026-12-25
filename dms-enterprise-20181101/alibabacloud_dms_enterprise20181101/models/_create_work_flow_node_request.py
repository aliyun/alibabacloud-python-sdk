# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateWorkFlowNodeRequest(DaraModel):
    def __init__(
        self,
        comment: str = None,
        node_name: str = None,
        user_id_list: str = None,
    ):
        # The description of the approval node.
        # 
        # This parameter is required.
        self.comment = comment
        # The name of the approval node.
        # 
        # This parameter is required.
        self.node_name = node_name
        # The list of DMS user IDs. Separate multiple user IDs with commas (,). You can call the ListUsers operation to obtain the user IDs.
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

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.user_id_list is not None:
            result['UserIdList'] = self.user_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('UserIdList') is not None:
            self.user_id_list = m.get('UserIdList')

        return self

