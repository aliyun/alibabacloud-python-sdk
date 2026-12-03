# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteInnerIpWhitelistGroupRequest(DaraModel):
    def __init__(
        self,
        inner_ip_whitelist_group_id: str = None,
        instance_id: str = None,
    ):
        # The name of the internal network whitelist group.
        # 
        # This parameter is required.
        self.inner_ip_whitelist_group_id = inner_ip_whitelist_group_id
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.inner_ip_whitelist_group_id is not None:
            result['InnerIpWhitelistGroupId'] = self.inner_ip_whitelist_group_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InnerIpWhitelistGroupId') is not None:
            self.inner_ip_whitelist_group_id = m.get('InnerIpWhitelistGroupId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        return self

