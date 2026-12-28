# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTagValuesRequest(DaraModel):
    def __init__(
        self,
        category: str = None,
        key: str = None,
        max_results: int = None,
        next_token: str = None,
        resource_type: str = None,
    ):
        # The tag category used for filtering. Valid values:
        # - all: All tags.
        # - custom: Custom tags.
        # - system: System tags.
        # Default value: all.
        self.category = category
        # The tag key for which to list values.
        # 
        # This parameter is required.
        self.key = key
        # The maximum number of tag values to return per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The pagination token. This parameter is optional for the first query. To query the next page, pass the nextToken value from the previous response as is, and keep the resourceType, key, and category parameters unchanged.
        self.next_token = next_token
        # The resource type for which to query tag values, such as Workspace.
        # 
        # This parameter is required.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['category'] = self.category

        if self.key is not None:
            result['key'] = self.key

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('category') is not None:
            self.category = m.get('category')

        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        return self

