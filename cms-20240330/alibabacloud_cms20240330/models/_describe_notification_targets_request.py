# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeNotificationTargetsRequest(DaraModel):
    def __init__(
        self,
        address: str = None,
        channel_type: str = None,
        max_results: int = None,
        name: str = None,
    ):
        # The channel address used to filter notification targets. When an address is provided, `channelType` must also be specified. Email channels use email addresses, SMS and call channels use phone numbers, and webhook channels use webhook URLs.
        self.address = address
        # The channel type used to filter notification targets. If not specified, both contacts and webhooks are queried. Valid values: `EMAIL` (email), `SMS` (text message), `CALL` (phone call), `WEBHOOK` (custom webhook), `DINGTALK` (DingTalk chatbot), `FEISHU` (Lark chatbot), `WECHAT` (WeCom chatbot), and `SLACK` (Slack).
        self.channel_type = channel_type
        # The maximum number of notification targets to return. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The name used for fuzzy matching of notification targets. If both `name` and `address` are specified, the results must meet both filter conditions.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['address'] = self.address

        if self.channel_type is not None:
            result['channelType'] = self.channel_type

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('address') is not None:
            self.address = m.get('address')

        if m.get('channelType') is not None:
            self.channel_type = m.get('channelType')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

