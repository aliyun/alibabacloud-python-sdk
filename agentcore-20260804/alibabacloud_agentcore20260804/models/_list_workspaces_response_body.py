# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListWorkspacesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListWorkspacesResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The business status code.
        self.code = code
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The workspace list.
        self.items = items
        # The maximum number of records per page used in the current request.
        self.max_results = max_results
        # The response message.
        self.message = message
        # The cursor for the next page. This parameter is empty if no next page exists.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of workspaces that match the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListWorkspacesResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListWorkspacesResponseBodyItems(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        name: str = None,
        network_configuration: main_models.ListWorkspacesResponseBodyItemsNetworkConfiguration = None,
        region_id: str = None,
        resource_group_id: str = None,
        status: str = None,
        tenant_id: str = None,
        workspace_id: str = None,
    ):
        # The creation time. The time is in RFC 3339 format. The Z at the end of the example indicates the UTC time zone.
        self.create_time = create_time
        # The workspace name.
        self.name = name
        # The network configuration of the workspace.
        self.network_configuration = network_configuration
        # The ID of the region where the workspace is located.
        self.region_id = region_id
        # The ID of the resource group to which the workspace belongs.
        self.resource_group_id = resource_group_id
        # The workspace status. Valid values: Initializing, Initialized, Deleting, and Deleted.
        self.status = status
        # The ID of the tenant to which the workspace belongs.
        self.tenant_id = tenant_id
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        if self.network_configuration:
            self.network_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.name is not None:
            result['name'] = self.name

        if self.network_configuration is not None:
            result['networkConfiguration'] = self.network_configuration.to_map()

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.status is not None:
            result['status'] = self.status

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('networkConfiguration') is not None:
            temp_model = main_models.ListWorkspacesResponseBodyItemsNetworkConfiguration()
            self.network_configuration = temp_model.from_map(m.get('networkConfiguration'))

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class ListWorkspacesResponseBodyItemsNetworkConfiguration(DaraModel):
    def __init__(
        self,
        private_ingress_enabled: bool = None,
        public_egress_enabled: bool = None,
        public_ingress_enabled: bool = None,
        vpc: main_models.ListWorkspacesResponseBodyItemsNetworkConfigurationVpc = None,
    ):
        # The configuration value of the private network ingress switch.
        self.private_ingress_enabled = private_ingress_enabled
        # Returns the target configuration value. Updating indicates that the change is still being executed, and UpdateFailed indicates that the current change failed. This parameter only controls whether the latest versions of managed and custom agents use the public network egress of the platform. It does not control fixed historical versions, model or MCP proxy egresses, or the public network egress of the user VPC.
        self.public_egress_enabled = public_egress_enabled
        # Returns the target configuration value. Updating indicates that the change is in progress, and UpdateFailed indicates that the change failed. After this feature is disabled, the public network ingress for all agent endpoints in the workspace is disabled. After it is re-enabled, the original public network ingress is restored. INNER_DIRECT and user VPC ingresses are not affected. Collaboration and Element Web ingresses are not controlled by this parameter.
        self.public_ingress_enabled = public_ingress_enabled
        # The network configuration of the user VPC.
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
            temp_model = main_models.ListWorkspacesResponseBodyItemsNetworkConfigurationVpc()
            self.vpc = temp_model.from_map(m.get('vpc'))

        return self

class ListWorkspacesResponseBodyItemsNetworkConfigurationVpc(DaraModel):
    def __init__(
        self,
        egress_security_group_id: str = None,
        enabled: bool = None,
        ingress_security_group_id: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
    ):
        # The ID of the VPC egress security group.
        self.egress_security_group_id = egress_security_group_id
        # Indicates whether the VPC network is enabled.
        self.enabled = enabled
        # The ID of the VPC ingress security group.
        self.ingress_security_group_id = ingress_security_group_id
        # The list of vSwitch IDs.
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

