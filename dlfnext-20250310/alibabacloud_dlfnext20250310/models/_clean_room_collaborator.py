# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomCollaborator(DaraModel):
    def __init__(
        self,
        alias: str = None,
        created_at: int = None,
        created_by: str = None,
        role: str = None,
        status: str = None,
        tenant_id: int = None,
        updated_at: int = None,
        updated_by: str = None,
    ):
        # 参与方在 Clean Room 中的唯一别名，同时作为分析 SQL 中引用资产的数据库前缀（<参与方别名>.<资产别名>）。
        self.alias = alias
        # 参与方记录创建时间，Unix 毫秒时间戳。
        self.created_at = created_at
        # 邀请或添加该参与方的调用方主体 ARN。
        self.created_by = created_by
        # 参与方角色，取值：CREATOR（创建者）、COLLABORATOR（协作方）。
        self.role = role
        # 参与方当前加入状态，取值：INVITED（已邀请待加入）、JOINED（已加入）。
        self.status = status
        # 参与方所属阿里云主账号 ID。
        self.tenant_id = tenant_id
        # 参与方状态最近一次更新时间，Unix 毫秒时间戳。
        self.updated_at = updated_at
        # 最近一次更新该参与方记录的调用方主体 ARN。
        self.updated_by = updated_by

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['alias'] = self.alias

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        if self.role is not None:
            result['role'] = self.role

        if self.status is not None:
            result['status'] = self.status

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.updated_by is not None:
            result['updatedBy'] = self.updated_by

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alias') is not None:
            self.alias = m.get('alias')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('updatedBy') is not None:
            self.updated_by = m.get('updatedBy')

        return self

