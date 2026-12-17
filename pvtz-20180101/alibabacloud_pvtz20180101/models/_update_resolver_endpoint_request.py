# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pvtz20180101 import models as main_models
from darabonba.model import DaraModel

class UpdateResolverEndpointRequest(DaraModel):
    def __init__(
        self,
        endpoint_id: str = None,
        ip_config: List[main_models.UpdateResolverEndpointRequestIpConfig] = None,
        lang: str = None,
        name: str = None,
    ):
        # The endpoint ID.
        # 
        # This parameter is required.
        self.endpoint_id = endpoint_id
        # A list of source IP addresses for outbound traffic. Specify at least two and up to six IP addresses.
        # 
        # > To ensure high availability (HA), an outbound endpoint requires at least two source IP addresses. We recommend that you assign these IP addresses to different zones. An outbound endpoint supports a maximum of six source IP addresses.
        self.ip_config = ip_config
        # The language of the response. Valid values:
        # 
        # - zh: Chinese.
        # 
        # - en: English.
        # 
        # Default value: en
        self.lang = lang
        # The name of the endpoint.
        self.name = name

    def validate(self):
        if self.ip_config:
            for v1 in self.ip_config:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.endpoint_id is not None:
            result['EndpointId'] = self.endpoint_id

        result['IpConfig'] = []
        if self.ip_config is not None:
            for k1 in self.ip_config:
                result['IpConfig'].append(k1.to_map() if k1 else None)

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndpointId') is not None:
            self.endpoint_id = m.get('EndpointId')

        self.ip_config = []
        if m.get('IpConfig') is not None:
            for k1 in m.get('IpConfig'):
                temp_model = main_models.UpdateResolverEndpointRequestIpConfig()
                self.ip_config.append(temp_model.from_map(k1))

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class UpdateResolverEndpointRequestIpConfig(DaraModel):
    def __init__(
        self,
        az_id: str = None,
        cidr_block: str = None,
        ip: str = None,
        v_switch_id: str = None,
    ):
        # The ID of the zone where the vSwitch is located.
        self.az_id = az_id
        # The IPv4 CIDR block of the vSwitch.
        self.cidr_block = cidr_block
        # An IP address that is within the CIDR block of the vSwitch. If you leave this parameter empty, the system automatically assigns an IP address.
        self.ip = ip
        # The vSwitch ID.
        self.v_switch_id = v_switch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.az_id is not None:
            result['AzId'] = self.az_id

        if self.cidr_block is not None:
            result['CidrBlock'] = self.cidr_block

        if self.ip is not None:
            result['Ip'] = self.ip

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AzId') is not None:
            self.az_id = m.get('AzId')

        if m.get('CidrBlock') is not None:
            self.cidr_block = m.get('CidrBlock')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        return self

