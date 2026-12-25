# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddLhMembersShrinkRequest(DaraModel):
    def __init__(
        self,
        members_shrink: str = None,
        object_id: int = None,
        object_type: int = None,
        tid: int = None,
    ):
        # The list of target user information.
        # 
        # This parameter is required.
        self.members_shrink = members_shrink
        # The object ID:
        # 
        # - Project workspace ID (Id). You can call the [GetLhSpaceByName](https://help.aliyun.com/document_detail/424379.html) operation to obtain this value.
        # - Task flow ID (Id). You can call the [ListLhTaskFlowAndScenario](https://help.aliyun.com/document_detail/426672.html) operation to obtain this value.
        # 
        # This parameter is required.
        self.object_id = object_id
        # The object type. Valid values:
        # - **0**: project workspace
        # - **1**: task flow
        # 
        # This parameter is required.
        self.object_type = object_type
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) or [ListUserTenants](https://help.aliyun.com/document_detail/198074.html) operation to obtain this value.
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.members_shrink is not None:
            result['Members'] = self.members_shrink

        if self.object_id is not None:
            result['ObjectId'] = self.object_id

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Members') is not None:
            self.members_shrink = m.get('Members')

        if m.get('ObjectId') is not None:
            self.object_id = m.get('ObjectId')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

