# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetModuleConfigStatusShrinkRequest(DaraModel):
    def __init__(
        self,
        module_names_shrink: str = None,
        resource_directory_account_id: int = None,
    ):
        # The list of product modules to query.
        # 
        # This parameter is required.
        self.module_names_shrink = module_names_shrink
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # >Call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.module_names_shrink is not None:
            result['ModuleNames'] = self.module_names_shrink

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModuleNames') is not None:
            self.module_names_shrink = m.get('ModuleNames')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

