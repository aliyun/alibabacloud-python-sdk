# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UntagResourcesRequest(DaraModel):
    def __init__(
        self,
        all: bool = None,
        resource_ids: str = None,
        resource_type: str = None,
        tag_keys: str = None,
        body: str = None,
    ):
        # Specifies whether to delete all tags. Default value: **false**. This parameter takes effect only when **TagKeys** is empty.
        self.all = all
        # The list of resources to delete.
        self.resource_ids = resource_ids
        # The resource type. Set the value to **INSTANCE**.
        self.resource_type = resource_type
        # The list of tags to delete. You can specify up to 20 tags.
        self.tag_keys = tag_keys
        # This operation uses the ResourceIds, ResourceType, TagKeys, and All query parameters to delete tags. You do not need to specify the body parameter.
        self.body = body

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.all is not None:
            result['All'] = self.all

        if self.resource_ids is not None:
            result['ResourceIds'] = self.resource_ids

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.tag_keys is not None:
            result['TagKeys'] = self.tag_keys

        if self.body is not None:
            result['body'] = self.body

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('All') is not None:
            self.all = m.get('All')

        if m.get('ResourceIds') is not None:
            self.resource_ids = m.get('ResourceIds')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('TagKeys') is not None:
            self.tag_keys = m.get('TagKeys')

        if m.get('body') is not None:
            self.body = m.get('body')

        return self

