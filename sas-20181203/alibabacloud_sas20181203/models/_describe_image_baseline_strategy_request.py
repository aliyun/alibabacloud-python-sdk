# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeImageBaselineStrategyRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        resource_directory_account_id: int = None,
        source: str = None,
        strategy_id: int = None,
    ):
        # The language of the request and response.
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The ID of the member accounts in the resource folder, which is an Alibaba Cloud account.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The data source. If this parameter is left empty, the image baseline policy is queried by default. Valid values:
        # - **default**: image
        # - **agentless**: agentless
        self.source = source
        # The ID of the baseline check policy.
        self.strategy_id = strategy_id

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

        if self.source is not None:
            result['Source'] = self.source

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

