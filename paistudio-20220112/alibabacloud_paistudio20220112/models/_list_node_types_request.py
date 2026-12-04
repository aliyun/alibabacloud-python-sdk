# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListNodeTypesRequest(DaraModel):
    def __init__(
        self,
        accelerator_type: str = None,
        gputype: str = None,
        node_types: str = None,
        quota_id: str = None,
        resource_group_ids: str = None,
    ):
        # The accelerator type, such as CPU or GPU.
        self.accelerator_type = accelerator_type
        # The GPU type. Fuzzy match is supported.
        self.gputype = gputype
        # The list of resource node specifications, separated by commas. If this parameter is not specified, a list of machines for all resource node specifications is returned.
        self.node_types = node_types
        # The resource quota ID. You must specify either this parameter or the `ResourceGroupIds` parameter.
        self.quota_id = quota_id
        # The list of resource group IDs, separated by commas. You must specify either this parameter or the `QuotaIds` parameter. Constraints: The `UserId` of the specified `ResourceGroupId` must match the `UserId` of the request. The types of the specified resource groups must be consistent. The VPCs recorded for the specified resource groups must be consistent.
        self.resource_group_ids = resource_group_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accelerator_type is not None:
            result['AcceleratorType'] = self.accelerator_type

        if self.gputype is not None:
            result['GPUType'] = self.gputype

        if self.node_types is not None:
            result['NodeTypes'] = self.node_types

        if self.quota_id is not None:
            result['QuotaId'] = self.quota_id

        if self.resource_group_ids is not None:
            result['ResourceGroupIds'] = self.resource_group_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AcceleratorType') is not None:
            self.accelerator_type = m.get('AcceleratorType')

        if m.get('GPUType') is not None:
            self.gputype = m.get('GPUType')

        if m.get('NodeTypes') is not None:
            self.node_types = m.get('NodeTypes')

        if m.get('QuotaId') is not None:
            self.quota_id = m.get('QuotaId')

        if m.get('ResourceGroupIds') is not None:
            self.resource_group_ids = m.get('ResourceGroupIds')

        return self

