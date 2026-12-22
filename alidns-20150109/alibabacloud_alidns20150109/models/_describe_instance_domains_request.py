# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeInstanceDomainsRequest(DaraModel):
    def __init__(
        self,
        domain_keywords: str = None,
        instance_id: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The keyword used to filter domain names bound to the instance.
        self.domain_keywords = domain_keywords
        # The instance ID. <props="china">You can obtain the instance ID by calling the [DescribeDomainInfo](https://www.alibabacloud.com/help/en/dns/api-alidns-2015-01-09-describedomaininfo) operation.
        # <props="intl">You can obtain the instance ID by calling the [DescribeDomainInfo](https://www.alibabacloud.com/help/zh/dns/api-alidns-2015-01-09-describedomaininfo?spm=a2c63.p38356.help-menu-search-29697.d_0) operation.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The language of the response. Valid values:
        # - zh: Chinese.
        # - en: English.
        # 
        # Default value: en.
        self.lang = lang
        # The page number. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The Settings for the number of entries per page in a paging query. Maximum value: 100. Default value: 20.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_keywords is not None:
            result['DomainKeywords'] = self.domain_keywords

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainKeywords') is not None:
            self.domain_keywords = m.get('DomainKeywords')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

