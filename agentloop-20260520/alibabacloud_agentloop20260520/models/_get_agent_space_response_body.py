# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class GetAgentSpaceResponseBody(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        cms_workspace: str = None,
        cms_workspace_bind_type: str = None,
        create_time: str = None,
        description: str = None,
        mse_namespace: main_models.GetAgentSpaceResponseBodyMseNamespace = None,
        region_id: str = None,
        request_id: str = None,
        resource_group_id: str = None,
        sls_project: str = None,
        tags: List[main_models.GetAgentSpaceResponseBodyTags] = None,
        update_time: str = None,
    ):
        # The name of the AgentSpace.
        self.agent_space = agent_space
        # The CMS workspace.
        self.cms_workspace = cms_workspace
        # The binding type of the CloudMonitor 2.0 workspace.
        self.cms_workspace_bind_type = cms_workspace_bind_type
        # The creation time.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.create_time = create_time
        # The description.
        self.description = description
        # The MSE namespace.
        self.mse_namespace = mse_namespace
        # The region ID.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The name of the Simple Log Service project.
        self.sls_project = sls_project
        # The complete standard tags of the active AgentSpace in the current region. An empty array is returned if it is confirmed that no tags exist. This field is omitted if the AgentSpace is not active or the tags cannot be determined. The omission of this field does not indicate that no tags exist.
        self.tags = tags
        # The update time.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ssZ
        self.update_time = update_time

    def validate(self):
        if self.mse_namespace:
            self.mse_namespace.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.cms_workspace is not None:
            result['cmsWorkspace'] = self.cms_workspace

        if self.cms_workspace_bind_type is not None:
            result['cmsWorkspaceBindType'] = self.cms_workspace_bind_type

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.description is not None:
            result['description'] = self.description

        if self.mse_namespace is not None:
            result['mseNamespace'] = self.mse_namespace.to_map()

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.sls_project is not None:
            result['slsProject'] = self.sls_project

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.update_time is not None:
            result['updateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('cmsWorkspace') is not None:
            self.cms_workspace = m.get('cmsWorkspace')

        if m.get('cmsWorkspaceBindType') is not None:
            self.cms_workspace_bind_type = m.get('cmsWorkspaceBindType')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('mseNamespace') is not None:
            temp_model = main_models.GetAgentSpaceResponseBodyMseNamespace()
            self.mse_namespace = temp_model.from_map(m.get('mseNamespace'))

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('slsProject') is not None:
            self.sls_project = m.get('slsProject')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.GetAgentSpaceResponseBodyTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('updateTime') is not None:
            self.update_time = m.get('updateTime')

        return self

class GetAgentSpaceResponseBodyTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value, which can be an empty string.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

class GetAgentSpaceResponseBodyMseNamespace(DaraModel):
    def __init__(
        self,
        bind_type: str = None,
        namespace_id: str = None,
        namespace_name: str = None,
    ):
        # The attach type of the MSE namespace. AutoCreated indicates automatic creation by AgentLoop. UserSelected indicates that an existing namespace is selected and attached when the AgentSpace is created.
        self.bind_type = bind_type
        # The ID of the MSE namespace.
        self.namespace_id = namespace_id
        # The name of the MSE namespace.
        self.namespace_name = namespace_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_type is not None:
            result['bindType'] = self.bind_type

        if self.namespace_id is not None:
            result['namespaceId'] = self.namespace_id

        if self.namespace_name is not None:
            result['namespaceName'] = self.namespace_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindType') is not None:
            self.bind_type = m.get('bindType')

        if m.get('namespaceId') is not None:
            self.namespace_id = m.get('namespaceId')

        if m.get('namespaceName') is not None:
            self.namespace_name = m.get('namespaceName')

        return self

