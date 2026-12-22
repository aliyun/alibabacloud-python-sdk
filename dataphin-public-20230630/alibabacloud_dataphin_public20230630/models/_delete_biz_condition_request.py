# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteBizConditionRequest(DaraModel):
    def __init__(
        self,
        biz_condition_id: int = None,
        delete_comment: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. The ID of the basic or composite business filter. You can obtain the ID from the creation result or ListBizCondition.
        # 
        # This parameter is required.
        self.biz_condition_id = biz_condition_id
        # Optional. The reason for deletion or change description. The maximum length is 128 characters. An empty string is used if omitted.
        self.delete_comment = delete_comment
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operating user ID.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In basic mode, this operates on the production environment. In standard mode, this operates on the development environment. You do not need to specify Env.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        if self.delete_comment is not None:
            result['DeleteComment'] = self.delete_comment

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        if m.get('DeleteComment') is not None:
            self.delete_comment = m.get('DeleteComment')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

