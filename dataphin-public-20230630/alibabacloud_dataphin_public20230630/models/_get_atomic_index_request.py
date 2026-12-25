# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAtomicIndexRequest(DaraModel):
    def __init__(
        self,
        env: str = None,
        id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
        query_draft: bool = None,
    ):
        # The environment to query. Default value: PROD.
        self.env = env
        # The ID of the atomic metric to query. You can obtain this ID from the response of ListAtomicIndex.
        # 
        # This parameter is required.
        self.id = id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator user ID.
        self.op_user_id = op_user_id
        # The ID of the project to which the atomic metric to be queried belongs.
        # 
        # This parameter is required.
        self.project_id = project_id
        # Specifies whether to query drafts. Set this parameter to true when querying a newly created and unsubmitted metric. If this parameter is omitted, the submitted content in the current environment is queried.
        self.query_draft = query_draft

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.env is not None:
            result['Env'] = self.env

        if self.id is not None:
            result['Id'] = self.id

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.query_draft is not None:
            result['QueryDraft'] = self.query_draft

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('QueryDraft') is not None:
            self.query_draft = m.get('QueryDraft')

        return self

