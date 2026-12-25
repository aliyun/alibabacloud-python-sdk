# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpListBucketStatusResponseBody(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        items: List[main_models.SddpListBucketStatusResponseBodyItems] = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The current page number returned.
        self.current_page = current_page
        # The list of buckets that meet the filtering conditions for region, name, and authorization status.
        self.items = items
        # The number of records per page used for the current pagination.
        self.page_size = page_size
        # The unique identifier of the request, which can be used to query call records.
        self.request_id = request_id
        # The total number of records that meet the current query conditions.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.SddpListBucketStatusResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class SddpListBucketStatusResponseBodyItems(DaraModel):
    def __init__(
        self,
        auth_status: int = None,
        bucket_name: str = None,
        region_id: str = None,
        storage_size: int = None,
    ):
        # The Data Security Center authorization status of the bucket. A value of `1` indicates that a recognition task is created, and the authorization is retained even if the task is paused. A value of `0` indicates that no recognition task is created.
        self.auth_status = auth_status
        # The name of the OSS bucket.
        self.bucket_name = bucket_name
        # The ID of the OSS region.
        self.region_id = region_id
        # The capacity of the synchronized bucket, in bytes. This parameter is empty if the capacity has not been synchronized.
        self.storage_size = storage_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_status is not None:
            result['AuthStatus'] = self.auth_status

        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.storage_size is not None:
            result['StorageSize'] = self.storage_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthStatus') is not None:
            self.auth_status = m.get('AuthStatus')

        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StorageSize') is not None:
            self.storage_size = m.get('StorageSize')

        return self

