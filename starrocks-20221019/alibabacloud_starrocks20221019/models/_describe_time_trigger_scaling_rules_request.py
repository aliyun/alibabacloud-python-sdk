# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeTimeTriggerScalingRulesRequest(DaraModel):
    def __init__(
        self,
        node_group_id: str = None,
        instance_id: str = None,
        preview_rule: str = None,
        schema_version: int = None,
    ):
        # The ID of the compute group.
        self.node_group_id = node_group_id
        # The ID of the cluster instance.
        self.instance_id = instance_id
        # The JSON string of the TIME rule to preview. When previewing the rule, you must also specify the instanceId, NodeGroupId, and the schemaVersion that supports the rule.
        self.preview_rule = preview_rule
        # The protocol version of the scheduled scaling rule.
        self.schema_version = schema_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_group_id is not None:
            result['NodeGroupId'] = self.node_group_id

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.preview_rule is not None:
            result['previewRule'] = self.preview_rule

        if self.schema_version is not None:
            result['schemaVersion'] = self.schema_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeGroupId') is not None:
            self.node_group_id = m.get('NodeGroupId')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('previewRule') is not None:
            self.preview_rule = m.get('previewRule')

        if m.get('schemaVersion') is not None:
            self.schema_version = m.get('schemaVersion')

        return self

