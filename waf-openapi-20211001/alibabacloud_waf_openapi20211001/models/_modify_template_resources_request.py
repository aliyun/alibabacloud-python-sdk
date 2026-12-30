# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyTemplateResourcesRequest(DaraModel):
    def __init__(
        self,
        bind_assets: List[str] = None,
        bind_resource_groups: List[str] = None,
        bind_resources: List[str] = None,
        client_token: str = None,
        dry_run: bool = None,
        instance_id: str = None,
        region_id: str = None,
        resource_manager_resource_group_id: str = None,
        template_id: int = None,
        unbind_assets: List[str] = None,
        unbind_resource_groups: List[str] = None,
        unbind_resources: List[str] = None,
    ):
        # The IDs of the protection assets to bind. Specify the value in the ["XX1","XX2",...] format.
        self.bind_assets = bind_assets
        # The protection object groups to bind. Specify the value in the [**"group1","group2",...**] format.
        self.bind_resource_groups = bind_resource_groups
        # The protection objects to bind. Specify the value in the [**"XX1","XX2",...**] format.
        self.bind_resources = bind_resources
        # The client token that is used to ensure the idempotence of the request. If you do not specify this parameter, idempotence is not verified. The client generates the token value and ensures that it is unique across different requests. Use a UUID. The token must be 1 to 64 characters in length and can contain only letters, digits, and hyphens (-). It is case-sensitive.
        # 
        # - When you retry a request, use the same **ClientToken** and keep other business request parameters unchanged.
        # 
        # - Within the idempotence validity period, if the original request is successfully executed, a repeated request returns the business result of the original request.
        # 
        # - If the original request is being processed, the **IdempotentRequestInProgress** error is returned. Try again later.
        # 
        # - If you use the same **ClientToken** but specify different business request parameters, the **IdempotentParameterMismatch** error is returned.
        # 
        # - The idempotence record of a successful request is valid for **10** minutes. After the validity period expires, a repeated request may be executed again.
        self.client_token = client_token
        # Specifies whether to enable the dry-run mode. If you do not specify this parameter, a normal request is initiated. Valid values:
        # - **true**: initiates a dry-run request. The system only checks whether the request meets the execution conditions and does not perform the operations specified in the request. If the dry run fails, the system returns the corresponding error code. If the dry run succeeds, the system returns the Defense.Control.DryRunOperation error code.
        # - **false**: initiates a normal request. If the check succeeds, the system performs the operations specified in the request.
        self.dry_run = dry_run
        # Instance ID of the WAF instance.
        # 
        # > You can call the [DescribeInstance](https://help.aliyun.com/document_detail/433756.html) operation to query instance ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the Alibaba Cloud resource group.
        self.resource_manager_resource_group_id = resource_manager_resource_group_id
        # The ID of the protection template.
        # 
        # This parameter is required.
        self.template_id = template_id
        # The IDs of the protection assets to unbind. Specify the value in the ["XX1","XX2",...] format.
        self.unbind_assets = unbind_assets
        # The protection object groups to unbind. Specify the value in the [**"group1","group2",...**] format.
        self.unbind_resource_groups = unbind_resource_groups
        # The protection objects to unbind. Specify the value in the [**"XX1","XX2",...**] format.
        self.unbind_resources = unbind_resources

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_assets is not None:
            result['BindAssets'] = self.bind_assets

        if self.bind_resource_groups is not None:
            result['BindResourceGroups'] = self.bind_resource_groups

        if self.bind_resources is not None:
            result['BindResources'] = self.bind_resources

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_manager_resource_group_id is not None:
            result['ResourceManagerResourceGroupId'] = self.resource_manager_resource_group_id

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.unbind_assets is not None:
            result['UnbindAssets'] = self.unbind_assets

        if self.unbind_resource_groups is not None:
            result['UnbindResourceGroups'] = self.unbind_resource_groups

        if self.unbind_resources is not None:
            result['UnbindResources'] = self.unbind_resources

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BindAssets') is not None:
            self.bind_assets = m.get('BindAssets')

        if m.get('BindResourceGroups') is not None:
            self.bind_resource_groups = m.get('BindResourceGroups')

        if m.get('BindResources') is not None:
            self.bind_resources = m.get('BindResources')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceManagerResourceGroupId') is not None:
            self.resource_manager_resource_group_id = m.get('ResourceManagerResourceGroupId')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('UnbindAssets') is not None:
            self.unbind_assets = m.get('UnbindAssets')

        if m.get('UnbindResourceGroups') is not None:
            self.unbind_resource_groups = m.get('UnbindResourceGroups')

        if m.get('UnbindResources') is not None:
            self.unbind_resources = m.get('UnbindResources')

        return self

