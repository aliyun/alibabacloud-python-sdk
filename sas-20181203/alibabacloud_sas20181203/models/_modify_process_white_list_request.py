# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyProcessWhiteListRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        md_5s: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        status: int = None,
        strategy_id: int = None,
    ):
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The MD5 hash value of the process startup file.
        # > You can call the [DescribeWhiteListProcess](~~DescribeWhiteListProcess~~) operation to query the value of this parameter.
        # 
        # This parameter is required.
        self.md_5s = md_5s
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address of the request. You do not need to specify this parameter. The system automatically retrieves the value.
        self.source_ip = source_ip
        # The whitelist status of the process. Valid values:
        # - **1**: remove from the whitelist
        # - **2**: add to the whitelist
        # 
        # This parameter is required.
        self.status = status
        # The ID of the policy.
        # > You can call the [DescribeWhiteListStrategyList](~~DescribeWhiteListStrategyList~~) operation to query the value of this parameter.
        # 
        # This parameter is required.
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

        if self.md_5s is not None:
            result['Md5s'] = self.md_5s

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.status is not None:
            result['Status'] = self.status

        if self.strategy_id is not None:
            result['StrategyId'] = self.strategy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Md5s') is not None:
            self.md_5s = m.get('Md5s')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StrategyId') is not None:
            self.strategy_id = m.get('StrategyId')

        return self

