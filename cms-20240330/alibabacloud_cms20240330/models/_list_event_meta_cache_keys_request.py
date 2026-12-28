# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEventMetaCacheKeysRequest(DaraModel):
    def __init__(
        self,
        field_type: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        workspace: str = None,
    ):
        # The type of the event metadata field to query. Valid values: `label` (label, default), `annotation` (annotation), and `resource.tag` (resource tag).
        self.field_type = field_type
        # The keyword used for fuzzy matching of key names. If omitted, key names that meet other filter conditions are returned.
        self.keyword = keyword
        # The maximum number of key names to return per page. Valid values: 1 to 200. Default value: 100. If a value greater than 200 is specified, it is treated as 200.
        self.max_results = max_results
        # The pagination cursor. Omit this parameter for the first query. To query the next page, keep the filter conditions consistent and pass the nextToken value from the previous response exactly as it was returned.
        self.next_token = next_token
        # The ID of the workspace to query. If omitted, the query spans across workspaces within the current query scope.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field_type is not None:
            result['fieldType'] = self.field_type

        if self.keyword is not None:
            result['keyword'] = self.keyword

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fieldType') is not None:
            self.field_type = m.get('fieldType')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

