# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StartResourceScanRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        resource_arn: str = None,
    ):
        # The name of the analyzer.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The ARN of the resource to scan.
        # 
        # This parameter is required.
        self.resource_arn = resource_arn

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_name is not None:
            result['AnalyzerName'] = self.analyzer_name

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        return self

