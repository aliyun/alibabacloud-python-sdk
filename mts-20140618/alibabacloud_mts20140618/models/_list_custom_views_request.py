# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCustomViewsRequest(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        custom_entity_id: str = None,
        custom_group_id: str = None,
        owner_account: str = None,
        owner_id: int = None,
        page_number: int = None,
        page_size: int = None,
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
        # The ID of the entity in the custom library.
        # 
        # This parameter is required.
        self.custom_entity_id = custom_entity_id
        # The ID of the custom library.
        # 
        # This parameter is required.
        self.custom_group_id = custom_group_id
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The page number.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries per page. The maximum number of entries per page is 50.
        # 
        # This parameter is required.
        self.page_size = page_size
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

        if self.custom_entity_id is not None:
            result['CustomEntityId'] = self.custom_entity_id

        if self.custom_group_id is not None:
            result['CustomGroupId'] = self.custom_group_id

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Algorithm') is not None:
            self.algorithm = m.get('Algorithm')

        if m.get('CustomEntityId') is not None:
            self.custom_entity_id = m.get('CustomEntityId')

        if m.get('CustomGroupId') is not None:
            self.custom_group_id = m.get('CustomGroupId')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

