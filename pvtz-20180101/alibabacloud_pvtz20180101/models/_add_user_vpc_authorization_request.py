# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddUserVpcAuthorizationRequest(DaraModel):
    def __init__(
        self,
        auth_channel: str = None,
        auth_code: str = None,
        auth_type: str = None,
        authorized_user_id: int = None,
    ):
        # The authorization channel. Valid values:
        # 
        # - AUTH_CODE: verification code authorization.
        # - RESOURCE_DIRECTORY: resource directory authorization.
        # 
        # Default value: AUTH_CODE.
        self.auth_channel = auth_channel
        # The verification code.
        # 
        # > - If AuthChannel is empty or set to AUTH_CODE, specify the verification code.  
        # > - In other cases, specify a random 6-digit number, such as 123456.
        self.auth_code = auth_code
        # The authorization type. Valid values:
        # 
        # - NORMAL: normal authorization.
        # - CLOUD_PRODUCT: cloud product authorization.
        self.auth_type = auth_type
        # The ID of the Alibaba Cloud account that owns the authorized resource.
        # >Cross-account authorization only supports Alibaba Cloud accounts (primary accounts) and does not support RAM users. Only accounts within the same site can be associated, such as between Alibaba Cloud China Website (www.aliyun.com) accounts or between Alibaba Cloud International Website (www.alibabacloud.com) accounts. Cross-site association is not supported, such as between a China Website account and an International Website account.
        # 
        # This parameter is required.
        self.authorized_user_id = authorized_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_channel is not None:
            result['AuthChannel'] = self.auth_channel

        if self.auth_code is not None:
            result['AuthCode'] = self.auth_code

        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.authorized_user_id is not None:
            result['AuthorizedUserId'] = self.authorized_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthChannel') is not None:
            self.auth_channel = m.get('AuthChannel')

        if m.get('AuthCode') is not None:
            self.auth_code = m.get('AuthCode')

        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('AuthorizedUserId') is not None:
            self.authorized_user_id = m.get('AuthorizedUserId')

        return self

