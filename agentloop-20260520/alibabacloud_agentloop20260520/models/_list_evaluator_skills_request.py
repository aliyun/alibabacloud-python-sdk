# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEvaluatorSkillsRequest(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        evaluator_version: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The name of the AgentSpace.
        # 
        # This parameter is required.
        self.agent_space = agent_space
        # The version number of the custom evaluator for which to query the skill list. If omitted, the latestVersion of the evaluator is used.
        self.evaluator_version = evaluator_version
        # The maximum number of items per page.
        self.max_results = max_results
        # The pagination token for the next page.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.evaluator_version is not None:
            result['evaluatorVersion'] = self.evaluator_version

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('evaluatorVersion') is not None:
            self.evaluator_version = m.get('evaluatorVersion')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        return self

