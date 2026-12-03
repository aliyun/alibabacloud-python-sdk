# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateWorkspaceShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        customer_vswitch_ids_shrink: str = None,
        customer_vpc_id: str = None,
        customer_vpc_region: str = None,
        description: str = None,
        name: str = None,
        probe_targets_shrink: str = None,
        security_group_hint_ids_shrink: str = None,
        test_subnet_mode: str = None,
    ):
        # 客户端生成的幂等标识。同一次操作重试时复用原值。
        # 
        # This parameter is required.
        self.client_token = client_token
        # 客户V交换机 ID 列表。
        self.customer_vswitch_ids_shrink = customer_vswitch_ids_shrink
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
        self.probe_targets_shrink = probe_targets_shrink
        # 安全分组提示 ID 列表。
        self.security_group_hint_ids_shrink = security_group_hint_ids_shrink
        # 测试子网模式。
        self.test_subnet_mode = test_subnet_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.customer_vswitch_ids_shrink is not None:
            result['CustomerVSwitchIds'] = self.customer_vswitch_ids_shrink

        if self.customer_vpc_id is not None:
            result['CustomerVpcId'] = self.customer_vpc_id

        if self.customer_vpc_region is not None:
            result['CustomerVpcRegion'] = self.customer_vpc_region

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.probe_targets_shrink is not None:
            result['ProbeTargets'] = self.probe_targets_shrink

        if self.security_group_hint_ids_shrink is not None:
            result['SecurityGroupHintIds'] = self.security_group_hint_ids_shrink

        if self.test_subnet_mode is not None:
            result['TestSubnetMode'] = self.test_subnet_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CustomerVSwitchIds') is not None:
            self.customer_vswitch_ids_shrink = m.get('CustomerVSwitchIds')

        if m.get('CustomerVpcId') is not None:
            self.customer_vpc_id = m.get('CustomerVpcId')

        if m.get('CustomerVpcRegion') is not None:
            self.customer_vpc_region = m.get('CustomerVpcRegion')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProbeTargets') is not None:
            self.probe_targets_shrink = m.get('ProbeTargets')

        if m.get('SecurityGroupHintIds') is not None:
            self.security_group_hint_ids_shrink = m.get('SecurityGroupHintIds')

        if m.get('TestSubnetMode') is not None:
            self.test_subnet_mode = m.get('TestSubnetMode')

        return self

