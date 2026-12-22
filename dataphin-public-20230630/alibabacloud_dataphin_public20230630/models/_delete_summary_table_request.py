# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteSummaryTableRequest(DaraModel):
    def __init__(
        self,
        delete_comment: str = None,
        model_id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Optional. The deletion reason or change description. Up to 128 characters. An empty string is used if omitted.
        self.delete_comment = delete_comment
        # Required. Use the ModelId from ListSummaryTables to specify the target aggregate table. Do not pass a derived metric ID or statistical granularity ID.
        # 
        # This parameter is required.
        self.model_id = model_id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operating user ID.
        self.op_user_id = op_user_id
        # Required. Pass the ProjectId of the aggregate table from ListSummaryTables or GetSummaryTable. Do not pass BizUnitId or other project IDs.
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
        if self.delete_comment is not None:
            result['DeleteComment'] = self.delete_comment

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeleteComment') is not None:
            self.delete_comment = m.get('DeleteComment')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

