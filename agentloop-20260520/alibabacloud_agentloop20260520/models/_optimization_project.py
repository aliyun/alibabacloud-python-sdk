# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class OptimizationProject(DaraModel):
    def __init__(
        self,
        agent_space_name: str = None,
        config: Dict[str, Any] = None,
        create_time: str = None,
        description: str = None,
        display_name: str = None,
        project_id: str = None,
        project_name: str = None,
        region_id: str = None,
        resources: List[main_models.OptimizationProjectResource] = None,
        status: str = None,
        summary: Dict[str, Any] = None,
        update_time: str = None,
    ):
        # The name of the associated AgentSpace.
        self.agent_space_name = agent_space_name
        # The project configuration, including the trajectoryFilter object.
        self.config = config
        # The creation time.
        self.create_time = create_time
        # The optimization project description.
        self.description = description
        # The optimization project display name.
        self.display_name = display_name
        # The optimization project ID.
        self.project_id = project_id
        # The optimization project name.
        self.project_name = project_name
        # The region where the project is located.
        self.region_id = region_id
        # The directly associated resources.
        self.resources = resources
        # Projects that can be queried are in the Active state.
        self.status = status
        # The execution mode, filter scope, and automated summary.
        self.summary = summary
        # The update time.
        self.update_time = update_time

    def validate(self):
        if self.resources:
            for v1 in self.resources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space_name is not None:
            result['agentSpaceName'] = self.agent_space_name

        if self.config is not None:
            result['config'] = self.config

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

        result['resources'] = []
        if self.resources is not None:
            for k1 in self.resources:
                result['resources'].append(k1.to_map() if k1 else None)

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

        if m.get('config') is not None:
            self.config = m.get('config')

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

        self.resources = []
        if m.get('resources') is not None:
            for k1 in m.get('resources'):
                temp_model = main_models.OptimizationProjectResource()
                self.resources.append(temp_model.from_map(k1))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('summary') is not None:
            self.summary = m.get('summary')

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

