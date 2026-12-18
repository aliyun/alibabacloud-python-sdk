# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReprotectDiskReplicaGroupRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        region_id: str = None,
        replica_group_id: str = None,
        reverse_replicate: bool = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The client token can contain only ASCII characters and cannot exceed 64 characters in length. For more information, refer to [How to ensure idempotence](https://help.aliyun.com/document_detail/25693.html).
        self.client_token = client_token
        # The region ID of the disaster recovery site in the consistent replication group.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the consistent replication group. You can call the [DescribeDiskReplicaGroups](https://help.aliyun.com/document_detail/426614.html) operation to query the ID of the consistent replication group.
        # 
        # This parameter is required.
        self.replica_group_id = replica_group_id
        # Specifies whether to enable reverse replication. Valid values:
        # - true: Enables reverse replication.
        # - false: Restores the original replication direction.
        # Default value: true.
        self.reverse_replicate = reverse_replicate

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.replica_group_id is not None:
            result['ReplicaGroupId'] = self.replica_group_id

        if self.reverse_replicate is not None:
            result['ReverseReplicate'] = self.reverse_replicate

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ReplicaGroupId') is not None:
            self.replica_group_id = m.get('ReplicaGroupId')

        if m.get('ReverseReplicate') is not None:
            self.reverse_replicate = m.get('ReverseReplicate')

        return self

