# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SearchAliDingGroupChatsRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        cursor: str = None,
        exclude_muted: bool = None,
        keyword: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        page_size: int = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is performed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The cursor for paging. Set this parameter to 0 for the first request, and then set it to the **nextCursor** value returned in the response for subsequent requests.
        self.cursor = cursor
        # Specifies whether to exclude muted group chats.
        self.exclude_muted = exclude_muted
        # The keyword for search. It matches the name field. If the description field is defined in the schema, it also matches the description field.
        # 
        # This parameter is required.
        self.keyword = keyword
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as source_uid.
        self.ops_user_code = ops_user_code
        # The proxy user ID, which is the Winnexo platform user ID. This parameter is used only when the application credential is configured as winnexo_uid.
        self.ops_user_id = ops_user_id
        # The page size.
        self.page_size = page_size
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

        if self.cursor is not None:
            result['cursor'] = self.cursor

        if self.exclude_muted is not None:
            result['excludeMuted'] = self.exclude_muted

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')

        if m.get('excludeMuted') is not None:
            self.exclude_muted = m.get('excludeMuted')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

