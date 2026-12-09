# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bdrc20230808 import models as main_models
from darabonba.model import DaraModel

class ListAgentSkillsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAgentSkillsResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListAgentSkillsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAgentSkillsResponseBodyData(DaraModel):
    def __init__(
        self,
        content: List[main_models.ListAgentSkillsResponseBodyDataContent] = None,
        max_results: int = None,
        next_token: str = None,
        total_count: int = None,
    ):
        # The list of skills.
        self.content = content
        # The page size.
        self.max_results = max_results
        # The pagination token. An empty value indicates that no more data is available.
        self.next_token = next_token
        # The total number of skills.
        self.total_count = total_count

    def validate(self):
        if self.content:
            for v1 in self.content:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Content'] = []
        if self.content is not None:
            for k1 in self.content:
                result['Content'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.content = []
        if m.get('Content') is not None:
            for k1 in m.get('Content'):
                temp_model = main_models.ListAgentSkillsResponseBodyDataContent()
                self.content.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAgentSkillsResponseBodyDataContent(DaraModel):
    def __init__(
        self,
        skill_name: str = None,
        skill_scope: str = None,
    ):
        # The skill name.
        self.skill_name = skill_name
        # The skill scope.
        self.skill_scope = skill_scope

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.skill_name is not None:
            result['SkillName'] = self.skill_name

        if self.skill_scope is not None:
            result['SkillScope'] = self.skill_scope

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SkillName') is not None:
            self.skill_name = m.get('SkillName')

        if m.get('SkillScope') is not None:
            self.skill_scope = m.get('SkillScope')

        return self

