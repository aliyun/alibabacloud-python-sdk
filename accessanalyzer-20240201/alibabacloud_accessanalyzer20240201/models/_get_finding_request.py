# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFindingRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        finding_id: str = None,
    ):
        # The name of the analyzer to which the finding belongs.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The ID of the finding.
        # 
        # This parameter is required.
        self.finding_id = finding_id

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        if m.get('FindingId') is not None:
            self.finding_id = m.get('FindingId')

        return self

