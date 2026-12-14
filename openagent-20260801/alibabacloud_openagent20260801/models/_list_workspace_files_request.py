# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListWorkspaceFilesRequest(DaraModel):
    def __init__(
        self,
        max_results: str = None,
        next_token: str = None,
        prefix: str = None,
        type: str = None,
    ):
        # The maximum number of entries to return on a single page. Valid values: a positive integer. Default value: 20. Maximum value: 100.
        self.max_results = max_results
        # The pagination cursor. Do not specify this parameter for the first query. For subsequent queries, pass the nextToken value returned in the response of the previous page.
        self.next_token = next_token
        # Filters files by the relative path prefix in the workspace. If you do not specify this parameter, files in all paths are returned.
        self.prefix = prefix
        # Filters files by category. Valid values: source (uploaded input files) and artifact (generated artifact files). If you do not specify this parameter, all files are returned.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.prefix is not None:
            result['prefix'] = self.prefix

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('prefix') is not None:
            self.prefix = m.get('prefix')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

