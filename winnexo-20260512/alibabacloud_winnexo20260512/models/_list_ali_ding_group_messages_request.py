# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAliDingGroupMessagesRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        chat_id: str = None,
        direction: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        page_size: int = None,
        tenant_id: str = None,
        time: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is executed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The conversation ID, which is typically used for JSSDK.
        # 
        # This parameter is required.
        self.chat_id = chat_id
        # The traffic direction. Valid values:
        # - OutBound: Outbound.
        # - InBound: Inbound.
        # - Both: Both directions.
        self.direction = direction
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as source_uid.
        self.ops_user_code = ops_user_code
        # The proxy user ID, which is the WINNEXO platform user ID. This parameter is used only when the application credential is configured as winnexo_uid.
        self.ops_user_id = ops_user_id
        # The number of entries per page.
        self.page_size = page_size
        # The tenant ID. This is a common parameter. For winnexo-cli, explicitly pass this parameter by using `--tenant-id`.
        self.tenant_id = tenant_id
        # The relationship information.
        # 
        # This parameter is required.
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.chat_id is not None:
            result['chatId'] = self.chat_id

        if self.direction is not None:
            result['direction'] = self.direction

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.time is not None:
            result['time'] = self.time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('chatId') is not None:
            self.chat_id = m.get('chatId')

        if m.get('direction') is not None:
            self.direction = m.get('direction')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('time') is not None:
            self.time = m.get('time')

        return self

