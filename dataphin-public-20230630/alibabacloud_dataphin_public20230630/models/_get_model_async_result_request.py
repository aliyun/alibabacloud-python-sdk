# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetModelAsyncResultRequest(DaraModel):
    def __init__(
        self,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
        submission_id: str = None,
    ):
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operating user.
        self.op_user_id = op_user_id
        # Required. Use the ProjectId from when the submission, offline operation, or deletion was initiated. Retain this value even if the object has been deleted.
        # 
        # This parameter is required.
        self.project_id = project_id
        # Required. Pass the string returned by the submission, offline operation, or deletion exactly as is, such as S_12345 or T_12345. Retain the prefix and underscore. Do not extract only the numeric part, and do not pass ModelId, RequestId, or the approval ticket ID.
        # 
        # This parameter is required.
        self.submission_id = submission_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.submission_id is not None:
            result['SubmissionId'] = self.submission_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('SubmissionId') is not None:
            self.submission_id = m.get('SubmissionId')

        return self

