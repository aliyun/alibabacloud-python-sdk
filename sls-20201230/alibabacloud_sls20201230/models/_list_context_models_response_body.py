# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class ListContextModelsResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListContextModelsResponseBodyItems] = None,
        page: int = None,
        size: int = None,
        total: int = None,
    ):
        # The list of context model summaries on the current page, sorted in descending order of update time. If no matches are found or the page number is out of bounds, an empty array [] is returned. The summaries do not include `sources` and `updatedAt`. To obtain complete information, call GetContextModel.
        self.items = items
        # The actual page number that takes effect. If the specified page number is less than 1, it is processed as 1.
        self.page = page
        # The actual page size that takes effect. If the specified value is less than 1, the default value 20 is used. If the specified value is greater than 1000, it is processed as 1000.
        self.size = size
        # The total number of context models that meet the filter conditions. This value is not affected by pagination.
        self.total = total

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.page is not None:
            result['page'] = self.page

        if self.size is not None:
            result['size'] = self.size

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListContextModelsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListContextModelsResponseBodyItems(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
    ):
        # The time when the model was created. The time is in RFC 3339 UTC format, such as 2026-07-09T05:33:37Z.
        self.created_at = created_at
        # The description of the model. The description can be up to 1,024 characters in length. If no description is specified, an empty string "" is returned.
        self.description = description
        # The display name. If no display name is set, an empty string `""` is returned, and the value is not backfilled with `name`. When displaying the name, use `displayName || name` as a fallback.
        self.display_name = display_name
        # The identifier of the context model. The identifier is unique within the same Alibaba Cloud account and cannot be modified after creation. It can be passed as a path parameter to operations such as GetContextModel.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

