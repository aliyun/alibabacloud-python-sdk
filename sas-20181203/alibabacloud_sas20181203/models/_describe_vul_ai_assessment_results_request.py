# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeVulAiAssessmentResultsRequest(DaraModel):
    def __init__(
        self,
        rule_name_list: List[str] = None,
        type_list: List[str] = None,
    ):
        # The list of vulnerability names.
        self.rule_name_list = rule_name_list
        # The list of vulnerability types.
        self.type_list = type_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.rule_name_list is not None:
            result['RuleNameList'] = self.rule_name_list

        if self.type_list is not None:
            result['TypeList'] = self.type_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RuleNameList') is not None:
            self.rule_name_list = m.get('RuleNameList')

        if m.get('TypeList') is not None:
            self.type_list = m.get('TypeList')

        return self

