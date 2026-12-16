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
        # The ID of the region where the workspace is located.
        self.region_id = region_id
        # Specifies the resource group to which the workspace belongs when it is created. If this parameter is omitted, the default resource group of the account is used.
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
        # The name of the existing AgentSpace of the user. If this parameter is specified, the workspace is directly bound to the AgentSpace without creating a new one. The CloudMonitor workspace to which the AgentSpace belongs is subject to the server-side reverse lookup result, and the CmsWorkspace parameter does not need to be verified. When the workspace is deleted, it is only unbound, and the AgentSpace is not deleted. The AgentSpace must match the current account and region, and the associated CloudMonitor workspace must be obtained through reverse lookup. Otherwise, InvalidParameter is returned.
        self.agent_space = agent_space
        # The name of the existing CloudMonitor workspace of the user. If this parameter is specified, the workspace is bound to the CloudMonitor workspace, and the platform does not create a new one. When the workspace is deleted, it is only unbound, and the CloudMonitor workspace is not deleted. The CloudMonitor workspace must match the current account and region. Otherwise, InvalidParameter is returned.
        self.cms_workspace = cms_workspace
        # The name of the workspace.
        # 
        # This parameter is required.
        self.name = name
        # The network configuration of the workspace.
        self.network_configuration = network_configuration
        # The optional JSON string of the workspace skill security scan policy. If this parameter is omitted, the existing compatibility behavior is maintained.
        self.scan_policy = scan_policy
        # The storage type of the workspace. PLATFORM indicates platform-managed storage, and PRIVATE indicates user-owned private Object Storage Service (OSS) storage.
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
        # Specifies whether to enable private network ingress access. If this parameter is set to true, a VPC must be bound. If this parameter is not specified, the default value is false.
        self.private_ingress_enabled = private_ingress_enabled
        # Specifies whether to allow public network egress access from the platform. If this parameter is not specified, the default value is true. This parameter only controls whether the latest versions of managed and custom agents use the public network egress of the platform. It does not control fixed historical versions, model or MCP proxy egress, or the public network egress of the user VPC.
        self.public_egress_enabled = public_egress_enabled
        # Specifies whether to allow public network ingress access. If this parameter is not specified, the default value is true. If this parameter is set to false, the public network entrances of all agent endpoints in the workspace are closed. If this parameter is set to true again, the original public network entrances are restored. INNER_DIRECT and user VPC entrances are not affected. Collaboration and Element Web entrances are not controlled by this parameter. If this parameter is set to false, the workspace VPC must be enabled.
        self.public_ingress_enabled = public_ingress_enabled
        # The VPC network configuration of the user.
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
        egress_security_group_id: str = None,
        enabled: bool = None,
        ingress_security_group_id: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
    ):
        # The ID of the security group bound to the egress direction of the user VPC. If this parameter is omitted, the platform creates an exclusive common egress security group for the workspace in the VPC. If this parameter is specified, the system verifies that the security group exists and matches the tenant, region, and VPC of the workspace. Otherwise, InvalidParameter is returned. The ingress and egress directions are independent of each other, and the same security group ID can be specified for both directions.
        self.egress_security_group_id = egress_security_group_id
        # Specifies whether to enable the VPC network.
        self.enabled = enabled
        # The ID of the security group bound to the ingress direction of the user VPC. If this parameter is omitted, the platform creates an exclusive common ingress security group for the workspace, which is bound to the dedicated endpoint of the workspace when the VPC ingress is enabled. If this parameter is specified, the system verifies that the security group exists and matches the tenant, region, and VPC of the workspace. Otherwise, InvalidParameter is returned. If the workspace is bound to a VPC but the ingress is not enabled, you can save the ingress security group selection first, and the endpoint is allocated when the ingress is enabled. The ingress and egress directions are independent of each other, and the same security group ID can be specified for both directions.
        self.ingress_security_group_id = ingress_security_group_id
        # The list of vSwitch IDs. When the VPC network is enabled, the list must contain at least one vSwitch, and all vSwitches must belong to the VPC specified by VpcId.
        self.v_switch_ids = v_switch_ids
        # The ID of the user VPC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.egress_security_group_id is not None:
            result['egressSecurityGroupId'] = self.egress_security_group_id

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.ingress_security_group_id is not None:
            result['ingressSecurityGroupId'] = self.ingress_security_group_id

        if self.v_switch_ids is not None:
            result['vSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('egressSecurityGroupId') is not None:
            self.egress_security_group_id = m.get('egressSecurityGroupId')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('ingressSecurityGroupId') is not None:
            self.ingress_security_group_id = m.get('ingressSecurityGroupId')

        if m.get('vSwitchIds') is not None:
            self.v_switch_ids = m.get('vSwitchIds')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        return self

