# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAgentSessionRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_token: str = None,
        env: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        session_id: str = None,
        tenant_id: str = None,
    ):
        # The application identifier. Default value: winexo.
        self.app_id = app_id
        # The platform application token. If provided, the operation is executed with the user identity specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The CodeAgent environment identifier. If not provided, the default CodeAgent environment is used.
        self.env = env
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as source_uid.
        self.ops_user_code = ops_user_code
        # The proxy user ID. This parameter is used only when the application credential is configured as winnexo_uid.
        self.ops_user_id = ops_user_id
        # The ID of the session for which the CodeAgent sandbox resources are to be deleted.
        # 
        # This parameter is required.
        self.session_id = session_id
        # The tenant ID used to identify the WINNEXO tenant to which the request belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['appId'] = self.app_id

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.env is not None:
            result['env'] = self.env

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
        if m.get('appId') is not None:
            self.app_id = m.get('appId')

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('env') is not None:
            self.env = m.get('env')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

