# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomPermission(DaraModel):
    def __init__(
        self,
        principal: str = None,
        privilege: str = None,
    ):
        # 调用方所属账号内的 RAM 用户或 RAM 角色 ARN，格式为 acs:ram::<accountId>:user/<userName> 或 acs:ram::<accountId>:role/<roleName>。
        self.principal = principal
        # 授予该主体的空间级权限，取值：BROWSE_CLEAN_ROOM（只读查看空间、资产、分析与运行记录）、EXECUTE_CLEAN_ROOM_TASK（可发起运行并隐含查看权限）、NONE（撤销权限，仅在设置权限时使用）。
        self.privilege = privilege

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.principal is not None:
            result['principal'] = self.principal

        if self.privilege is not None:
            result['privilege'] = self.privilege

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('principal') is not None:
            self.principal = m.get('principal')

        if m.get('privilege') is not None:
            self.privilege = m.get('privilege')

        return self

