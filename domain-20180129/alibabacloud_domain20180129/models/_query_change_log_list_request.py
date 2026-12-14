# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryChangeLogListRequest(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        end_date: int = None,
        lang: str = None,
        page_num: int = None,
        page_size: int = None,
        start_date: int = None,
        user_client_ip: str = None,
    ):
        # The domain name for which you want to query operation logs.
        self.domain_name = domain_name
        # The end time of the time range to query. The value is a UNIX timestamp in milliseconds.
        self.end_date = end_date
        # The language of the error message returned by the API operation. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # The page number. Minimum value: **1**.
        # 
        # This parameter is required.
        self.page_num = page_num
        # The number of entries per page. Minimum value: **1**. Maximum value: **100**.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The start time of the time range to query. The value is a UNIX timestamp in milliseconds.
        self.start_date = start_date
        # The IP address of the user. You can set this parameter to **127.0.0.1**.
        self.user_client_ip = user_client_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        return self

