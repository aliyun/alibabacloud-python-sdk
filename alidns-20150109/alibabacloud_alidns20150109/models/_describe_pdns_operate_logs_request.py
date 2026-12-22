# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePdnsOperateLogsRequest(DaraModel):
    def __init__(
        self,
        action_type: str = None,
        end_date: str = None,
        keyword: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
        resource_type: str = None,
        start_date: str = None,
    ):
        # The operation type. Valid values: ADD, UPDATE, and DELETE.
        self.action_type = action_type
        # The end date for the query. Format: YYYY-MM-DD.
        self.end_date = end_date
        # The keyword used to filter operations by content.
        self.keyword = keyword
        # Specifies the language for the request and response. Valid values: zh for Chinese and en for English. Default value: zh.
        self.lang = lang
        # The page number. Pages start from 1.
        self.page_number = page_number
        # The number of entries to return on each page in a paging query.
        self.page_size = page_size
        # The resource type. Valid values: HTTPDNS and UDP.
        self.resource_type = resource_type
        # The start date for the query. Format: YYYY-MM-DD.
        self.start_date = start_date

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_type is not None:
            result['ActionType'] = self.action_type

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

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionType') is not None:
            self.action_type = m.get('ActionType')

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

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        return self

