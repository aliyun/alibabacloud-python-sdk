# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAssetListRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        filter_conditions: str = None,
        lang: str = None,
        page_size: int = None,
        source_ip: str = None,
    ):
        # The page number of the current page. Pages start from 1. Default value: 1.
        self.current_page = current_page
        # The advanced filter conditions. The value is a JSON string. Supported keys: **assetType** (the machine_type encoding of the asset type, multiple values separated by commas), **tag** (the tag ID, multiple values separated by commas), **safeStatus** (healthCheck for baseline risks, vul for vulnerabilities, or suspicious for alerts, used to filter risky assets), **region** (the region, multiple values separated by commas), **clientStatus** (online, offline, or pause, multiple values separated by commas), **groupId** (the group ID, multiple values separated by commas), **os** (linux or windows, multiple values separated by commas), **remark** (fuzzy match for public or private IP addresses or instance names), **status** (the running status of the instance, such as Running), and **importentAssetName** (the enumeration constant name for importance: IMPORTANTASSETCODE, GENERALASSETCODE, or TESTASSETCODE).
        self.filter_conditions = filter_conditions
        # The language of the request and response. Default value: **zh**. Valid values:
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The number of entries to return on each page. Default value: 10.
        self.page_size = page_size
        # The source IP address of the request. You do not need to specify this parameter. The system automatically obtains the value.
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.filter_conditions is not None:
            result['FilterConditions'] = self.filter_conditions

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('FilterConditions') is not None:
            self.filter_conditions = m.get('FilterConditions')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

