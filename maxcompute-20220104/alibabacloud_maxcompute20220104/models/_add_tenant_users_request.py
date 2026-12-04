# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddTenantUsersRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        region: str = None,
        tenant_id: str = None,
    ):
        # The JSON request body. The users field is a non-empty list of users. Each item must include an accountName. If the account name is prefixed with ALIYUN$ or RAM$, the user is added by account name. For other accounts, an accountId must also be provided. The roles field is an optional list of tenant role names.
        self.body = body
        # The region ID. If omitted, the region of the current request is used.
        self.region = region
        # The MaxCompute tenant ID. If omitted, the tenant of the current caller is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.region is not None:
            result['region'] = self.region

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

