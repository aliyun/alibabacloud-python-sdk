# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIcebergNamespaceDetailsRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        namespace_name_pattern: str = None,
        page_token: str = None,
    ):
        # The page size.
        # Default value:
        # 	1000
        # Maximum value:
        # 	1000
        self.max_results = max_results
        # The SQL-style right fuzzy match pattern for databases. The percent sign (%) is supported.
        self.namespace_name_pattern = namespace_name_pattern
        # The pagination token used to retrieve the next page of results. If no token is provided in the response, pass an empty string ("") or an empty character (\"\").
        self.page_token = page_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.namespace_name_pattern is not None:
            result['namespaceNamePattern'] = self.namespace_name_pattern

        if self.page_token is not None:
            result['pageToken'] = self.page_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('namespaceNamePattern') is not None:
            self.namespace_name_pattern = m.get('namespaceNamePattern')

        if m.get('pageToken') is not None:
            self.page_token = m.get('pageToken')

        return self

