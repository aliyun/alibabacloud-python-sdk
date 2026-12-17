# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateCustomGroupRequest(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        custom_group_description: str = None,
        custom_group_name: str = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The custom type. Valid values:
        # 
        # - landmark: custom landmark.
        # 
        # - object: custom object.
        # 
        # This parameter is required.
        self.algorithm = algorithm
        # The description of the custom library. The description can be up to 128 bytes in length.
        self.custom_group_description = custom_group_description
        # The name of the custom library. The name can be up to 64 bytes in length.
        # 
        # This parameter is required.
        self.custom_group_name = custom_group_name
        self.owner_account = owner_account
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algorithm is not None:
            result['Algorithm'] = self.algorithm

        if self.custom_group_description is not None:
            result['CustomGroupDescription'] = self.custom_group_description

        if self.custom_group_name is not None:
            result['CustomGroupName'] = self.custom_group_name

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('CustomGroupDescription') is not None:
            self.custom_group_description = m.get('CustomGroupDescription')

        if m.get('CustomGroupName') is not None:
            self.custom_group_name = m.get('CustomGroupName')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

