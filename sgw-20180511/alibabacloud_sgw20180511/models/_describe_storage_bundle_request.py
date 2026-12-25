# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeStorageBundleRequest(DaraModel):
    def __init__(
        self,
        security_token: str = None,
        storage_bundle_id: str = None,
    ):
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
        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        return self

