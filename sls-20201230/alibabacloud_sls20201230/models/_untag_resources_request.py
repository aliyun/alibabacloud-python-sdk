# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UntagResourcesRequest(DaraModel):
    def __init__(
        self,
        all: bool = None,
        resource_id: List[str] = None,
        resource_type: str = None,
        tags: List[str] = None,
    ):
        # Specifies whether to remove all tags. Default value: false. Valid values:
        # - false: removes only the tags specified in the tags list.
        # - true: removes all tags that are bound to the resource.
        self.all = all
        # The list of resource IDs. You can remove tags from only one resource at a time. Therefore, you can specify only one resource ID.
        # 
        # This parameter is required.
        self.resource_id = resource_id
        # The type of the resource. Valid values:
        # - project: project.
        # - logstore: Logstore.
        # - dashboard: dashboard.
        # - machinegroup: machine group.
        # - logtailconfig: Logtail configuration.
        self.resource_type = resource_type
        # The list of tag keys. When all is set to false, only the tags in this list are removed.
        self.tags = tags

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.all is not None:
            result['all'] = self.all

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        if self.tags is not None:
            result['tags'] = self.tags

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('all') is not None:
            self.all = m.get('all')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        return self

