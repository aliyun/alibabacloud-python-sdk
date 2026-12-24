# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomCollaboratorSpec(DaraModel):
    def __init__(
        self,
        alias: str = None,
        tenant_id: int = None,
    ):
        # 被邀请方在 Clean Room 中的唯一别名，匹配 [a-z][a-z0-9_]{0,63}，不能与创建者或其他参与方重复，创建后不可修改。
        # 
        # This parameter is required.
        self.alias = alias
        # 被邀请协作方的阿里云主账号 ID，须为正整数，不能与创建者或其他被邀请方重复。
        # 
        # This parameter is required.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

