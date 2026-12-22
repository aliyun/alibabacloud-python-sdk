# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitDimTableRequest(DaraModel):
    def __init__(
        self,
        model_id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
        submit_comment: str = None,
    ):
        # Required. The ModelId of the dimension table. You can obtain this value from the DIM row returned by the CreateDimTable or ListLogicalTables operation.
        # 
        # This parameter is required.
        self.model_id = model_id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operating user ID.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In Basic mode, the operation is performed in the production environment. In Standard mode, the operation is performed in the development environment. You do not need to specify the Env parameter.
        # 
        # This parameter is required.
        self.project_id = project_id
        # Optional. The reason for submission or description of changes. The value can be up to 128 characters in length. If this parameter is omitted, an empty string is used.
        self.submit_comment = submit_comment

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.submit_comment is not None:
            result['SubmitComment'] = self.submit_comment

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('SubmitComment') is not None:
            self.submit_comment = m.get('SubmitComment')

        return self

