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
        self.address = address
        self.channel_type = channel_type
        self.max_results = max_results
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

