# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetOssScanConfigRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        id: str = None,
        resource_directory_account_id: int = None,
    ):
        # The name of the bucket. You must specify at least one of BucketName and Id. If neither is specified, the API returns InvalidBucketName (HTTP 400).
        self.bucket_name = bucket_name
        # The ID of the policy.
        self.id = id
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.id is not None:
            result['Id'] = self.id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

