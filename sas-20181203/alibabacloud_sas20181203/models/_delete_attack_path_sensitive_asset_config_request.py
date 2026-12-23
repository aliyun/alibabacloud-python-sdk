# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAttackPathSensitiveAssetConfigRequest(DaraModel):
    def __init__(
        self,
        attack_path_sensitive_asset_config_id: str = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the attack path sensitive asset setting.
        # > You can call the [GetAttackPathSensitiveAssetConfig](~~GetAttackPathSensitiveAssetConfig~~) operation with ConfigType set to asset_instance to query configured sensitive asset settings and obtain this ID.
        # 
        # This parameter is required.
        self.attack_path_sensitive_asset_config_id = attack_path_sensitive_asset_config_id
        # The ID of the member accounts in the resource directory (folder) (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attack_path_sensitive_asset_config_id is not None:
            result['AttackPathSensitiveAssetConfigId'] = self.attack_path_sensitive_asset_config_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttackPathSensitiveAssetConfigId') is not None:
            self.attack_path_sensitive_asset_config_id = m.get('AttackPathSensitiveAssetConfigId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

