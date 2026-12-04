# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpcipam20230228 import models as main_models
from darabonba.model import DaraModel

class UpdateIpamResourceCidrRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        current_ipam_scope_id: str = None,
        destination_ipam_scope_id: str = None,
        dry_run: bool = None,
        owner_account: str = None,
        owner_id: int = None,
        region_id: str = None,
        resource: List[main_models.UpdateIpamResourceCidrRequestResource] = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The client token can contain only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request is different.
        self.client_token = client_token
        # The instance ID of the current IPAM scope to which the resource belongs. Only IPAM scopes of the private network type are supported.
        # 
        # This parameter is required.
        self.current_ipam_scope_id = current_ipam_scope_id
        # The instance ID of the destination IPAM scope to which you want to shift the resource. Only IPAM scopes of the private network type are supported.
        # 
        # This parameter is required.
        self.destination_ipam_scope_id = destination_ipam_scope_id
        # Specifies whether to perform a dry run. Valid values:
        # 
        # - **true**: performs a dry run without moving the resources. The system checks the required parameters, request format, and service limits. If the request fails the check, the corresponding error is returned. If the request passes the check, the `DryRunOperation` error code is returned.
        # - **false** (default): sends the actual request. If the request passes the check, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The ID of the region where IPAM is hosted. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/36063.html) operation to query the region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The list of resources to be moved. You can move up to 20 resources in a single request.
        # 
        # This parameter is required.
        self.resource = resource
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        if self.resource:
            for v1 in self.resource:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.current_ipam_scope_id is not None:
            result['CurrentIpamScopeId'] = self.current_ipam_scope_id

        if self.destination_ipam_scope_id is not None:
            result['DestinationIpamScopeId'] = self.destination_ipam_scope_id

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        result['Resource'] = []
        if self.resource is not None:
            for k1 in self.resource:
                result['Resource'].append(k1.to_map() if k1 else None)

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CurrentIpamScopeId') is not None:
            self.current_ipam_scope_id = m.get('CurrentIpamScopeId')

        if m.get('DestinationIpamScopeId') is not None:
            self.destination_ipam_scope_id = m.get('DestinationIpamScopeId')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        self.resource = []
        if m.get('Resource') is not None:
            for k1 in m.get('Resource'):
                temp_model = main_models.UpdateIpamResourceCidrRequestResource()
                self.resource.append(temp_model.from_map(k1))

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

class UpdateIpamResourceCidrRequestResource(DaraModel):
    def __init__(
        self,
        resource_cidr: str = None,
        resource_id: str = None,
    ):
        # The CIDR block of the resource to be moved. Only IPv4 CIDR blocks are supported. IPv6 CIDR blocks cannot be moved.
        self.resource_cidr = resource_cidr
        # The instance ID of the resource to shift. Only VPC-type resources support the shift operation. vSwitch-type resources shift together with the VPC-type resources.
        self.resource_id = resource_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_cidr is not None:
            result['ResourceCidr'] = self.resource_cidr

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceCidr') is not None:
            self.resource_cidr = m.get('ResourceCidr')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        return self

