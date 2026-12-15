# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteArchiveRuleRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        rule_name: str = None,
    ):
        # The name of the analyzer.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The name of the archive rule.
        # 
        # This parameter is required.
        self.rule_name = rule_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_name is not None:
            result['AnalyzerName'] = self.analyzer_name

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        return self

