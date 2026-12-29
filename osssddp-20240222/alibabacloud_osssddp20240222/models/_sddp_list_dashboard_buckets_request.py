# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpListDashboardBucketsRequest(DaraModel):
    def __init__(
        self,
        async_query: bool = None,
        bucket_name: str = None,
        bucket_region_id: str = None,
        current_page: int = None,
        lang: str = None,
        order_by: str = None,
        page_size: int = None,
        risk_levels: str = None,
        search_key: str = None,
    ):
        # Specifies whether to perform an asynchronous query. By default, the query is synchronous. If you set this parameter to true and the SyncStatus is Processing, poll the API with the same parameters.
        self.async_query = async_query
        # Limits the scope of recognition results by the exact bucket name. If omitted, all eligible buckets in the region are queried.
        self.bucket_name = bucket_name
        # The ID of the OSS region to which the bucket belongs. Select this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The page number. Pages start from 1. Default value: 1.
        self.current_page = current_page
        # The language of the localizable text in the response. Common values are zh_cn for Simplified Chinese and en_us for English.
        self.lang = lang
        # The sorting format, which consists of a field name, a space, and a direction. Use asc for ascending order and desc for descending order. Sort by RiskLevelId to prioritize high-risk buckets, by SensitiveCount to locate buckets with more sensitive objects, or by LastFinishTime to view recently scanned buckets. If omitted, the results are sorted by SensitiveCount in descending order, and then by name in ascending order for identical values.
        self.order_by = order_by
        # The maximum number of records to return per page. Valid values: 1 to 100. Default value: 10.
        self.page_size = page_size
        # Filters by the highest risk level ID of the bucket. ID 1 corresponds to S0, and IDs 2 to 11 correspond to S1 to S10 in sequence. Separate multiple IDs with commas (,). For example, 3,4 queries S2 or S3. If omitted, no risk level is specified.
        self.risk_levels = risk_levels
        # Matches by the inclusion of the keyword in the bucket name. Maximum length: 4,096 characters.
        self.search_key = search_key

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

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.risk_levels is not None:
            result['RiskLevels'] = self.risk_levels

        if self.search_key is not None:
            result['SearchKey'] = self.search_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsyncQuery') is not None:
            self.async_query = m.get('AsyncQuery')

        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RiskLevels') is not None:
            self.risk_levels = m.get('RiskLevels')

        if m.get('SearchKey') is not None:
            self.search_key = m.get('SearchKey')

        return self

