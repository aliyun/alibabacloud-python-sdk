# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListContextModelsRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        name: str = None,
        page: int = None,
        project_name: str = None,
        size: int = None,
    ):
        # The keyword used for fuzzy filtering. This parameter matches the name, display name, and description.
        self.keyword = keyword
        # The keyword used for fuzzy filtering by name. This parameter matches only the name and does not match the description. It can be combined with the keyword parameter.
        self.name = name
        # The page number. The value starts from 1.
        self.page = page
        # Queries by reference relationship. Only ContextModel resources that reference the specified project in `sources` are returned. This parameter is used to check which ContextModel resources reference a specific project. **The value must be the full project name and is processed by exact match without fuzzy matching.** For example, if you specify `order-prod`, models that only reference `order-prod-canary` are not returned. The value must be a valid project name. Otherwise, a 400 error is returned.
        self.project_name = project_name
        # The number of ContextModel resources to return on each page. Valid values: 1 to 1000.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.name is not None:
            result['name'] = self.name

        if self.page is not None:
            result['page'] = self.page

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.size is not None:
            result['size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('size') is not None:
            self.size = m.get('size')

        return self

