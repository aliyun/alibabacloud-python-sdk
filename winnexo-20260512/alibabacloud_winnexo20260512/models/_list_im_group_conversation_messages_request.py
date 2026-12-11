# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListImGroupConversationMessagesRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        conversation_id: str = None,
        cursor: str = None,
        limit: int = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
    ):
        # The application token used when the application calls on behalf of a user. Use the token issued to the current application and provide the corresponding proxy user identifier based on the application configuration. The example is desensitized.
        self.app_token = app_token
        # The ID of the Winnexo conversation bound to the IM group. The value is 1 to 128 characters in length and cannot contain whitespace.
        # 
        # This parameter is required.
        self.conversation_id = conversation_id
        # The cursor returned in the nextCursor field from the previous page of the same conversation. Pass this value as is to read the older page. If only cursor is specified, a maximum of 50 timeline entries are returned per page.
        self.cursor = cursor
        # The number of timeline entries per page. Valid values: 1 to 100. A question-and-answer pair counts as one entry. If only limit is specified, reading starts from the latest page.
        self.limit = limit
        # The unique code of the proxied user within the tenant. Required when the application is configured to use source user identifiers. Mutually exclusive with opsUserId.
        self.ops_user_code = ops_user_code
        # The decimal ID of the proxied user. Required when the application is configured to use Winnexo user IDs. Mutually exclusive with opsUserCode.
        self.ops_user_id = ops_user_id
        # The ID of the target business tenant. If omitted, it is resolved from the current caller identity.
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

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.cursor is not None:
            result['cursor'] = self.cursor

        if self.limit is not None:
            result['limit'] = self.limit

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

