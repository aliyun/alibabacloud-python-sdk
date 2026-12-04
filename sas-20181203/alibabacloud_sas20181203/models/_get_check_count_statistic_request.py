# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetCheckCountStatisticRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        resource_directory_account_id: int = None,
        statistic_type: str = None,
        task_sources: List[str] = None,
        vendors: List[str] = None,
    ):
        # The language.
        self.lang = lang
        # The ID of the member accounts in the resource folder. This is an Alibaba Cloud account ID.
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The data statistics type. Valid values:
        # - **user**: The top 5 over-authorized users.
        # - **role**: The top 5 over-authorized roles.
        # - **instance**: The top 5 risky cloud services.
        # - **host**: The top 5 servers with baseline risks.
        self.statistic_type = statistic_type
        # The task source.
        self.task_sources = task_sources
        # The list of cloud service providers.
        self.vendors = vendors

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.statistic_type is not None:
            result['StatisticType'] = self.statistic_type

        if self.task_sources is not None:
            result['TaskSources'] = self.task_sources

        if self.vendors is not None:
            result['Vendors'] = self.vendors

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StatisticType') is not None:
            self.statistic_type = m.get('StatisticType')

        if m.get('TaskSources') is not None:
            self.task_sources = m.get('TaskSources')

        if m.get('Vendors') is not None:
            self.vendors = m.get('Vendors')

        return self

