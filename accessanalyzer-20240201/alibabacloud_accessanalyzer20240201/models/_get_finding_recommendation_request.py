# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFindingRecommendationRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        finding_id: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The analyzer name.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The ID of the finding.
        # 
        # This parameter is required.
        self.finding_id = finding_id
        # The maximum number of governance recommendations to return in a single request.
        self.max_results = max_results
        # The pagination token for the next page of data. If this parameter is empty, the first page is returned.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_name is not None:
            result['AnalyzerName'] = self.analyzer_name

        if self.finding_id is not None:
            result['FindingId'] = self.finding_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        if m.get('FindingId') is not None:
            self.finding_id = m.get('FindingId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

