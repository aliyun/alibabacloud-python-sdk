# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitBatchChangeTableOwnerShrinkRequest(DaraModel):
    def __init__(
        self,
        enable_cross_tenant: bool = None,
        owner: str = None,
        table_meta_entity_ids_shrink: str = None,
    ):
        # Specifies whether to allow transferring ownership to an owner across tenants. Default value: false.
        self.enable_cross_tenant = enable_cross_tenant
        # The target owner after the transfer, specified by an Alibaba Cloud UID.
        # 
        # This parameter is required.
        self.owner = owner
        # The list of MaxCompute table metadata entity IDs to be transferred. A maximum of 100 tables can be specified per request, and duplicates are not allowed.
        # 
        # This parameter is required.
        self.table_meta_entity_ids_shrink = table_meta_entity_ids_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_cross_tenant is not None:
            result['EnableCrossTenant'] = self.enable_cross_tenant

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.table_meta_entity_ids_shrink is not None:
            result['TableMetaEntityIds'] = self.table_meta_entity_ids_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableCrossTenant') is not None:
            self.enable_cross_tenant = m.get('EnableCrossTenant')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('TableMetaEntityIds') is not None:
            self.table_meta_entity_ids_shrink = m.get('TableMetaEntityIds')

        return self

