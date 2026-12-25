# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyStorageBundleRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        security_token: str = None,
        storage_bundle_id: str = None,
    ):
        # The description of the gateway cluster. The description cannot exceed 128 characters in length.
        self.description = description
        # The name of the gateway cluster. The name must be 1 to 60 characters in length. It can contain letters, Chinese characters, digits, periods (.), underscores (_), and hyphens (-). The name must start with a letter or a Chinese character.
        # 
        # This parameter is required.
        self.name = name
        self.security_token = security_token
        # The ID of the gateway cluster.
        # 
        # This parameter is required.
        self.storage_bundle_id = storage_bundle_id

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

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        return self

