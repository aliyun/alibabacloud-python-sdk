# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RunSessionScanTaskRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        confirm_scope_change: bool = None,
        definition_id: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        request_key: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If specified, the scan is executed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # Specifies whether to confirm the upgrade of the data extraction scope for historical scans. Default value: false. The upgrade takes effect only after confirmation.
        self.confirm_scope_change = confirm_scope_change
        # The task definition ID, which is returned by the create or list task operation. The value must be a positive integer in string format.
        # 
        # This parameter is required.
        self.definition_id = definition_id
        # The proxy user identifier value, which corresponds to the identifier configured in the application credential, such as winnexo_uid, source_uid, or user attribute code. You must specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier value, which corresponds to the identifier configured in the application credential, such as winnexo_uid, source_uid, or user attribute code. You must specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The idempotency key for the submission. The value must be 1 to 128 characters in length. Use the original value for retries and a new value for new operations.
        # 
        # This parameter is required.
        self.request_key = request_key
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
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

        if self.confirm_scope_change is not None:
            result['confirmScopeChange'] = self.confirm_scope_change

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.request_key is not None:
            result['requestKey'] = self.request_key

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('confirmScopeChange') is not None:
            self.confirm_scope_change = m.get('confirmScopeChange')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('requestKey') is not None:
            self.request_key = m.get('requestKey')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

