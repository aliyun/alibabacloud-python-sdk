# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpDetectOssObjectRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        lang: str = None,
        object_key: str = None,
        result_id: str = None,
    ):
        # The name of the OSS bucket.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The ID of the OSS region to which the bucket belongs. Select this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The language of the localizable text in the response. Common values are zh_cn (Simplified Chinese) and en_us (English).
        self.lang = lang
        # The full name of the object, including the directory prefix. The object key is case-sensitive.
        # 
        # This parameter is required.
        self.object_key = object_key
        # Omit this parameter when you submit a task for the first time. When you query the results, specify the ResultId returned by the submit operation.
        self.result_id = result_id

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

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.result_id is not None:
            result['ResultId'] = self.result_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('ResultId') is not None:
            self.result_id = m.get('ResultId')

        return self

