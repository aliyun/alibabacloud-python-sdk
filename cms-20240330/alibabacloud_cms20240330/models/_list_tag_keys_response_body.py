# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListTagKeysResponseBody(DaraModel):
    def __init__(
        self,
        keys: List[main_models.ListTagKeysResponseBodyKeys] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The list of tag key information.
        self.keys = keys
        # The maximum number of results returned per page for the current query.
        self.max_results = max_results
        # The pagination token for the next page. Use this value as the nextToken in subsequent requests. An empty string indicates that no more results are available.
        self.next_token = next_token

    def validate(self):
        if self.keys:
            for v1 in self.keys:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['keys'] = []
        if self.keys is not None:
            for k1 in self.keys:
                result['keys'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.keys = []
        if m.get('keys') is not None:
            for k1 in m.get('keys'):
                temp_model = main_models.ListTagKeysResponseBodyKeys()
                self.keys.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

class ListTagKeysResponseBodyKeys(DaraModel):
    def __init__(
        self,
        category: str = None,
        key: str = None,
    ):
        # The tag category. Valid values: custom (custom tags) and system (system tags).
        self.category = category
        # The tag key.
        self.key = key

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('category') is not None:
            self.category = m.get('category')

        if m.get('key') is not None:
            self.key = m.get('key')

        return self

