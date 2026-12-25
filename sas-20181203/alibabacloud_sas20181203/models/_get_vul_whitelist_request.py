# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetVulWhitelistRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        vul_whitelist_id: int = None,
    ):
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the vulnerability whitelist.
        # > You can call the [DescribeVulWhitelist](~~DescribeVulWhitelist~~) operation to obtain this parameter. If DescribeVulWhitelist returns an empty list, you must first call [ModifyCreateVulWhitelist](~~ModifyCreateVulWhitelist~~) to create a whitelist entry and then obtain its ID. The ID must belong to an existing whitelist record under the current account. Otherwise, the error VulWhitelistNotExist (The vulnerability whitelist does not exist.) is returned.
        self.vul_whitelist_id = vul_whitelist_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.vul_whitelist_id is not None:
            result['VulWhitelistId'] = self.vul_whitelist_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('VulWhitelistId') is not None:
            self.vul_whitelist_id = m.get('VulWhitelistId')

        return self

