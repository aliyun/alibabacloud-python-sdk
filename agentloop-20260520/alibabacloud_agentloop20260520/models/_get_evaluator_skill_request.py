# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetEvaluatorSkillRequest(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        evaluator_version: str = None,
        version: str = None,
    ):
        # The name of the AgentSpace.
        # 
        # This parameter is required.
        self.agent_space = agent_space
        # The version number of the custom evaluator to which the skill to query belongs. If omitted, the latestVersion of the evaluator is used. The revision number of the skill itself is specified by version.
        self.evaluator_version = evaluator_version
        # The version of the skill.
        self.version = version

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

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('evaluatorVersion') is not None:
            self.evaluator_version = m.get('evaluatorVersion')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

