# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddAutoCcWhitelistRequest(DaraModel):
    def __init__(
        self,
        expire_time: int = None,
        instance_id: str = None,
        whitelist: str = None,
    ):
        # **[Deprecated]**
        # 
        # > This parameter specifies the validity period of a blacklisted IP address. Whitelisted IP addresses are permanently valid by default. You do not need to specify this parameter.
        self.expire_time = expire_time
        # The ID of the Anti-DDoS Pro or Anti-DDoS Premium instance to which you want to add the whitelisted IP address.
        # 
        # > You can call the [DescribeInstanceIds](https://help.aliyun.com/document_detail/157459.html) operation to query the IDs of all Anti-DDoS Pro or Anti-DDoS Premium instances.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The configuration of the IP address to be added to the whitelist. The value is a string that represents a JSON array. Each element in the JSON array is a whitelist IP address struct that contains the following parameters:
        # 
        # - **src**: String | Required | The IP address to be added to the whitelist.
        # 
        # This parameter is required.
        self.whitelist = whitelist

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.whitelist is not None:
            result['Whitelist'] = self.whitelist

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Whitelist') is not None:
            self.whitelist = m.get('Whitelist')

        return self

