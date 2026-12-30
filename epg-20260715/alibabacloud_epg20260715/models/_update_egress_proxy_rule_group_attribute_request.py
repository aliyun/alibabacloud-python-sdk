# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class UpdateEgressProxyRuleGroupAttributeRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        description: str = None,
        dry_run: bool = None,
        egress_proxy_ip_pool_id: str = None,
        egress_proxy_rule_group_id: str = None,
        egress_proxy_rule_group_name: str = None,
        forward_policy: main_models.UpdateEgressProxyRuleGroupAttributeRequestForwardPolicy = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value. Make sure that the value is unique across different requests. The ClientToken parameter can contain only ASCII characters.
        # 
        # > Note If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request is different.
        self.client_token = client_token
        # The description of the egress rule group. The description must be 2 to 256 characters in length and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # Specifies whether to perform only a dry run on the request. Valid values:
        # 
        # - **true**: sends a check request and does not update the rule group. The system checks whether the required parameters are specified, the request format is valid, and the service limits are met. If the request fails the check, the system returns an error. If the request passes the check, the system returns the DryRunOperation error code.
        # 
        # - **false** (default): sends a regular request. If the request passes the check, the system returns an HTTP 2xx status code and performs the operation.
        self.dry_run = dry_run
        # The ID of the egress IP pool associated with the egress rule group. After you specify this parameter, the egress IP pool is associated with the egress rule group.
        self.egress_proxy_ip_pool_id = egress_proxy_ip_pool_id
        # The ID of the egress rule group to be updated.
        # 
        # This parameter is required.
        self.egress_proxy_rule_group_id = egress_proxy_rule_group_id
        # The name of the egress proxy rule group. The name must be 2 to 128 characters in length and must start with a letter or a Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_rule_group_name = egress_proxy_rule_group_name
        # The forwarding rule.
        self.forward_policy = forward_policy

    def validate(self):
        if self.forward_policy:
            self.forward_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.description is not None:
            result['Description'] = self.description

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.egress_proxy_ip_pool_id is not None:
            result['EgressProxyIpPoolId'] = self.egress_proxy_ip_pool_id

        if self.egress_proxy_rule_group_id is not None:
            result['EgressProxyRuleGroupId'] = self.egress_proxy_rule_group_id

        if self.egress_proxy_rule_group_name is not None:
            result['EgressProxyRuleGroupName'] = self.egress_proxy_rule_group_name

        if self.forward_policy is not None:
            result['ForwardPolicy'] = self.forward_policy.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EgressProxyIpPoolId') is not None:
            self.egress_proxy_ip_pool_id = m.get('EgressProxyIpPoolId')

        if m.get('EgressProxyRuleGroupId') is not None:
            self.egress_proxy_rule_group_id = m.get('EgressProxyRuleGroupId')

        if m.get('EgressProxyRuleGroupName') is not None:
            self.egress_proxy_rule_group_name = m.get('EgressProxyRuleGroupName')

        if m.get('ForwardPolicy') is not None:
            temp_model = main_models.UpdateEgressProxyRuleGroupAttributeRequestForwardPolicy()
            self.forward_policy = temp_model.from_map(m.get('ForwardPolicy'))

        return self

class UpdateEgressProxyRuleGroupAttributeRequestForwardPolicy(DaraModel):
    def __init__(
        self,
        add_upstream_proxies: List[main_models.UpdateEgressProxyRuleGroupAttributeRequestForwardPolicyAddUpstreamProxies] = None,
        mode: str = None,
        remove_upstream_proxies: List[main_models.UpdateEgressProxyRuleGroupAttributeRequestForwardPolicyRemoveUpstreamProxies] = None,
    ):
        # The list of upstream proxies to be added.
        self.add_upstream_proxies = add_upstream_proxies
        # Required when ForwardPolicy is specified. Direct indicates direct forwarding and clears all upstream proxy associations. UpstreamProxy indicates forwarding through an upstream proxy. You must specify AddUpstreamProxies or RemoveUpstreamProxies, and at least one upstream proxy must be retained after the update.
        self.mode = mode
        # The list of upstream proxies to be disassociated.
        self.remove_upstream_proxies = remove_upstream_proxies

    def validate(self):
        if self.add_upstream_proxies:
            for v1 in self.add_upstream_proxies:
                 if v1:
                    v1.validate()
        if self.remove_upstream_proxies:
            for v1 in self.remove_upstream_proxies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AddUpstreamProxies'] = []
        if self.add_upstream_proxies is not None:
            for k1 in self.add_upstream_proxies:
                result['AddUpstreamProxies'].append(k1.to_map() if k1 else None)

        if self.mode is not None:
            result['Mode'] = self.mode

        result['RemoveUpstreamProxies'] = []
        if self.remove_upstream_proxies is not None:
            for k1 in self.remove_upstream_proxies:
                result['RemoveUpstreamProxies'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.add_upstream_proxies = []
        if m.get('AddUpstreamProxies') is not None:
            for k1 in m.get('AddUpstreamProxies'):
                temp_model = main_models.UpdateEgressProxyRuleGroupAttributeRequestForwardPolicyAddUpstreamProxies()
                self.add_upstream_proxies.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        self.remove_upstream_proxies = []
        if m.get('RemoveUpstreamProxies') is not None:
            for k1 in m.get('RemoveUpstreamProxies'):
                temp_model = main_models.UpdateEgressProxyRuleGroupAttributeRequestForwardPolicyRemoveUpstreamProxies()
                self.remove_upstream_proxies.append(temp_model.from_map(k1))

        return self

class UpdateEgressProxyRuleGroupAttributeRequestForwardPolicyRemoveUpstreamProxies(DaraModel):
    def __init__(
        self,
        egress_proxy_upstream_id: str = None,
    ):
        # The ID of the upstream proxy. This ID is required for each list item when RemoveUpstreamProxies is specified.
        self.egress_proxy_upstream_id = egress_proxy_upstream_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.egress_proxy_upstream_id is not None:
            result['EgressProxyUpstreamId'] = self.egress_proxy_upstream_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EgressProxyUpstreamId') is not None:
            self.egress_proxy_upstream_id = m.get('EgressProxyUpstreamId')

        return self

class UpdateEgressProxyRuleGroupAttributeRequestForwardPolicyAddUpstreamProxies(DaraModel):
    def __init__(
        self,
        egress_proxy_upstream_id: str = None,
    ):
        # The ID of the upstream proxy. This ID is required for each list item when AddUpstreamProxies is specified.
        self.egress_proxy_upstream_id = egress_proxy_upstream_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.egress_proxy_upstream_id is not None:
            result['EgressProxyUpstreamId'] = self.egress_proxy_upstream_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EgressProxyUpstreamId') is not None:
            self.egress_proxy_upstream_id = m.get('EgressProxyUpstreamId')

        return self

