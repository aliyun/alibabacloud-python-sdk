# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAnalyzedResourcesRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        max_results: int = None,
        next_token: str = None,
        resource_type: str = None,
    ):
        # The analyzer name.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The maximum resource count to return in a single request.
        self.max_results = max_results
        # The pagination token. Leave this parameter empty for the first request. For subsequent requests, use the NextToken value returned in the previous response.
        self.next_token = next_token
        # The resource type supported by the analyzer. You can use this parameter to filter resources by type.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_name is not None:
            result['AnalyzerName'] = self.analyzer_name

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        return self

