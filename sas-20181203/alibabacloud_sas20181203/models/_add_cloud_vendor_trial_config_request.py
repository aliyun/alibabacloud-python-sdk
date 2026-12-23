# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddCloudVendorTrialConfigRequest(DaraModel):
    def __init__(
        self,
        auth_id: int = None,
        auth_info: str = None,
        resource_directory_account_id: int = None,
        vendor: str = None,
    ):
        # This parameter is required.
        self.auth_id = auth_id
        # This parameter is required.
        self.auth_info = auth_info
        self.resource_directory_account_id = resource_directory_account_id
        # This parameter is required.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_id is not None:
            result['AuthId'] = self.auth_id

        if self.auth_info is not None:
            result['AuthInfo'] = self.auth_info

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthId') is not None:
            self.auth_id = m.get('AuthId')

        if m.get('AuthInfo') is not None:
            self.auth_info = m.get('AuthInfo')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

