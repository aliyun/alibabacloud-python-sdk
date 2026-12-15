# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WebSearchShrinkRequest(DaraModel):
    def __init__(
        self,
        agent_name: str = None,
        include_original_url: bool = None,
        include_screenshot: bool = None,
        max_results: int = None,
        query: str = None,
        region_id: str = None,
        reserved_shrink: str = None,
        search_engine: str = None,
        url_scope_domains: str = None,
        url_scope_mode: str = None,
    ):
        # The name of the agent.
        self.agent_name = agent_name
        # Specifies whether to return the original URLs of the search results on the search page. Default value: false. Currently, only Baidu search is supported. When set to true, the original URLs are returned in OriginalUrl if provided by the search engine.
        self.include_original_url = include_original_url
        # Specifies whether to return screenshots of the search engine result pages. Default value: false. When set to true, you must use an engine that is available in the current region and supports screenshots. If the search is successful, the screenshots are returned in SearchPageScreenshots.
        self.include_screenshot = include_screenshot
        # The maximum number of results to return. Default value: 10. Valid values: 1 to 50.
        self.max_results = max_results
        # The search query statement.
        # 
        # This parameter is required.
        self.query = query
        # The region ID. Supported regions include China North 2 (Beijing, `cn-beijing`) and Hong Kong (China) (`cn-hongkong`).
        # 
        # This parameter is required.
        self.region_id = region_id
        # This parameter is reserved. You do not need to specify it.
        self.reserved_shrink = reserved_shrink
        # Specifies the search engine. Valid values vary by region. If this parameter is omitted, the default search policy of the current region is used.
        self.search_engine = search_engine
        # A comma-separated list of domain names. The list can contain up to 100 domain names and up to 20,480 characters in total. Subdomains are included by default.
        self.url_scope_domains = url_scope_domains
        # The domain name scope mode. Valid values: allowOnly and deny. This parameter and UrlScopeDomains must be both omitted or both specified.
        self.url_scope_mode = url_scope_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_name is not None:
            result['AgentName'] = self.agent_name

        if self.include_original_url is not None:
            result['IncludeOriginalUrl'] = self.include_original_url

        if self.include_screenshot is not None:
            result['IncludeScreenshot'] = self.include_screenshot

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.query is not None:
            result['Query'] = self.query

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.reserved_shrink is not None:
            result['Reserved'] = self.reserved_shrink

        if self.search_engine is not None:
            result['SearchEngine'] = self.search_engine

        if self.url_scope_domains is not None:
            result['UrlScopeDomains'] = self.url_scope_domains

        if self.url_scope_mode is not None:
            result['UrlScopeMode'] = self.url_scope_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentName') is not None:
            self.agent_name = m.get('AgentName')

        if m.get('IncludeOriginalUrl') is not None:
            self.include_original_url = m.get('IncludeOriginalUrl')

        if m.get('IncludeScreenshot') is not None:
            self.include_screenshot = m.get('IncludeScreenshot')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Reserved') is not None:
            self.reserved_shrink = m.get('Reserved')

        if m.get('SearchEngine') is not None:
            self.search_engine = m.get('SearchEngine')

        if m.get('UrlScopeDomains') is not None:
            self.url_scope_domains = m.get('UrlScopeDomains')

        if m.get('UrlScopeMode') is not None:
            self.url_scope_mode = m.get('UrlScopeMode')

        return self

