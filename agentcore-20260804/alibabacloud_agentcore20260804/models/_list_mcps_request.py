# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListMcpsRequest(DaraModel):
    def __init__(
        self,
        custom_tag: str = None,
        include_virtual_config: bool = None,
        max_results: int = None,
        name: str = None,
        next_token: str = None,
        official_tag: str = None,
        search_type: str = None,
        type: str = None,
        usage_active: bool = None,
    ):
        # Filters the results by custom tag. The value must exactly match the tag.
        self.custom_tag = custom_tag
        # Specifies whether to return the full configuration of the virtual MCP. Default value: false. If this parameter is set to false, only the revision number, status, source, and number of tools are returned. To obtain the full configuration, call GetMcp or explicitly set this parameter to true.
        self.include_virtual_config = include_virtual_config
        # The maximum number of entries to return per page.
        self.max_results = max_results
        # The MCP service name or service ID. This parameter is used in conjunction with SearchType.
        self.name = name
        # The pagination token for the next page.
        self.next_token = next_token
        # Filters the results by official usage tag.
        self.official_tag = official_tag
        # The name matching mode. This parameter takes effect only when Name is specified. Valid values: accurate (exact match) and blur (fuzzy match). Default value: blur.
        self.search_type = search_type
        # Filters the results by MCP type. If this parameter is not specified, all types are returned.
        self.type = type
        # Specifies whether the service is still subject to the official template usage constraints.
        self.usage_active = usage_active

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_tag is not None:
            result['customTag'] = self.custom_tag

        if self.include_virtual_config is not None:
            result['includeVirtualConfig'] = self.include_virtual_config

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.name is not None:
            result['name'] = self.name

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.official_tag is not None:
            result['officialTag'] = self.official_tag

        if self.search_type is not None:
            result['searchType'] = self.search_type

        if self.type is not None:
            result['type'] = self.type

        if self.usage_active is not None:
            result['usageActive'] = self.usage_active

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customTag') is not None:
            self.custom_tag = m.get('customTag')

        if m.get('includeVirtualConfig') is not None:
            self.include_virtual_config = m.get('includeVirtualConfig')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('officialTag') is not None:
            self.official_tag = m.get('officialTag')

        if m.get('searchType') is not None:
            self.search_type = m.get('searchType')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('usageActive') is not None:
            self.usage_active = m.get('usageActive')

        return self

