# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListLhTaskFlowAndScenarioRequest(DaraModel):
    def __init__(
        self,
        space_id: int = None,
        tid: int = None,
        user_id: int = None,
    ):
        # The project workspace ID (Id). You can call [GetLhSpaceByName](https://help.aliyun.com/document_detail/424379.html) to obtain this parameter.
        # 
        # This parameter is required.
        self.space_id = space_id
        # The tenant ID. You can call [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) or [ListUserTenants](https://help.aliyun.com/document_detail/198074.html) to obtain this parameter.
        self.tid = tid
        # The user ID. You can call [ListUsers](https://help.aliyun.com/document_detail/141938.html) or [GetUser](https://help.aliyun.com/document_detail/147098.html) to obtain this parameter.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.space_id is not None:
            result['SpaceId'] = self.space_id

        if self.tid is not None:
            result['Tid'] = self.tid

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SpaceId') is not None:
            self.space_id = m.get('SpaceId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

