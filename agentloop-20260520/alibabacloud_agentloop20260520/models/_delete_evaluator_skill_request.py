# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteEvaluatorSkillRequest(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        evaluator_version: str = None,
    ):
        # The name of the AgentSpace.
        # 
        # This parameter is required.
        self.agent_space = agent_space
        # The target evaluator version for deleting the skill. If omitted, the latestVersion of the evaluator is used.
        self.evaluator_version = evaluator_version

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('evaluatorVersion') is not None:
            self.evaluator_version = m.get('evaluatorVersion')

        return self

