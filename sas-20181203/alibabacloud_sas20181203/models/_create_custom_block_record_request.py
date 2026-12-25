# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateCustomBlockRecordRequest(DaraModel):
    def __init__(
        self,
        block_ip: str = None,
        bound: str = None,
        expire_time: int = None,
        resource_directory_account_id: int = None,
        resource_owner_id: int = None,
        uuids: str = None,
    ):
        # The single IP address to block. Traffic from this IP address to the server is blocked.
        # 
        # This parameter is required.
        self.block_ip = block_ip
        # The direction of traffic to block between the custom IP address and the server. Valid values:
        # - **in**: inbound traffic.
        # - **out**: outbound traffic.
        # 
        # This parameter is required.
        self.bound = bound
        # The expiration time of the policy. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.expire_time = expire_time
        # The ID of the member accounts (Alibaba Cloud account) in the resource folder.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        self.resource_owner_id = resource_owner_id
        # The list of UUIDs of the asset instances. Separate multiple UUIDs with commas (,). You can call the DescribeCloudCenterInstances operation to obtain the UUIDs of the asset instances.
        # 
        # This parameter is required.
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block_ip is not None:
            result['BlockIp'] = self.block_ip

        if self.bound is not None:
            result['Bound'] = self.bound

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BlockIp') is not None:
            self.block_ip = m.get('BlockIp')

        if m.get('Bound') is not None:
            self.bound = m.get('Bound')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

