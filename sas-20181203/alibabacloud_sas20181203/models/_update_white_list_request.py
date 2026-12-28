# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateWhiteListRequest(DaraModel):
    def __init__(
        self,
        registry_id: int = None,
        resource_directory_account_id: int = None,
        white_list: str = None,
    ):
        # The ID of the image repository.
        # You can call the [PageImageRegistry](~~PageImageRegistry~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.registry_id = registry_id
        # The ID of the member account in the resource directory. The member account is an Alibaba Cloud account.
        # You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The whitelist. If multiple IP addresses are added to the whitelist, separate them with semicolons (;). You can add up to 20 IP addresses. Each address can be a single IPv4 address or a CIDR block. Only the /8, /16, and /24 subnet masks are supported. If you use commas (,) as separators, the verification fails and the IllegalParameter error (HTTP 400, error code -101) is returned.
        # 
        # This parameter is required.
        self.white_list = white_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.registry_id is not None:
            result['RegistryId'] = self.registry_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.white_list is not None:
            result['WhiteList'] = self.white_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegistryId') is not None:
            self.registry_id = m.get('RegistryId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('WhiteList') is not None:
            self.white_list = m.get('WhiteList')

        return self

