# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_kvcachestore20260617 import models as main_models
from darabonba.model import DaraModel

class CreateEndpointRequest(DaraModel):
    def __init__(
        self,
        arns: List[main_models.CreateEndpointRequestArns] = None,
        client_token: str = None,
        pool_id: str = None,
        region_id: str = None,
        security_group_ids: List[str] = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The cross-account authorization role chain, which contains 2 to 5 elements. This parameter is required for cross-account access. For same-account access, leave this parameter empty to use the service-linked role (SLR). The target account is the AssumeRoleFor value at the end of the chain.
        self.arns = arns
        # The client token used as an identifier for the request.
        self.client_token = client_token
        # The pool ID.
        # 
        # This parameter is required.
        self.pool_id = pool_id
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The list of security group IDs in your VPC. You can specify 1 to 16 security groups. These security groups are used to attach the endpoint elastic network interface controllers (NICs).
        # 
        # This parameter is required.
        self.security_group_ids = security_group_ids
        # The ID of the vSwitch in your VPC. The vSwitch must belong to the specified VpcId, and its zone should match the zone ID of the pool. The endpoint elastic network interface (ENI) is created in this subnet.
        # 
        # This parameter is required.
        self.v_switch_id = v_switch_id
        # The ID of the VPC where your compute instance resides. The user-side PrivateLink endpoint is created in this VPC.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id

    def validate(self):
        if self.arns:
            for v1 in self.arns:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Arns'] = []
        if self.arns is not None:
            for k1 in self.arns:
                result['Arns'].append(k1.to_map() if k1 else None)

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.pool_id is not None:
            result['PoolId'] = self.pool_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group_ids is not None:
            result['SecurityGroupIds'] = self.security_group_ids

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.arns = []
        if m.get('Arns') is not None:
            for k1 in m.get('Arns'):
                temp_model = main_models.CreateEndpointRequestArns()
                self.arns.append(temp_model.from_map(k1))

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroupIds') is not None:
            self.security_group_ids = m.get('SecurityGroupIds')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class CreateEndpointRequestArns(DaraModel):
    def __init__(
        self,
        assume_role_for: str = None,
        role_arn: str = None,
        role_type: str = None,
    ):
        # The target UID for role assumption. It must match the UID in the RoleArn. The first element in the chain must equal the requester\"s UID.
        # 
        # This parameter is required.
        self.assume_role_for = assume_role_for
        # The ARN of the RAM role. Format: acs:ram::{uid}:role/{roleName}.
        # 
        # This parameter is required.
        self.role_arn = role_arn
        # The role type. The first element in the chain is service, and the remaining elements are user.
        # 
        # This parameter is required.
        self.role_type = role_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assume_role_for is not None:
            result['AssumeRoleFor'] = self.assume_role_for

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

        if self.role_type is not None:
            result['RoleType'] = self.role_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssumeRoleFor') is not None:
            self.assume_role_for = m.get('AssumeRoleFor')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        if m.get('RoleType') is not None:
            self.role_type = m.get('RoleType')

        return self

