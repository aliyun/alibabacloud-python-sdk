# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEventMetaCacheValuesRequest(DaraModel):
    def __init__(
        self,
        field_type: str = None,
        key: str = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        workspace: str = None,
    ):
        # The metadata field type to query. Valid values: `label`, `annotation`, and `resource.tag`. Default value: `label`.
        self.field_type = field_type
        # The metadata key name for which to query the value list.
        self.key = key
        # The keyword used for fuzzy matching of metadata values.
        self.keyword = keyword
        # The maximum number of entries to return for a single request. Valid values: 1 to 200. Default value: 100.
        self.max_results = max_results
        # The pagination cursor. Do not specify this parameter for the first request. To query subsequent pages, specify the nextToken value returned in the previous response.
        self.next_token = next_token
        # The workspace ID. If this parameter is not specified, the query is performed across workspaces.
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

        if self.key is not None:
            result['key'] = self.key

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

        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

