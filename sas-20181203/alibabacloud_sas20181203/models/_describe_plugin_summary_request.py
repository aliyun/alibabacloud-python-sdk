# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePluginSummaryRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        plugin_name: str = None,
        resource_directory_account_id: int = None,
    ):
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The name of the plug-in. Valid values:
        # 
        # - alinet: AliNet.
        # 
        # - alisecguard: Self-protection.
        # 
        # - alihips: AliHips.
        # 
        # - alidetect: AliDetect.
        # 
        # - yundunmonitor: YundunMonitor.
        # 
        # > This parameter is required. If it is not provided, the API returns HTTP 400 and the error code -101.
        self.plugin_name = plugin_name
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.plugin_name is not None:
            result['PluginName'] = self.plugin_name

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PluginName') is not None:
            self.plugin_name = m.get('PluginName')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

