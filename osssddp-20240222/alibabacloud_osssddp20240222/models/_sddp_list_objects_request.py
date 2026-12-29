# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpListObjectsRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        current_page: int = None,
        file_category_code: int = None,
        lang: str = None,
        name: str = None,
        order_by: str = None,
        page_size: int = None,
        risk_levels: str = None,
        rule_ids: str = None,
    ):
        # The name of the OSS bucket.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The ID of the OSS region where the bucket resides. Specify this region when you call this operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The page number. Pages start from 1. Default value: 1.
        self.current_page = current_page
        # The file category code. You can call the SddpListFileCategories operation to obtain the available codes and names, and then use a code to filter objects of a specific category. If this parameter is not specified, objects of all file categories are queried.
        self.file_category_code = file_category_code
        # The language of the localizable text in the response. Common values are zh_cn (Simplified Chinese) and en_us (English).
        self.lang = lang
        # Filters results by performing a contains match on the object name. The value can be up to 4,096 characters in length.
        self.name = name
        # The sorting format consists of a field name, a space, and a direction. asc indicates ascending order, and desc indicates descending order. Sort by Size to view larger objects, by SensitiveCount to view objects that contain more sensitive data, and by RuleCount to view objects with more rule hits. If multiple objects hit the same value, they are sorted in ascending order by object name.
        self.order_by = order_by
        # The maximum number of entries to return per page. Valid values: 1 to 100. Default value: 10.
        self.page_size = page_size
        # Filters results by the risk level ID of the object. ID 1 corresponds to S0, and IDs 2 to 11 correspond to S1 to S10 in sequence. Separate multiple IDs with commas (,). For example, you can set this parameter to 3,4 to query objects at the S2 or S3 risk level. If this parameter is not specified, no risk level filter is applied.
        self.risk_levels = risk_levels
        # Filters results by the IDs of the matched recognition rules. Separate multiple numeric IDs with commas (,). Objects that match any of the specified rules are returned.
        self.rule_ids = rule_ids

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

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.file_category_code is not None:
            result['FileCategoryCode'] = self.file_category_code

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.name is not None:
            result['Name'] = self.name

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.risk_levels is not None:
            result['RiskLevels'] = self.risk_levels

        if self.rule_ids is not None:
            result['RuleIds'] = self.rule_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('FileCategoryCode') is not None:
            self.file_category_code = m.get('FileCategoryCode')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RiskLevels') is not None:
            self.risk_levels = m.get('RiskLevels')

        if m.get('RuleIds') is not None:
            self.rule_ids = m.get('RuleIds')

        return self

