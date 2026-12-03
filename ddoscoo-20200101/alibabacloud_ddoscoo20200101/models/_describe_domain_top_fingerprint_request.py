# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDomainTopFingerprintRequest(DaraModel):
    def __init__(
        self,
        domain: str = None,
        end_time: int = None,
        interval: int = None,
        limit: int = None,
        query_type: str = None,
        region: str = None,
        start_time: int = None,
    ):
        # The domain name of the website service.
        # > The domain name must have a traffic forwarding rule configured for the website service. You can call the [DescribeDomains](https://help.aliyun.com/document_detail/91724.html) operation to query all domain names.
        self.domain = domain
        # The end time of the query. The time is in the UNIX timestamp format. Unit: seconds.
        # > The time must be an exact minute.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The step size of the returned data. Unit: seconds. This parameter specifies the interval at which a result is returned.
        # 
        # This parameter is required.
        self.interval = interval
        # The number of entries to return.
        # 
        # This parameter is required.
        self.limit = limit
        # The source of the queried data. Valid values:
        # - **block**: statistics on blocked access sources.
        # - **visit**: statistics on normal access sources.
        self.query_type = query_type
        # The service region. Valid values:
        # - **cn**: the Chinese mainland.
        # - **cn-hongkong**: outside the Chinese mainland.
        # 
        # This parameter is required.
        self.region = region
        # The start time of the query. The time is in the UNIX timestamp format. Unit: seconds.
        # > The time must be an exact minute.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.query_type is not None:
            result['QueryType'] = self.query_type

        if self.region is not None:
            result['Region'] = self.region

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('QueryType') is not None:
            self.query_type = m.get('QueryType')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

