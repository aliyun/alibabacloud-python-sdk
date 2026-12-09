# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ehpcinstant20230701 import models as main_models
from darabonba.model import DaraModel

class DescribeFirewallPolicyResponseBody(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        firewall_policy_id: str = None,
        firewall_rules: List[main_models.DescribeFirewallPolicyResponseBodyFirewallRules] = None,
        name: str = None,
        request_id: str = None,
        status: str = None,
        update_time: str = None,
    ):
        # The time when the firewall policy was created.
        self.create_time = create_time
        # The description of the firewall policy.
        self.description = description
        # The ID of the firewall policy.
        self.firewall_policy_id = firewall_policy_id
        # The firewall rules.
        self.firewall_rules = firewall_rules
        # The firewall policy name.
        self.name = name
        # Id of the request
        self.request_id = request_id
        # The status of the firewall policy.
        self.status = status
        # The time when the firewall policy was updated.
        self.update_time = update_time

    def validate(self):
        if self.firewall_rules:
            for v1 in self.firewall_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.firewall_policy_id is not None:
            result['FirewallPolicyId'] = self.firewall_policy_id

        result['FirewallRules'] = []
        if self.firewall_rules is not None:
            for k1 in self.firewall_rules:
                result['FirewallRules'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FirewallPolicyId') is not None:
            self.firewall_policy_id = m.get('FirewallPolicyId')

        self.firewall_rules = []
        if m.get('FirewallRules') is not None:
            for k1 in m.get('FirewallRules'):
                temp_model = main_models.DescribeFirewallPolicyResponseBodyFirewallRules()
                self.firewall_rules.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

class DescribeFirewallPolicyResponseBodyFirewallRules(DaraModel):
    def __init__(
        self,
        description: str = None,
        ip_protocol: str = None,
        port_range: str = None,
        source_cidr_ip: str = None,
    ):
        # The description of the rule.
        self.description = description
        # The network or transport layer protocol.
        self.ip_protocol = ip_protocol
        # The port range.
        self.port_range = port_range
        # The source CIDR block.
        self.source_cidr_ip = source_cidr_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.ip_protocol is not None:
            result['IpProtocol'] = self.ip_protocol

        if self.port_range is not None:
            result['PortRange'] = self.port_range

        if self.source_cidr_ip is not None:
            result['SourceCidrIp'] = self.source_cidr_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('IpProtocol') is not None:
            self.ip_protocol = m.get('IpProtocol')

        if m.get('PortRange') is not None:
            self.port_range = m.get('PortRange')

        if m.get('SourceCidrIp') is not None:
            self.source_cidr_ip = m.get('SourceCidrIp')

        return self

