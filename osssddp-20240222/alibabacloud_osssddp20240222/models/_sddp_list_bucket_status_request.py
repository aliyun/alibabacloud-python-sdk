# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpListBucketStatusRequest(DaraModel):
    def __init__(
        self,
        auth_status: int = None,
        bucket_name: str = None,
        bucket_region_id: str = None,
        current_page: int = None,
        lang: str = None,
        page_size: int = None,
    ):
        # Filters buckets by the Data Security Center authorization status. A value of `1` queries buckets for which recognition tasks are created, which is suitable for verifying covered assets. A value of `0` queries buckets for which no recognition tasks are created, which is suitable for identifying coverage gaps. If omitted, all statuses are queried.
        self.auth_status = auth_status
        # Filters buckets by inclusion matching on the bucket name. If left empty, all status records in the region are queried.
        self.bucket_name = bucket_name
        # The ID of the OSS region to which the bucket belongs. Select this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The page number. Pages start from 1. Default value: 1.
        self.current_page = current_page
        # The language of the localized text in the response. Common values are zh_cn for Simplified Chinese and en_us for English.
        self.lang = lang
        # The maximum number of records to return per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size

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

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthStatus') is not None:
            self.auth_status = m.get('AuthStatus')

        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

