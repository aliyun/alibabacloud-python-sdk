# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRecognitionEntityRequest(DaraModel):
    def __init__(
        self,
        algorithm: str = None,
        entity_info: str = None,
        entity_name: str = None,
        lib_id: str = None,
        owner_account: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The recognition type. Valid values:
        # 
        # - landmark: custom landmark
        # 
        # - object: custom object
        # 
        # - logo: custom logo
        # 
        # - face: custom face
        # 
        # - label: custom label
        # 
        # This parameter is required.
        self.algorithm = algorithm
        # The additional information about the custom recognition entity. The value is a JSON string and can be up to 256 bytes in length.
        self.entity_info = entity_info
        # The name of the custom recognition entity. The name can be up to 64 bytes in length.
        # 
        # This parameter is required.
        self.entity_name = entity_name
        # The ID of the recognition library. You can call the [ListRecognitionLibs](https://help.aliyun.com/document_detail/2926699.html) operation to obtain the ID.
        # 
        # This parameter is required.
        self.lib_id = lib_id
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

        if self.entity_info is not None:
            result['EntityInfo'] = self.entity_info

        if self.entity_name is not None:
            result['EntityName'] = self.entity_name

        if self.lib_id is not None:
            result['LibId'] = self.lib_id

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

        if m.get('EntityInfo') is not None:
            self.entity_info = m.get('EntityInfo')

        if m.get('EntityName') is not None:
            self.entity_name = m.get('EntityName')

        if m.get('LibId') is not None:
            self.lib_id = m.get('LibId')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

