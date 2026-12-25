# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeStorageBundleResponseBody(DaraModel):
    def __init__(
        self,
        backend_bucket_region_id: str = None,
        code: str = None,
        created_time: int = None,
        description: str = None,
        message: str = None,
        name: str = None,
        request_id: str = None,
        storage_bundle_id: str = None,
        success: bool = None,
    ):
        # The region where the gateway cluster is located.
        self.backend_bucket_region_id = backend_bucket_region_id
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The UNIX timestamp when the gateway cluster was created. Unit: seconds.
        self.created_time = created_time
        # The description of the gateway cluster.
        self.description = description
        # The message that is returned.
        self.message = message
        # The name of the gateway cluster.
        self.name = name
        # The request ID.
        self.request_id = request_id
        # The ID of the gateway cluster.
        self.storage_bundle_id = storage_bundle_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend_bucket_region_id is not None:
            result['BackendBucketRegionId'] = self.backend_bucket_region_id

        if self.code is not None:
            result['Code'] = self.code

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.description is not None:
            result['Description'] = self.description

        if self.message is not None:
            result['Message'] = self.message

        if self.name is not None:
            result['Name'] = self.name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackendBucketRegionId') is not None:
            self.backend_bucket_region_id = m.get('BackendBucketRegionId')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

