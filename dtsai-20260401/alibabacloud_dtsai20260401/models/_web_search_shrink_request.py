# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WebSearchShrinkRequest(DaraModel):
    def __init__(
        self,
        agent_name: str = None,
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
        # The maximum number of results to return. Default value: 10. Valid values: 1 to 50.
        self.max_results = max_results
        # The search query statement.
        # 
        # This parameter is required.
        self.query = query
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # Reserved for the system. You do not need to specify this parameter.
        self.reserved_shrink = reserved_shrink
        # The search engine to use. A value of baidu specifies Baidu Search. If this parameter is omitted, the current default search policy of the service is used.
        self.search_engine = search_engine
        # A comma-separated list of domain names. The list can contain up to 100 domain names and be up to 20,480 characters in length. Subdomains are included by default.
        self.url_scope_domains = url_scope_domains
        # The domain name scope mode. Valid values: allowOnly and deny. This parameter must be specified or omitted together with UrlScopeDomains.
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

