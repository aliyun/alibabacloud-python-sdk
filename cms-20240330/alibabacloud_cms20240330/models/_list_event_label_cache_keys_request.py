# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEventLabelCacheKeysRequest(DaraModel):
    def __init__(
        self,
        key: str = None,
        max_results: int = None,
        workspace: str = None,
    ):
        # The tag key.
        self.key = key
        # The maximum number of results to return per page.
        self.max_results = max_results
        # The workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

