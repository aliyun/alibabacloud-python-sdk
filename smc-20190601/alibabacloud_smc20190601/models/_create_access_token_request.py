# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAccessTokenRequest(DaraModel):
    def __init__(
        self,
        count: str = None,
        description: str = None,
        name: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        time_to_live_in_days: str = None,
    ):
        # The maximum number of times that the activation code can be used to register migration sources. Valid values: 1 to 1000.
        # 
        # Default value: 100.
        self.count = count
        # The description of the activation code.
        self.description = description
        # The name of the activation code. The name must be 2 to 128 characters in length. It must start with a letter or a Chinese character and cannot start with http\:// or https\://. The name can contain digits, colons (:), underscores (_), and hyphens (-).
        self.name = name
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        # The validity period of the activation code, in days. The activation code cannot be used to register new instances after it expires. Valid values: 1 to 90.
        # 
        # Default value: 30.
        self.time_to_live_in_days = time_to_live_in_days

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.time_to_live_in_days is not None:
            result['TimeToLiveInDays'] = self.time_to_live_in_days

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('TimeToLiveInDays') is not None:
            self.time_to_live_in_days = m.get('TimeToLiveInDays')

        return self

