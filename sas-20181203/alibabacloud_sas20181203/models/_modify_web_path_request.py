# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyWebPathRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        resource_directory_account_id: int = None,
        target: str = None,
        type: str = None,
    ):
        # The web path configuration information in JSON format. The JSON string contains the following fields:
        # 
        # - **webPathType**: the web path type.
        # - **webPath**: the web path.
        self.config = config
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The asset protected by web directory protection in JSON format. The JSON string contains the following fields:
        # 
        # - **target**: the protected asset.
        # - **targetType**: the asset type. Set the value to uuid.
        # - **flag**: the operation type.
        self.target = target
        # The configuration type. Set the value to **web_path**.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.target is not None:
            result['Target'] = self.target

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

