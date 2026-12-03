# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class CreateWorkspaceRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        customer_vswitch_ids: List[str] = None,
        customer_vpc_id: str = None,
        customer_vpc_region: str = None,
        description: str = None,
        name: str = None,
        probe_targets: List[main_models.CreateWorkspaceRequestProbeTargets] = None,
        security_group_hint_ids: List[str] = None,
        test_subnet_mode: str = None,
    ):
        # 客户端生成的幂等标识。同一次操作重试时复用原值。
        # 
        # This parameter is required.
        self.client_token = client_token
        # 客户V交换机 ID 列表。
        self.customer_vswitch_ids = customer_vswitch_ids
        # 客户VPC ID。
        self.customer_vpc_id = customer_vpc_id
        # 客户VPC地域。
        self.customer_vpc_region = customer_vpc_region
        # 对该条目内容或用途的说明。
        self.description = description
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 探测目标列表。
        self.probe_targets = probe_targets
        # 安全分组提示 ID 列表。
        self.security_group_hint_ids = security_group_hint_ids
        # 测试子网模式。
        self.test_subnet_mode = test_subnet_mode

    def validate(self):
        if self.probe_targets:
            for v1 in self.probe_targets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.customer_vswitch_ids is not None:
            result['CustomerVSwitchIds'] = self.customer_vswitch_ids

        if self.customer_vpc_id is not None:
            result['CustomerVpcId'] = self.customer_vpc_id

        if self.customer_vpc_region is not None:
            result['CustomerVpcRegion'] = self.customer_vpc_region

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        result['ProbeTargets'] = []
        if self.probe_targets is not None:
            for k1 in self.probe_targets:
                result['ProbeTargets'].append(k1.to_map() if k1 else None)

        if self.security_group_hint_ids is not None:
            result['SecurityGroupHintIds'] = self.security_group_hint_ids

        if self.test_subnet_mode is not None:
            result['TestSubnetMode'] = self.test_subnet_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CustomerVSwitchIds') is not None:
            self.customer_vswitch_ids = m.get('CustomerVSwitchIds')

        if m.get('CustomerVpcId') is not None:
            self.customer_vpc_id = m.get('CustomerVpcId')

        if m.get('CustomerVpcRegion') is not None:
            self.customer_vpc_region = m.get('CustomerVpcRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.probe_targets = []
        if m.get('ProbeTargets') is not None:
            for k1 in m.get('ProbeTargets'):
                temp_model = main_models.CreateWorkspaceRequestProbeTargets()
                self.probe_targets.append(temp_model.from_map(k1))

        if m.get('SecurityGroupHintIds') is not None:
            self.security_group_hint_ids = m.get('SecurityGroupHintIds')

        if m.get('TestSubnetMode') is not None:
            self.test_subnet_mode = m.get('TestSubnetMode')

        return self

class CreateWorkspaceRequestProbeTargets(DaraModel):
    def __init__(
        self,
        address: str = None,
        port: int = None,
    ):
        # 地址。
        # 
        # This parameter is required.
        self.address = address
        # TCP 探测的目标端口。
        # 
        # This parameter is required.
        self.port = port

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address is not None:
            result['Address'] = self.address

        if self.port is not None:
            result['Port'] = self.port

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Address') is not None:
            self.address = m.get('Address')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        return self

