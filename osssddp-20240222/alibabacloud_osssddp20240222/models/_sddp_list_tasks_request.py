# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpListTasksRequest(DaraModel):
    def __init__(
        self,
        bucket_region_id: str = None,
        current_page: int = None,
        lang: str = None,
        name: str = None,
        page_size: int = None,
    ):
        # The ID of the OSS region to which the bucket belongs. Specify this region when you call this operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The page number. Pages start from 1. Default value: 1.
        self.current_page = current_page
        # The language of the localizable text in the response. Common values are zh_cn (Simplified Chinese) and en_us (English).
        self.lang = lang
        # The keyword used to filter tasks by fuzzy match on the task name. The task name usually corresponds to the bucket name.
        self.name = name
        # The maximum number of entries to return per page. Valid values: 1 to 100. Default value: 10.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.name is not None:
            result['Name'] = self.name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

