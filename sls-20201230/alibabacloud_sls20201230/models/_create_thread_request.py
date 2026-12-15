# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class CreateThreadRequest(DaraModel):
    def __init__(
        self,
        attributes: Dict[str, str] = None,
        title: str = None,
        variables: main_models.CreateThreadRequestVariables = None,
    ):
        # The custom attributes of the thread. Both keys and values are strings. You can use them to tag the thread or carry business context.
        self.attributes = attributes
        # The thread title. You do not need to specify this parameter during creation. The service automatically generates and maintains the thread title based on the conversation content. To customize the title, call UpdateThread after the thread is created.
        self.title = title
        # The context variables of the thread, which are used to restrict the thread to the specified Simple Log Service resources.
        self.variables = variables

    def validate(self):
        if self.variables:
            self.variables.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attributes is not None:
            result['attributes'] = self.attributes

        if self.title is not None:
            result['title'] = self.title

        if self.variables is not None:
            result['variables'] = self.variables.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('variables') is not None:
            temp_model = main_models.CreateThreadRequestVariables()
            self.variables = temp_model.from_map(m.get('variables'))

        return self

class CreateThreadRequestVariables(DaraModel):
    def __init__(
        self,
        project: str = None,
        workspace: str = None,
    ):
        # The name of the Simple Log Service project associated with the thread.
        self.project = project
        # The name of the workspace associated with the thread.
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

