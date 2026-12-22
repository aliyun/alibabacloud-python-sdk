# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRecordStatisticsSummaryRequest(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        domain_type: str = None,
        end_date: str = None,
        keyword: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
        search_mode: str = None,
        start_date: str = None,
        threshold: int = None,
    ):
        # The domain name.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The domain name type. This parameter is case-insensitive. Valid values: 
        # 
        # - PUBLIC: authoritative hosted domain name (default).
        # 
        # - CACHE: authoritative proxy domain name.
        self.domain_type = domain_type
        # The end time of the query. Format: **YYYY-MM-DD**.
        # 
        # Default value: the current day.
        self.end_date = end_date
        # The keyword. The search is performed in the "%Keyword%" pattern and is case-insensitive.
        self.keyword = keyword
        # The language of the returned values. Valid values:
        # - zh: Chinese.
        # - en: English.
        # 
        # Default value: en.
        self.lang = lang
        # The current page number. Pages start from **1**. Default value: **1**.
        self.page_number = page_number
        # The number of entries per page in the paging Settings for a paged query. Maximum value: **100**. Minimum value: **1**. Default value: **20**.
        self.page_size = page_size
        # The search mode for keywords. Valid values:
        # 
        # - **LIKE**: fuzzy search (default).
        # - **EXACT**: exact search.
        self.search_mode = search_mode
        # The start time of the query. Format: **YYYY-MM-DD**.
        # 
        # You can only query records from the last 90 days. That is, StartDate >= Now - 90.
        # 
        # This parameter is required.
        self.start_date = start_date
        # The threshold for the number of DNS resolution requests. This parameter is used to query domain names whose number of resolution requests is less than or equal to the specified threshold. The value must be an integer greater than or equal to 0. Examples:
        # - If you set this parameter to 100, the system queries domain names that have 100 or fewer resolution requests within the specified time period.
        # - If you leave this parameter empty, the system queries all domain names that have resolution requests within the specified time period.
        # - If you set this parameter to 0, the system queries domain names that have no resolution requests within the specified time period. If a domain name is added on the current day and has no requests, you can query it the next day.
        self.threshold = threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.domain_type is not None:
            result['DomainType'] = self.domain_type

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.search_mode is not None:
            result['SearchMode'] = self.search_mode

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.threshold is not None:
            result['Threshold'] = self.threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('DomainType') is not None:
            self.domain_type = m.get('DomainType')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SearchMode') is not None:
            self.search_mode = m.get('SearchMode')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('Threshold') is not None:
            self.threshold = m.get('Threshold')

        return self

