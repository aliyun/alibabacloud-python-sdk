# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PrecheckResourceCountShrinkRequest(DaraModel):
    def __init__(
        self,
        resource_type: str = None,
        tag_resource_matchers_shrink: str = None,
    ):
        # The resource type. Optional. If not specified, no restriction is applied to the resource type.
        self.resource_type = resource_type
        # The tag resource matchers. Required. The list of rules used to match resources by tag. Each rule includes a key (the tag key), an operator (supports EQUAL for exact match of the tag key and value, KEY_EXIST for the existence of the tag key, and KEY_EXIST_NOT_EQUAL for the existence of the tag key with a mismatched value), and values (the list of tag values).
        # 
        # This parameter is required.
        self.tag_resource_matchers_shrink = tag_resource_matchers_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.tag_resource_matchers_shrink is not None:
            result['TagResourceMatchers'] = self.tag_resource_matchers_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('TagResourceMatchers') is not None:
            self.tag_resource_matchers_shrink = m.get('TagResourceMatchers')

        return self

