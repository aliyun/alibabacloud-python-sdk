# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeChangeLogsRequest(DaraModel):
    def __init__(
        self,
        end_timestamp: int = None,
        entity_type: str = None,
        keyword: str = None,
        lang: str = None,
        page_number: int = None,
        page_size: int = None,
        start_timestamp: int = None,
        user_client_ip: str = None,
        zone_id: str = None,
    ):
        # The end time (UNIX timestamp).
        self.end_timestamp = end_timestamp
        # The log type to retrieve. Valid values:
        # 
        # - **PV_ZONE**: Operation logs for built-in authoritative zones.
        # - **PV_RECORD**: Operation logs for DNS records.
        # - **RESOLVER_RULE**: Operation logs for forwarding rules.
        # - **CUSTOM_LINE**: Operation logs for custom lines.
        # - **RESOLVER_ENDPOINT**: Operation logs for outbound endpoints.
        # - **INBOUND_ENDPOINT**: Operation logs for inbound endpoints.
        # - **CACHE_RESERVE_DOMAIN**: Operation logs for cache-reserved domain names.
        # 
        # 
        # > Other values are ignored, and logs of all types are retrieved.
        self.entity_type = entity_type
        # The keyword, such as an action or content. Fuzzy match is supported and is case-insensitive.
        self.keyword = keyword
        # The language of the response. Valid values:
        # 
        # - zh: Chinese.
        # 
        # - en: English.
        # 
        # Default value: en.
        self.lang = lang
        # The page number for a paged query. The starting value is 1. Default value: 1.
        self.page_number = page_number
        # The number of entries per page for a paged query. Maximum value: 100. Default value: 20.
        self.page_size = page_size
        # The start time (UNIX timestamp).
        self.start_timestamp = start_timestamp
        # The IP address of the user.
        self.user_client_ip = user_client_ip
        # The zone ID. 
        # - If ZoneId is not empty, the change logs of DNS records for the specified zone are retrieved.<br>
        # - If ZoneId is empty, the operation logs for all zones and the change logs of DNS records for all zones under the current account are retrieved.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_timestamp is not None:
            result['EndTimestamp'] = self.end_timestamp

        if self.entity_type is not None:
            result['EntityType'] = self.entity_type

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.start_timestamp is not None:
            result['StartTimestamp'] = self.start_timestamp

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTimestamp') is not None:
            self.end_timestamp = m.get('EndTimestamp')

        if m.get('EntityType') is not None:
            self.entity_type = m.get('EntityType')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StartTimestamp') is not None:
            self.start_timestamp = m.get('StartTimestamp')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

