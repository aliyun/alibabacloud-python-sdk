# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeResolverEndpointsRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
        status: str = None,
        vpc_region_id: str = None,
    ):
        # The keyword of the endpoint name. Fuzzy match is supported.
        self.keyword = keyword
        # The language of the response. Valid values:
        # 
        # - zh: Chinese.
        # 
        # - en: English.
        # 
        # Default value: en.
        self.lang = lang
        # The paging settings for the page number in a paged query. The starting value is 1. Default value: 1.
        self.page_number = page_number
        # The paging settings for the data volume per page in a paged query. Maximum value: 100. Default value: 20.
        self.page_size = page_size
        # The status of the endpoint. Valid values:
        # 
        # - SUCCESS: Normal.
        # - INIT: Creating.
        # - FAILED: Creation failed.
        # - CHANGE_INIT: Updating.
        # - CHANGE_FAILED: Update failed.
        # - EXCEPTION: Abnormal.
        # 
        # >If this parameter is not specified, all endpoints are queried. If this parameter is specified, only endpoints in the specified status are queried.
        self.status = status
        # The region ID of the outbound VPC.
        self.vpc_region_id = vpc_region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.status is not None:
            result['Status'] = self.status

        if self.vpc_region_id is not None:
            result['VpcRegionId'] = self.vpc_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VpcRegionId') is not None:
            self.vpc_region_id = m.get('VpcRegionId')

        return self

