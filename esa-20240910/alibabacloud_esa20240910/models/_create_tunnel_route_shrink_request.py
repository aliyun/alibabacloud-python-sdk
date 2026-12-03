# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateTunnelRouteShrinkRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        endpoint: str = None,
        region: str = None,
        type: str = None,
        v_switch_ids_shrink: str = None,
        vpc_id: str = None,
        vpc_tunnel_id: int = None,
    ):
        # The description. It can be up to 512 characters in length.
        self.description = description
        # The cloud resource identifier. For ECS, ALB, NLB, CLB, and ENI, this is the instance ID, up to 128 characters in length. For OSS, this is the bucket name, up to 128 characters in length. For IpTarget, this is the destination IP address in the VPC, up to 64 characters in length. For VpcDomain, this is the domain name that can be parsed in the VPC. For RDS, this is the internal endpoint of ApsaraDB RDS, up to 256 characters in length.
        # 
        # This parameter is required.
        self.endpoint = endpoint
        # The region where the cloud resource is located.
        # 
        # This parameter is required.
        self.region = region
        # The cloud resource type.
        # 
        # This parameter is required.
        self.type = type
        # The vSwitch IDs. For IpTarget, VpcDomain, and RDS, you must specify 1 to 8 vSwitch IDs, each 1 to 64 characters in length. For other types, you can only omit this parameter or pass an empty array.
        self.v_switch_ids_shrink = v_switch_ids_shrink
        # The VPC ID. This parameter is required only when Type is set to IpTarget, VpcDomain, or RDS.
        self.vpc_id = vpc_id
        # The VPC tunnel ID.
        # 
        # This parameter is required.
        self.vpc_tunnel_id = vpc_tunnel_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.region is not None:
            result['Region'] = self.region

        if self.type is not None:
            result['Type'] = self.type

        if self.v_switch_ids_shrink is not None:
            result['VSwitchIds'] = self.v_switch_ids_shrink

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids_shrink = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

