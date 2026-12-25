# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpGetObjectRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        lang: str = None,
        object_name: str = None,
    ):
        # The name of the OSS bucket.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The ID of the region where the bucket resides. Specify this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The language of the localizable text in the response. Common values include zh_cn for Simplified Chinese and en_us for English.
        self.lang = lang
        # The full name of the object, also known as the object key. The name is case-sensitive and can be up to 4,096 characters in length.
        # 
        # This parameter is required.
        self.object_name = object_name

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

        if self.object_name is not None:
            result['ObjectName'] = self.object_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ObjectName') is not None:
            self.object_name = m.get('ObjectName')

        return self

