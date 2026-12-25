# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateStorageBundleRequest(DaraModel):
    def __init__(
        self,
        backend_bucket_region_id: str = None,
        description: str = None,
        name: str = None,
        security_token: str = None,
    ):
        # The region where the gateway cluster resides. You can call the DescribeRegions operation to obtain valid region IDs.
        # 
        # This parameter is required.
        self.backend_bucket_region_id = backend_bucket_region_id
        # The description of the gateway cluster. The description can be up to 128 characters in length.
        self.description = description
        # The name of the gateway cluster. The name must be 1 to 60 characters in length, and can contain letters, Chinese characters, digits, periods (.), underscores (_), and hyphens (-). It must start with a letter or a Chinese character.
        # 
        # This parameter is required.
        self.name = name
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend_bucket_region_id is not None:
            result['BackendBucketRegionId'] = self.backend_bucket_region_id

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackendBucketRegionId') is not None:
            self.backend_bucket_region_id = m.get('BackendBucketRegionId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

