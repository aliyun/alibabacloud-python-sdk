# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateExpressSyncRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_prefix: str = None,
        bucket_region: str = None,
        description: str = None,
        name: str = None,
        security_token: str = None,
    ):
        # The name of the bucket. Take note of the following items:
        # 
        # - A synchronization group can be associated with only one OSS bucket. All changes made to the data in the bucket are synchronized to the local client.
        # 
        # - If you have not created any shares connected to the OSS bucket, create a share between the file gateway and the OSS bucket first.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The subdirectory of the bucket. If you want to synchronize data changes in a specific subdirectory of the bucket, specify the subdirectory.
        self.bucket_prefix = bucket_prefix
        # The region where the OSS bucket resides.
        # 
        # This parameter is required.
        self.bucket_region = bucket_region
        # The description of the express synchronization group. The description can be up to 255 characters in length.
        self.description = description
        # The name of the express synchronization group. The name must be 1 to 128 characters in length, and can contain letters, Chinese characters, digits, periods (.), underscores (_), and hyphens (-). It must start with a letter or a Chinese character.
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
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_prefix is not None:
            result['BucketPrefix'] = self.bucket_prefix

        if self.bucket_region is not None:
            result['BucketRegion'] = self.bucket_region

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketPrefix') is not None:
            self.bucket_prefix = m.get('BucketPrefix')

        if m.get('BucketRegion') is not None:
            self.bucket_region = m.get('BucketRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

