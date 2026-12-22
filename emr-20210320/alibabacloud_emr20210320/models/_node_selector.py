# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class NodeSelector(DaraModel):
    def __init__(
        self,
        node_group_id: str = None,
        node_group_ids: List[str] = None,
        node_group_name: str = None,
        node_group_names: List[str] = None,
        node_group_types: List[str] = None,
        node_names: List[str] = None,
        node_select_type: str = None,
    ):
        # **[Deprecated]** This parameter is deprecated and replaced by the NodeGroupIds parameter.
        self.node_group_id = node_group_id
        # The array of node group IDs.
        self.node_group_ids = node_group_ids
        # **[Deprecated]** This parameter is deprecated and replaced by NodeGroupNames.
        self.node_group_name = node_group_name
        # The array of node group names.
        self.node_group_names = node_group_names
        # The node group types. This parameter takes effect when NodeSelectType is set to NODE_GROUP and the NodeGroupId parameter is empty. Valid values of N: 0 to 10.
        self.node_group_types = node_group_types
        # The list of node names. This parameter takes effect when NodeSelectType is set to NODE.
        self.node_names = node_names
        # The node selection type. Valid values:
        # - CLUSTER: cluster
        # - NODE_GROUP: node group
        # - NODE: node
        # 
        # This parameter is required.
        self.node_select_type = node_select_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_group_id is not None:
            result['NodeGroupId'] = self.node_group_id

        if self.node_group_ids is not None:
            result['NodeGroupIds'] = self.node_group_ids

        if self.node_group_name is not None:
            result['NodeGroupName'] = self.node_group_name

        if self.node_group_names is not None:
            result['NodeGroupNames'] = self.node_group_names

        if self.node_group_types is not None:
            result['NodeGroupTypes'] = self.node_group_types

        if self.node_names is not None:
            result['NodeNames'] = self.node_names

        if self.node_select_type is not None:
            result['NodeSelectType'] = self.node_select_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeGroupId') is not None:
            self.node_group_id = m.get('NodeGroupId')

        if m.get('NodeGroupIds') is not None:
            self.node_group_ids = m.get('NodeGroupIds')

        if m.get('NodeGroupName') is not None:
            self.node_group_name = m.get('NodeGroupName')

        if m.get('NodeGroupNames') is not None:
            self.node_group_names = m.get('NodeGroupNames')

        if m.get('NodeGroupTypes') is not None:
            self.node_group_types = m.get('NodeGroupTypes')

        if m.get('NodeNames') is not None:
            self.node_names = m.get('NodeNames')

        if m.get('NodeSelectType') is not None:
            self.node_select_type = m.get('NodeSelectType')

        return self

