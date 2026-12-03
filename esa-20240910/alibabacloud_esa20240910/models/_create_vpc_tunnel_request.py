# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class CreateVpcTunnelRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        routes: List[main_models.CreateVpcTunnelRequestRoutes] = None,
    ):
        # The description. The description can be up to 512 characters in length.
        self.description = description
        # The name of the VPC tunnel. The name must be 1 to 128 characters in length, start with a letter, and contain only letters, digits, underscores, and hyphens.
        # 
        # This parameter is required.
        self.name = name
        # The list of tunnel routes. You can specify 1 to 20 routes.
        # 
        # This parameter is required.
        self.routes = routes

    def validate(self):
        if self.routes:
            for v1 in self.routes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        result['Routes'] = []
        if self.routes is not None:
            for k1 in self.routes:
                result['Routes'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.routes = []
        if m.get('Routes') is not None:
            for k1 in m.get('Routes'):
                temp_model = main_models.CreateVpcTunnelRequestRoutes()
                self.routes.append(temp_model.from_map(k1))

        return self

class CreateVpcTunnelRequestRoutes(DaraModel):
    def __init__(
        self,
        description: str = None,
        endpoint: str = None,
        region: str = None,
        type: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
    ):
        # The description. The description can be up to 512 characters in length.
        self.description = description
        # The identifier of the cloud resource. For ECS, ALB, NLB, CLB, and ENI, specify the instance ID, which can be up to 128 characters in length. For OSS, specify the bucket name, which can be up to 128 characters in length. For IpTarget, specify the destination IP address in the VPC, which can be up to 64 characters in length. For VpcDomain, specify the resolvable domain name in the VPC. For RDS, specify the internal network endpoint of ApsaraDB RDS, which can be up to 256 characters in length.
        # 
        # This parameter is required.
        self.endpoint = endpoint
        # The region where the cloud resource resides.
        # 
        # This parameter is required.
        self.region = region
        # The type of the cloud resource.
        # 
        # This parameter is required.
        self.type = type
        # The list of vSwitch IDs. For IpTarget, VpcDomain, and RDS, you must specify 1 to 8 vSwitch IDs, each 1 to 64 characters in length. For other types, you can only omit this parameter or pass an empty array.
        self.v_switch_ids = v_switch_ids
        # The VPC ID. This parameter is required only when Type is set to IpTarget, VpcDomain, or RDS.
        self.vpc_id = vpc_id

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

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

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
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

