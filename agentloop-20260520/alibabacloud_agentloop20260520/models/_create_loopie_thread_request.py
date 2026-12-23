# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class CreateLoopieThreadRequest(DaraModel):
    def __init__(
        self,
        agentspace: str = None,
        attributes: Dict[str, str] = None,
        title: str = None,
        variables: main_models.CreateLoopieThreadRequestVariables = None,
    ):
        # **[Deprecated]** This parameter does not take effect. Specify the AgentSpace to which the session belongs by using attributes.agentspace.
        self.agentspace = agentspace
        # The attributes of the session. For a global assistant session, you must set agentspace to the name of the AgentSpace, entry_type to global_assistant, and business_region to the ID of the region where your business is located.
        self.attributes = attributes
        # The title of the session, which helps identify the session in the session list.
        self.title = title
        # Optional. The workspace and Simple Log Service project associated with the session. You do not need to specify this parameter when you use the global assistant.
        self.variables = variables

    def validate(self):
        if self.variables:
            self.variables.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agentspace is not None:
            result['agentspace'] = self.agentspace

        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.title is not None:
            result['title'] = self.title

        if self.variables is not None:
            result['variables'] = self.variables.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentspace') is not None:
            self.agentspace = m.get('agentspace')

        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('variables') is not None:
            temp_model = main_models.CreateLoopieThreadRequestVariables()
            self.variables = temp_model.from_map(m.get('variables'))

        return self

class CreateLoopieThreadRequestVariables(DaraModel):
    def __init__(
        self,
        project: str = None,
        workspace: str = None,
    ):
        # The name of the Simple Log Service project.
        self.project = project
        # The name of the workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project is not None:
            result['project'] = self.project

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

