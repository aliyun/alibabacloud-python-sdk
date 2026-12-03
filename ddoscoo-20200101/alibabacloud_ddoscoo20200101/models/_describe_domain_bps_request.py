# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDomainBpsRequest(DaraModel):
    def __init__(
        self,
        domain: str = None,
        end_time: int = None,
        interval: int = None,
        region: str = None,
        start_time: int = None,
    ):
        # The domain name of the website.
        # > A traffic forwarding rule for websites must be configured for the domain name. You can call [DescribeDomains](https://help.aliyun.com/document_detail/91724.html) to query all domain names.
        self.domain = domain
        # The end time of the request data to query. The time is expressed as a UNIX timestamp in seconds.
        # 
        # > The time must be specified in whole minutes.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The time granularity of the queried data. Unit: seconds. Valid values: 300, 3600, and 86400. If the time range is less than 3 days, valid values are 300, 3600, and 86400. If the time range is 3 to 31 days, valid values are 3600 and 86400. If the time range is more than 31 days, the valid value is 86400. If this parameter is not specified or an unsupported value is specified, the default value is used.
        # 
        # This parameter is required.
        self.interval = interval
        # The service region. Valid values:
        # - **cn**: the Chinese mainland.
        # - **cn-hongkong**: outside the Chinese mainland.
        # 
        # This parameter is required.
        self.region = region
        # The start time of the request data to query. The time is expressed as a UNIX timestamp in seconds.
        # 
        # > The time must be specified in whole minutes.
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

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

