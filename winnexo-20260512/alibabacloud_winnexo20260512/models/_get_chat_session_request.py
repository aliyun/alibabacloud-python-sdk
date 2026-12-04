# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetChatSessionRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        limit: int = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        session_id: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If this parameter is passed, the operation is executed as the user specified by `opsUserId` or `opsUserCode`.
        self.app_token = app_token
        # The maximum number of resources to return. If this parameter is not specified, the default value is 20, and the maximum value is 100. The actual number of returned resources may be less than the specified value, but never exceeds it.
        self.limit = limit
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as `source_uid`.
        self.ops_user_code = ops_user_code
        # The proxy user ID, which is the WINNEXO platform user ID. This parameter is used only when the application credential is configured as `winnexo_uid`.
        self.ops_user_id = ops_user_id
        # The session ID used for filtering. If specified, the API returns all active and expired status information associated with this session.
        # 
        # This parameter is required.
        self.session_id = session_id
        # The ID of the tenant.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.limit is not None:
            result['limit'] = self.limit

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

