# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetLivePackageOriginEndpointRequest(DaraModel):
    def __init__(
        self,
        channel_name: str = None,
        endpoint_name: str = None,
        group_name: str = None,
    ):
        # The name of the channel.
        # 
        # This parameter is required.
        self.channel_name = channel_name
        # The name of the endpoint.
        # 
        # This parameter is required.
        self.endpoint_name = endpoint_name
        # The name of the channel group.
        # 
        # This parameter is required.
        self.group_name = group_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel_name is not None:
            result['ChannelName'] = self.channel_name

        if self.endpoint_name is not None:
            result['EndpointName'] = self.endpoint_name

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelName') is not None:
            self.channel_name = m.get('ChannelName')

        if m.get('EndpointName') is not None:
            self.endpoint_name = m.get('EndpointName')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        return self

