# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyWorkgroupAttributeRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        workgroup_id: str = None,
    ):
        # The new description of the workgroup. The description must be 2 to 256 characters in length and cannot start with `http://` or `https://`.
        self.description = description
        # The workgroup name. The name must meet the following requirements:
        # 
        # - The name must be unique.
        # - The name must be 2 to 64 characters in length. It must start with a letter or a Chinese character and cannot start with `http://` or `https://`. It can contain digits, half-width colons (:), periods (.), underscores (_), and hyphens (-).
        self.name = name
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        # The workgroup ID.
        # 
        # This parameter is required.
        self.workgroup_id = workgroup_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.workgroup_id is not None:
            result['WorkgroupId'] = self.workgroup_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('WorkgroupId') is not None:
            self.workgroup_id = m.get('WorkgroupId')

        return self

