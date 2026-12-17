# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class OptimizationProjectSummary(DaraModel):
    def __init__(
        self,
        agent_space_name: str = None,
        create_time: str = None,
        description: str = None,
        display_name: str = None,
        project_id: str = None,
        project_name: str = None,
        region_id: str = None,
        status: str = None,
        summary: Dict[str, Any] = None,
        update_time: str = None,
    ):
        # The name of the associated AgentSpace.
        self.agent_space_name = agent_space_name
        # The creation time.
        self.create_time = create_time
        # The description of the optimization project.
        self.description = description
        # The display name of the optimization project.
        self.display_name = display_name
        # The ID of the optimization project.
        self.project_id = project_id
        # The name of the optimization project.
        self.project_name = project_name
        # The ID of the region where the project is located.
        self.region_id = region_id
        # The status of the optimization project. Projects that can be queried are in the Active state.
        self.status = status
        # The runtime mode, filter scope, and automation summary.
        self.summary = summary
        # The update time.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space_name is not None:
            result['agentSpaceName'] = self.agent_space_name

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.description is not None:
            result['description'] = self.description

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.project_id is not None:
            result['projectId'] = self.project_id

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.status is not None:
            result['status'] = self.status

        if self.summary is not None:
            result['summary'] = self.summary

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpaceName') is not None:
            self.agent_space_name = m.get('agentSpaceName')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('projectId') is not None:
            self.project_id = m.get('projectId')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('summary') is not None:
            self.summary = m.get('summary')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

