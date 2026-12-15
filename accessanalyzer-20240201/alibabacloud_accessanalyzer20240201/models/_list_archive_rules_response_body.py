# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class ListArchiveRulesResponseBody(DaraModel):
    def __init__(
        self,
        archive_rules: List[main_models.ListArchiveRulesResponseBodyArchiveRules] = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of archive rules.
        self.archive_rules = archive_rules
        # The pagination token.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.archive_rules:
            for v1 in self.archive_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ArchiveRules'] = []
        if self.archive_rules is not None:
            for k1 in self.archive_rules:
                result['ArchiveRules'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.archive_rules = []
        if m.get('ArchiveRules') is not None:
            for k1 in m.get('ArchiveRules'):
                temp_model = main_models.ListArchiveRulesResponseBodyArchiveRules()
                self.archive_rules.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListArchiveRulesResponseBodyArchiveRules(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        filter: List[main_models.ListArchiveRulesResponseBodyArchiveRulesFilter] = None,
        rule_name: str = None,
        updated_time: str = None,
    ):
        # The time when the archive rule was created. The time is in ISO 8601 format in UTC.
        self.created_time = created_time
        # The list of filter conditions for the rule.
        self.filter = filter
        # The name of the archive rule.
        self.rule_name = rule_name
        # The time when the archive rule was last updated. The time is in ISO 8601 format in UTC.
        self.updated_time = updated_time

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
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        result['Filter'] = []
        if self.filter is not None:
            for k1 in self.filter:
                result['Filter'].append(k1.to_map() if k1 else None)

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.updated_time is not None:
            result['UpdatedTime'] = self.updated_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        self.filter = []
        if m.get('Filter') is not None:
            for k1 in m.get('Filter'):
                temp_model = main_models.ListArchiveRulesResponseBodyArchiveRulesFilter()
                self.filter.append(temp_model.from_map(k1))

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('UpdatedTime') is not None:
            self.updated_time = m.get('UpdatedTime')

        return self

class ListArchiveRulesResponseBodyArchiveRulesFilter(DaraModel):
    def __init__(
        self,
        key: str = None,
        match_type: str = None,
        values: List[str] = None,
    ):
        # The field name of the filter condition.
        self.key = key
        # The match type.
        self.match_type = match_type
        # The list of values for the filter condition.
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

