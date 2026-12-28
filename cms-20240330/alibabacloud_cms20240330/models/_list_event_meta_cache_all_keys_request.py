# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEventMetaCacheAllKeysRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        workspace: str = None,
    ):
        # The keyword used to filter cache keys by name. You can specify a partial key name.
        self.keyword = keyword
        # The maximum number of cache keys to return for each type. Default value: 100. If you specify a value greater than 200, the value is treated as 200.
        self.max_results = max_results
        # The pagination token. This operation ignores the specified token. You can omit this parameter when you call the operation.
        self.next_token = next_token
        # The workspace identity. If specified, cache keys are filtered exactly by this identity. If omitted, a conditional query is performed based on other conditions.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

