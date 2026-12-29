# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpListFileCategoriesRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        lang: str = None,
    ):
        # A compatibility parameter. The file category list is universal within the specified region. Passing this value does not filter the list by bucket.
        self.bucket_name = bucket_name
        # The ID of the OSS region to which the bucket belongs. Specify this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The language for localizable text in the response. Common values include zh_cn for Simplified Chinese and en_us for English.
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

