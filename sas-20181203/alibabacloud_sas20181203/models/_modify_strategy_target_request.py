# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyStrategyTargetRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        resource_directory_account_id: str = None,
        source_ip: str = None,
        target: str = None,
        type: str = None,
    ):
        # The ID of the policy returned after you save the policy. This parameter is in JSON format and must contain the following field:
        # 
        # - **strategyId**: the policy ID.
        # 
        # This parameter is required.
        self.config = config
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address.
        self.source_ip = source_ip
        # The asset group to which the policy applies. This parameter is in JSON format and contains the following fields:
        # 
        # - **TargetType**: the type of the target to which the policy applies. Set the value to **groupId**, which indicates that the policy applies to assets based on their groups.
        # - **BindUuidCount**: the number of bound servers.
        # - **Target**: the ID of the asset group.
        # - **Flag**: the operation. Valid values:
        #     - **del**: delete.
        #     - **add**: add.
        # 
        # This parameter is required.
        self.target = target
        # The configuration type. Set the value to **hc_strategy**.
        # 
        # This parameter is required.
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

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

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

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

