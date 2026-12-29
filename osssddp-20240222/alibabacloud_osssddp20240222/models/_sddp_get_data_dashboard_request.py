# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpGetDataDashboardRequest(DaraModel):
    def __init__(
        self,
        async_query: bool = None,
        bucket_name: str = None,
        bucket_region_id: str = None,
        lang: str = None,
    ):
        # Specifies whether to query asynchronously. The default value is synchronous query. If you set this parameter to true and the SyncStatus is Processing, poll the API with the same parameters.
        self.async_query = async_query
        # A compatibility parameter. The region-level dashboard queries the entire region by default. Passing this value does not filter results by bucket.
        self.bucket_name = bucket_name
        # The ID of the OSS region to which the bucket belongs. Select this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The language of the localizable text in the response. Common values are zh_cn for Simplified Chinese and en_us for English.
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.async_query is not None:
            result['AsyncQuery'] = self.async_query

        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.lang is not None:
            result['Lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsyncQuery') is not None:
            self.async_query = m.get('AsyncQuery')

        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        return self

