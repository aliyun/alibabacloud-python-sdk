# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeInternetDnsLogsRequest(DaraModel):
    def __init__(
        self,
        account_id: int = None,
        domain_name: str = None,
        end_timestamp: int = None,
        lang: str = None,
        module: str = None,
        page_number: int = None,
        page_size: int = None,
        precise_sort: bool = None,
        query_condition: str = None,
        recursion_protocol_type: str = None,
        start_timestamp: int = None,
    ):
        # The ID of the dedicated configuration for Public DNS.
        self.account_id = account_id
        # The domain name.
        self.domain_name = domain_name
        # The end time of the query. The value is a timestamp in milliseconds.
        # >Warning: If the query time span is large and the volume of DNS resolution logs for the queried domain name is excessive, the query may time out or return inaccurate results.
        self.end_timestamp = end_timestamp
        # The language of the returned value. Valid values:
        # - zh: Chinese
        # - en: English
        # 
        # Default value: en.
        self.lang = lang
        # The module type. Valid values:
        # - AUTHORITY: Internet authoritative DNS (default).
        # - RECURSION: Internet recursive DNS.
        self.module = module
        # The page number. Default value: 1.
        self.page_number = page_number
        # The page size for paging in a paged query.
        self.page_size = page_size
        # Specifies whether to enable precise sorting. The performance of imprecise sorting is higher than that of precise sorting. Default value: FALSE. Valid values:
        # - FALSE: Imprecise sorting.
        # - TRUE: Precise sorting.
        self.precise_sort = precise_sort
        # The query parameters. Valid values:
        # - sourceIp: The source IP address.
        # - queryNameFuzzy: The domain name (fuzzy match).
        # - queryType: The record type.
        # - value: The DNS resolution result.
        # - status: The status.
        # - serverIp: The IP address of the DNS server.
        self.query_condition = query_condition
        # The access protocol type for Internet recursive DNS resolution. Valid values: HTTPDNS and UDP.
        self.recursion_protocol_type = recursion_protocol_type
        # The start time of the query. The value is a timestamp in milliseconds.
        self.start_timestamp = start_timestamp

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_id is not None:
            result['AccountId'] = self.account_id

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.end_timestamp is not None:
            result['EndTimestamp'] = self.end_timestamp

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.module is not None:
            result['Module'] = self.module

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.precise_sort is not None:
            result['PreciseSort'] = self.precise_sort

        if self.query_condition is not None:
            result['QueryCondition'] = self.query_condition

        if self.recursion_protocol_type is not None:
            result['RecursionProtocolType'] = self.recursion_protocol_type

        if self.start_timestamp is not None:
            result['StartTimestamp'] = self.start_timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountId') is not None:
            self.account_id = m.get('AccountId')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('EndTimestamp') is not None:
            self.end_timestamp = m.get('EndTimestamp')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Module') is not None:
            self.module = m.get('Module')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PreciseSort') is not None:
            self.precise_sort = m.get('PreciseSort')

        if m.get('QueryCondition') is not None:
            self.query_condition = m.get('QueryCondition')

        if m.get('RecursionProtocolType') is not None:
            self.recursion_protocol_type = m.get('RecursionProtocolType')

        if m.get('StartTimestamp') is not None:
            self.start_timestamp = m.get('StartTimestamp')

        return self

