# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateWorkspaceRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateWorkspaceRequestBody = None,
        client_token: str = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The request body for creating a workspace.
        self.body = body
        # The client idempotency token.
        self.client_token = client_token
        # The region ID where the workspace is located.
        self.region_id = region_id
        # The resource group to which the workspace belongs. If omitted, the default resource group of the account is used.
        self.resource_group_id = resource_group_id

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CreateWorkspaceRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        return self

class CreateWorkspaceRequestBody(DaraModel):
    def __init__(
        self,
        agent_space: str = None,
        cms_workspace: str = None,
        name: str = None,
        network_configuration: main_models.CreateWorkspaceRequestBodyNetworkConfiguration = None,
        scan_policy: str = None,
        storage_type: str = None,
    ):
        # If specified, the workspace will directly bind to this existing AgentSpace (instead of creating a new one), and its associated CMS workspace is determined by the server-side lookup result, so CmsWorkspace validation is not required in this case. When the workspace is deleted, only the binding is removed and this AgentSpace is not deleted. Must match the current account and region, and the associated CMS workspace must be resolvable via server-side lookup; otherwise, InvalidParameter is returned.
        self.agent_space = agent_space
        # If specified, the workspace will bind to this existing CMS workspace and the platform will not create a new one; when the workspace is deleted, only the binding is removed and this CMS workspace is not deleted. Must match the current account and region; otherwise, InvalidParameter is returned.
        self.cms_workspace = cms_workspace
        # The name of the workspace.
        # 
        # This parameter is required.
        self.name = name
        # The network configuration of the workspace.
        self.network_configuration = network_configuration
        # An optional JSON string for the Workspace Skill security scan policy. When omitted, the existing legacy behavior is maintained.
        self.scan_policy = scan_policy
        # The workspace storage type. PLATFORM indicates platform-managed storage, and PRIVATE indicates user private OSS storage.
        self.storage_type = storage_type

    def validate(self):
        if self.network_configuration:
            self.network_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space is not None:
            result['agentSpace'] = self.agent_space

        if self.cms_workspace is not None:
            result['cmsWorkspace'] = self.cms_workspace

        if self.name is not None:
            result['name'] = self.name

        if self.network_configuration is not None:
            result['networkConfiguration'] = self.network_configuration.to_map()

        if self.scan_policy is not None:
            result['scanPolicy'] = self.scan_policy

        if self.storage_type is not None:
            result['storageType'] = self.storage_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpace') is not None:
            self.agent_space = m.get('agentSpace')

        if m.get('cmsWorkspace') is not None:
            self.cms_workspace = m.get('cmsWorkspace')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('networkConfiguration') is not None:
            temp_model = main_models.CreateWorkspaceRequestBodyNetworkConfiguration()
            self.network_configuration = temp_model.from_map(m.get('networkConfiguration'))

        if m.get('scanPolicy') is not None:
            self.scan_policy = m.get('scanPolicy')

        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')

        return self

class CreateWorkspaceRequestBodyNetworkConfiguration(DaraModel):
    def __init__(
        self,
        private_ingress_enabled: bool = None,
        public_egress_enabled: bool = None,
        public_ingress_enabled: bool = None,
        vpc: main_models.CreateWorkspaceRequestBodyNetworkConfigurationVpc = None,
    ):
        # Whether to enable private network ingress. A VPC must be bound when enabled. Disabled by default when not specified.
        self.private_ingress_enabled = private_ingress_enabled
        # Enabled by default when not specified. Controls only the platform public network egress for the latest version of managed and custom agents; does not control pinned historical versions, model/MCP proxy egress, or the public network egress of the user\"s own VPC.
        self.public_egress_enabled = public_egress_enabled
        # Enabled by default when not specified. When disabled, all Agent Endpoint public network entries in the workspace are closed, and the original public network entries are restored when re-enabled; INNER_DIRECT and user VPC entries are not affected, and collaboration and Element Web entries are not within the scope of control. When set to false, the workspace VPC must be enabled.
        self.public_ingress_enabled = public_ingress_enabled
        # The user VPC network configuration.
        self.vpc = vpc

    def validate(self):
        if self.vpc:
            self.vpc.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.private_ingress_enabled is not None:
            result['privateIngressEnabled'] = self.private_ingress_enabled

        if self.public_egress_enabled is not None:
            result['publicEgressEnabled'] = self.public_egress_enabled

        if self.public_ingress_enabled is not None:
            result['publicIngressEnabled'] = self.public_ingress_enabled

        if self.vpc is not None:
            result['vpc'] = self.vpc.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('privateIngressEnabled') is not None:
            self.private_ingress_enabled = m.get('privateIngressEnabled')

        if m.get('publicEgressEnabled') is not None:
            self.public_egress_enabled = m.get('publicEgressEnabled')

        if m.get('publicIngressEnabled') is not None:
            self.public_ingress_enabled = m.get('publicIngressEnabled')

        if m.get('vpc') is not None:
            temp_model = main_models.CreateWorkspaceRequestBodyNetworkConfigurationVpc()
            self.vpc = temp_model.from_map(m.get('vpc'))

        return self

class CreateWorkspaceRequestBodyNetworkConfigurationVpc(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
    ):
        # Whether to enable the VPC network.
        self.enabled = enabled
        # The list of vSwitch IDs. At least one vSwitch is required when VPC network is enabled, and all vSwitches must belong to the VPC specified by VpcId.
        self.v_switch_ids = v_switch_ids
        # The user VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.v_switch_ids is not None:
            result['vSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('vSwitchIds') is not None:
            self.v_switch_ids = m.get('vSwitchIds')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

