# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeStorageBundlesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        storage_bundles: main_models.DescribeStorageBundlesResponseBodyStorageBundles = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The page number of the gateway cluster list.
        self.page_number = page_number
        # The number of entries returned on each page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        self.storage_bundles = storage_bundles
        # Indicates whether the request is successful.
        self.success = success
        # The total number of gateway clusters.
        self.total_count = total_count

    def validate(self):
        if self.storage_bundles:
            self.storage_bundles.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.storage_bundles is not None:
            result['StorageBundles'] = self.storage_bundles.to_map()

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('StorageBundles') is not None:
            temp_model = main_models.DescribeStorageBundlesResponseBodyStorageBundles()
            self.storage_bundles = temp_model.from_map(m.get('StorageBundles'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeStorageBundlesResponseBodyStorageBundles(DaraModel):
    def __init__(
        self,
        storage_bundle: List[main_models.DescribeStorageBundlesResponseBodyStorageBundlesStorageBundle] = None,
    ):
        self.storage_bundle = storage_bundle

    def validate(self):
        if self.storage_bundle:
            for v1 in self.storage_bundle:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['StorageBundle'] = []
        if self.storage_bundle is not None:
            for k1 in self.storage_bundle:
                result['StorageBundle'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.storage_bundle = []
        if m.get('StorageBundle') is not None:
            for k1 in m.get('StorageBundle'):
                temp_model = main_models.DescribeStorageBundlesResponseBodyStorageBundlesStorageBundle()
                self.storage_bundle.append(temp_model.from_map(k1))

        return self

class DescribeStorageBundlesResponseBodyStorageBundlesStorageBundle(DaraModel):
    def __init__(
        self,
        backend_bucket_region_id: str = None,
        created_time: int = None,
        description: str = None,
        name: str = None,
        storage_bundle_id: str = None,
    ):
        self.backend_bucket_region_id = backend_bucket_region_id
        self.created_time = created_time
        self.description = description
        self.name = name
        self.storage_bundle_id = storage_bundle_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backend_bucket_region_id is not None:
            result['BackendBucketRegionId'] = self.backend_bucket_region_id

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackendBucketRegionId') is not None:
            self.backend_bucket_region_id = m.get('BackendBucketRegionId')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        return self

