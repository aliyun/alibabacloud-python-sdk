# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDataAgentThemeRequest(DaraModel):
    def __init__(
        self,
        category: str = None,
        max_results: int = None,
        next_token: str = None,
        page_number: int = None,
        page_size: int = None,
        theme_from: str = None,
        theme_type: str = None,
        workspace_id: str = None,
    ):
        # The common scenarios, such as report or infographic.
        self.category = category
        # **[Not supported]** The page size. Maximum value: 100.
        self.max_results = max_results
        # **[Not supported]** The pagination token for the next query. Valid values:
        # 
        # - If **NextToken** is empty, no subsequent query is available.
        # - If **NextToken** returns a value, the value is the token used to start the next query.
        self.next_token = next_token
        # The current page number.
        self.page_number = page_number
        # The page size.
        self.page_size = page_size
        # The source. Valid values: system, custom, and derived.
        self.theme_from = theme_from
        # The theme stage. Valid values: design (design.md only) and template (complete and renderable).
        self.theme_type = theme_type
        # The workspace context. If this parameter is left empty or set to personal, the personal workspace is queried. To query a specific collaborative workspace, specify its ID.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.theme_from is not None:
            result['ThemeFrom'] = self.theme_from

        if self.theme_type is not None:
            result['ThemeType'] = self.theme_type

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ThemeFrom') is not None:
            self.theme_from = m.get('ThemeFrom')

        if m.get('ThemeType') is not None:
            self.theme_type = m.get('ThemeType')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

