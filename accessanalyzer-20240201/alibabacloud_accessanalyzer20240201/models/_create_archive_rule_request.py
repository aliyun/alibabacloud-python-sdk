# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class CreateArchiveRuleRequest(DaraModel):
    def __init__(
        self,
        analyzer_name: str = None,
        filter: List[main_models.CreateArchiveRuleRequestFilter] = None,
        rule_name: str = None,
    ):
        # The name of the analyzer.
        # 
        # This parameter is required.
        self.analyzer_name = analyzer_name
        # The list of filter conditions.
        # 
        # This parameter is required.
        self.filter = filter
        # The name of the archive rule.
        # 
        # This parameter is required.
        self.rule_name = rule_name

    def validate(self):
        if self.filter:
            for v1 in self.filter:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzer_name is not None:
            result['AnalyzerName'] = self.analyzer_name

        result['Filter'] = []
        if self.filter is not None:
            for k1 in self.filter:
                result['Filter'].append(k1.to_map() if k1 else None)

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzerName') is not None:
            self.analyzer_name = m.get('AnalyzerName')

        self.filter = []
        if m.get('Filter') is not None:
            for k1 in m.get('Filter'):
                temp_model = main_models.CreateArchiveRuleRequestFilter()
                self.filter.append(temp_model.from_map(k1))

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        return self

class CreateArchiveRuleRequestFilter(DaraModel):
    def __init__(
        self,
        key: str = None,
        match_type: str = None,
        values: List[str] = None,
    ):
        # The key used for filtering.
        # 
        # This parameter is required.
        self.key = key
        # The match type.
        # 
        # This parameter is required.
        self.match_type = match_type
        # The list of match values. Each filter supports a maximum of 20 values. This parameter is not required when MatchType is set to Exists.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.match_type is not None:
            result['MatchType'] = self.match_type

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('MatchType') is not None:
            self.match_type = m.get('MatchType')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

