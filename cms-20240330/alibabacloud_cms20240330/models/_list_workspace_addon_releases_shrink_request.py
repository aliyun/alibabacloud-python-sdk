# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListWorkspaceAddonReleasesShrinkRequest(DaraModel):
    def __init__(
        self,
        addon_name_shrink: str = None,
        env_type: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The list of add-on names to query. You can specify 1 to 50 unique names.
        # 
        # This parameter is required.
        self.addon_name_shrink = addon_name_shrink
        # The environment type. You can specify only one environment type per query. All returned releases belong to this environment type.
        # 
        # This parameter is required.
        self.env_type = env_type
        # The maximum number of releases to return on each page. If this parameter is omitted or set to 0, the default value 100 is used. The maximum value is 1000.
        self.max_results = max_results
        # The pagination token. Do not specify this parameter for the first request. For subsequent requests, use the nextToken value returned from the previous page. An empty response indicates that no more pages are available. The example only shows the format. Do not construct the token manually.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.addon_name_shrink is not None:
            result['addonName'] = self.addon_name_shrink

        if self.env_type is not None:
            result['envType'] = self.env_type

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addonName') is not None:
            self.addon_name_shrink = m.get('addonName')

        if m.get('envType') is not None:
            self.env_type = m.get('envType')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

