# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateWorkspaceResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateWorkspaceResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code.
        self.code = code
        # The details of the updated workspace.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request was successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.UpdateWorkspaceResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class UpdateWorkspaceResponseBodyData(DaraModel):
    def __init__(
        self,
        authorization_status: str = None,
        bucket_name: str = None,
        name: str = None,
        network_configuration: main_models.UpdateWorkspaceResponseBodyDataNetworkConfiguration = None,
        region_id: str = None,
        status: str = None,
        storage_type: str = None,
        tenant_id: str = None,
        workspace_id: str = None,
    ):
        # The authorization status of OSS storage.
        self.authorization_status = authorization_status
        # The name of the private OSS bucket.
        self.bucket_name = bucket_name
        # The name of the workspace.
        self.name = name
        # The network configuration of the workspace.
        self.network_configuration = network_configuration
        # The ID of the region where the workspace is located.
        self.region_id = region_id
        # The status of the workspace. Valid values: Initializing, Initialized, Deleting, and Deleted.
        self.status = status
        # The storage type of the workspace.
        self.storage_type = storage_type
        # The ID of the tenant.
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
        if self.authorization_status is not None:
            result['authorizationStatus'] = self.authorization_status

        if self.bucket_name is not None:
            result['bucketName'] = self.bucket_name

        if self.name is not None:
            result['name'] = self.name

        if self.network_configuration is not None:
            result['networkConfiguration'] = self.network_configuration.to_map()

        if self.region_id is not None:
            result['regionId'] = self.region_id

        if self.status is not None:
            result['status'] = self.status

        if self.storage_type is not None:
            result['storageType'] = self.storage_type

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authorizationStatus') is not None:
            self.authorization_status = m.get('authorizationStatus')

        if m.get('bucketName') is not None:
            self.bucket_name = m.get('bucketName')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('networkConfiguration') is not None:
            temp_model = main_models.UpdateWorkspaceResponseBodyDataNetworkConfiguration()
            self.network_configuration = temp_model.from_map(m.get('networkConfiguration'))

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('storageType') is not None:
            self.storage_type = m.get('storageType')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class UpdateWorkspaceResponseBodyDataNetworkConfiguration(DaraModel):
    def __init__(
        self,
        private_ingress_enabled: bool = None,
        public_egress_enabled: bool = None,
        public_ingress_enabled: bool = None,
        vpc: main_models.UpdateWorkspaceResponseBodyDataNetworkConfigurationVpc = None,
    ):
        # The configuration value of the private network ingress switch.
        self.private_ingress_enabled = private_ingress_enabled
        # Returns the target configuration value. Updating indicates that the change is still being executed, and UpdateFailed indicates that the current change failed. This parameter only controls whether the latest versions of managed and custom agents use the public network egress of the platform. It does not control fixed historical versions, model or MCP proxy egresses, or the public network egress of the user VPC.
        self.public_egress_enabled = public_egress_enabled
        # Returns the target configuration value. Updating indicates that the change is in progress, and UpdateFailed indicates that the change failed. When disabled, the public network ingress for all agent endpoints in the workspace is closed, and the original public network ingress is restored when re-enabled. INNER_DIRECT and user VPC ingress are not affected. Collaboration and Element Web ingress are not controlled by this parameter.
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
            temp_model = main_models.UpdateWorkspaceResponseBodyDataNetworkConfigurationVpc()
            self.vpc = temp_model.from_map(m.get('vpc'))

        return self

class UpdateWorkspaceResponseBodyDataNetworkConfigurationVpc(DaraModel):
    def __init__(
        self,
        egress_security_group_id: str = None,
        enabled: bool = None,
        ingress_security_group_id: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
    ):
        # The ID of the egress security group for the VPC.
        self.egress_security_group_id = egress_security_group_id
        # Specifies whether to enable VPC networking.
        self.enabled = enabled
        # The ID of the ingress security group for the VPC.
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

