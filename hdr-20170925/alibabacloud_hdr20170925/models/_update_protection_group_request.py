# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateProtectionGroupRequest(DaraModel):
    def __init__(
        self,
        dr_storage_set_id: str = None,
        group_id: str = None,
        name: str = None,
        product_storage_set_id: str = None,
        replica_bandwidth: int = None,
        rpo: int = None,
    ):
        # The ID of the storage set at the production site.
        self.dr_storage_set_id = dr_storage_set_id
        # The ID of the protection group.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The name of the protection group. The name must be 2 to 128 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The ID of the storage set at the production site.
        self.product_storage_set_id = product_storage_set_id
        # The maximum replication bandwidth, in Mbit/s. Valid values: 80 to 640. The value must be a multiple of 8. Default value: 640.
        self.replica_bandwidth = replica_bandwidth
        # The expected recovery point objective (RPO) of the protection group, in seconds. Valid values: 120 to 604800. Default value: 900 for the production site.
        # 
        # This parameter is required.
        self.rpo = rpo

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dr_storage_set_id is not None:
            result['DrStorageSetId'] = self.dr_storage_set_id

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.name is not None:
            result['Name'] = self.name

        if self.product_storage_set_id is not None:
            result['ProductStorageSetId'] = self.product_storage_set_id

        if self.replica_bandwidth is not None:
            result['ReplicaBandwidth'] = self.replica_bandwidth

        if self.rpo is not None:
            result['Rpo'] = self.rpo

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DrStorageSetId') is not None:
            self.dr_storage_set_id = m.get('DrStorageSetId')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProductStorageSetId') is not None:
            self.product_storage_set_id = m.get('ProductStorageSetId')

        if m.get('ReplicaBandwidth') is not None:
            self.replica_bandwidth = m.get('ReplicaBandwidth')

        if m.get('Rpo') is not None:
            self.rpo = m.get('Rpo')

        return self

