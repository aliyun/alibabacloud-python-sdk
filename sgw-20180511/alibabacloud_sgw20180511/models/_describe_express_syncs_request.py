# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeExpressSyncsRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_prefix: str = None,
        security_token: str = None,
    ):
        # The name of the bucket. If this parameter is not specified, all express synchronization groups under the user are queried by default.
        self.bucket_name = bucket_name
        # The subdirectory of the bucket. If this parameter is not specified, the express synchronization groups of the bucket are queried. If an empty string is passed, the express synchronization groups in the root directory of the bucket are queried by default.
        # > Scenarios where the bucket name is empty and only the bucket subdirectory is queried are not supported.
        self.bucket_prefix = bucket_prefix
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

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketPrefix') is not None:
            self.bucket_prefix = m.get('BucketPrefix')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

