# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeHoneyPotSuspStatisticsRequest(DaraModel):
    def __init__(
        self,
        from_: str = None,
        lang: str = None,
        resource_directory_account_id: int = None,
        statistics_days: int = None,
        statistics_key_type: str = None,
    ):
        # Specifies the source of the request. Set the value to **honeypot**.
        # 
        # This parameter is required.
        self.from_ = from_
        # Specifies the language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The ID of the member account in the resource directory. The member account is an Alibaba Cloud account.
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies the time range of the data to query. Unit: days.
        # 
        # This parameter is required.
        self.statistics_days = statistics_days
        # Specifies the asset type to query. Valid values:
        # - **vpcInstanceId**: VPC-connected instance
        # - **uuid**: server
        # 
        # This parameter is required.
        self.statistics_key_type = statistics_key_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['From'] = self.from_

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.statistics_days is not None:
            result['StatisticsDays'] = self.statistics_days

        if self.statistics_key_type is not None:
            result['StatisticsKeyType'] = self.statistics_key_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StatisticsDays') is not None:
            self.statistics_days = m.get('StatisticsDays')

        if m.get('StatisticsKeyType') is not None:
            self.statistics_key_type = m.get('StatisticsKeyType')

        return self

