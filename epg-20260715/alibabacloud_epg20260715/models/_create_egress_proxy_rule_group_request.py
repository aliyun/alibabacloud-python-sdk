# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class CreateEgressProxyRuleGroupRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        description: str = None,
        dry_run: bool = None,
        egress_proxy_ip_pool_id: str = None,
        egress_proxy_rule_group_name: str = None,
        egress_proxy_rules: main_models.CreateEgressProxyRuleGroupRequestEgressProxyRules = None,
        forward_policy: main_models.CreateEgressProxyRuleGroupRequestForwardPolicy = None,
        resource_group_id: str = None,
        tag: List[main_models.CreateEgressProxyRuleGroupRequestTag] = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must ensure that it is unique among different requests. The ClientToken parameter can contain only ASCII characters.
        # 
        # > Note If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request is different.
        self.client_token = client_token
        # The description of the egress rule group. It must be 2 to 256 characters in length and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # Specifies whether to perform only a dry run on the request. Valid values:
        # 
        # - **true**: The system checks the request without creating the rule group. The system checks whether the required parameters are specified, the request format, and the service limits. If the request fails the check, the corresponding error is returned. If the request passes the check, the DryRunOperation error code is returned.
        # 
        # - **false** (default): The system sends a normal request. If the request passes the check, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the egress IP address pool associated with the egress rule group.
        self.egress_proxy_ip_pool_id = egress_proxy_ip_pool_id
        # The name of the egress rule group. The name must be 2 to 128 characters in length, and must start with a letter or Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.egress_proxy_rule_group_name = egress_proxy_rule_group_name
        # The list of egress rules grouped by effective phase (PreDns, PreRequest, and PostResponse).
        self.egress_proxy_rules = egress_proxy_rules
        # The forwarding policy.
        self.forward_policy = forward_policy
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The list of tags.
        self.tag = tag

    def validate(self):
        if self.egress_proxy_rules:
            self.egress_proxy_rules.validate()
        if self.forward_policy:
            self.forward_policy.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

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

        if self.egress_proxy_rule_group_name is not None:
            result['EgressProxyRuleGroupName'] = self.egress_proxy_rule_group_name

        if self.egress_proxy_rules is not None:
            result['EgressProxyRules'] = self.egress_proxy_rules.to_map()

        if self.forward_policy is not None:
            result['ForwardPolicy'] = self.forward_policy.to_map()

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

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

        if m.get('EgressProxyRuleGroupName') is not None:
            self.egress_proxy_rule_group_name = m.get('EgressProxyRuleGroupName')

        if m.get('EgressProxyRules') is not None:
            temp_model = main_models.CreateEgressProxyRuleGroupRequestEgressProxyRules()
            self.egress_proxy_rules = temp_model.from_map(m.get('EgressProxyRules'))

        if m.get('ForwardPolicy') is not None:
            temp_model = main_models.CreateEgressProxyRuleGroupRequestForwardPolicy()
            self.forward_policy = temp_model.from_map(m.get('ForwardPolicy'))

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class CreateEgressProxyRuleGroupRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. It can be up to 128 characters in length, cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. It can be up to 256 characters in length and cannot contain `http://` or `https://`.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreateEgressProxyRuleGroupRequestForwardPolicy(DaraModel):
    def __init__(
        self,
        mode: str = None,
        upstream_proxies: List[main_models.CreateEgressProxyRuleGroupRequestForwardPolicyUpstreamProxies] = None,
    ):
        # Required when ForwardPolicy is specified. Direct indicates direct forwarding, and UpstreamProxy indicates forwarding through an upstream proxy.
        self.mode = mode
        # The list of associated upstream proxies. This parameter is required when Mode is set to UpstreamProxy and must not be specified when Mode is set to Direct.
        self.upstream_proxies = upstream_proxies

    def validate(self):
        if self.upstream_proxies:
            for v1 in self.upstream_proxies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['Mode'] = self.mode

        result['UpstreamProxies'] = []
        if self.upstream_proxies is not None:
            for k1 in self.upstream_proxies:
                result['UpstreamProxies'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        self.upstream_proxies = []
        if m.get('UpstreamProxies') is not None:
            for k1 in m.get('UpstreamProxies'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestForwardPolicyUpstreamProxies()
                self.upstream_proxies.append(temp_model.from_map(k1))

        return self

class CreateEgressProxyRuleGroupRequestForwardPolicyUpstreamProxies(DaraModel):
    def __init__(
        self,
        egress_proxy_upstream_id: str = None,
    ):
        # The ID of the upstream proxy. When UpstreamProxies is specified, this ID must be provided for each list item.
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

class CreateEgressProxyRuleGroupRequestEgressProxyRules(DaraModel):
    def __init__(
        self,
        post_response: List[main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPostResponse] = None,
        pre_dns: List[main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreDns] = None,
        pre_request: List[main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreRequest] = None,
    ):
        # The list of rules for the PostResponse phase (after the response is returned).
        self.post_response = post_response
        # The list of rules for the PreDns phase (before DNS resolution).
        self.pre_dns = pre_dns
        # The list of rules for the PreRequest stage (before request forwarding).
        self.pre_request = pre_request

    def validate(self):
        if self.post_response:
            for v1 in self.post_response:
                 if v1:
                    v1.validate()
        if self.pre_dns:
            for v1 in self.pre_dns:
                 if v1:
                    v1.validate()
        if self.pre_request:
            for v1 in self.pre_request:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['PostResponse'] = []
        if self.post_response is not None:
            for k1 in self.post_response:
                result['PostResponse'].append(k1.to_map() if k1 else None)

        result['PreDns'] = []
        if self.pre_dns is not None:
            for k1 in self.pre_dns:
                result['PreDns'].append(k1.to_map() if k1 else None)

        result['PreRequest'] = []
        if self.pre_request is not None:
            for k1 in self.pre_request:
                result['PreRequest'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.post_response = []
        if m.get('PostResponse') is not None:
            for k1 in m.get('PostResponse'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPostResponse()
                self.post_response.append(temp_model.from_map(k1))

        self.pre_dns = []
        if m.get('PreDns') is not None:
            for k1 in m.get('PreDns'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreDns()
                self.pre_dns.append(temp_model.from_map(k1))

        self.pre_request = []
        if m.get('PreRequest') is not None:
            for k1 in m.get('PreRequest'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreRequest()
                self.pre_request.append(temp_model.from_map(k1))

        return self

class CreateEgressProxyRuleGroupRequestEgressProxyRulesPreRequest(DaraModel):
    def __init__(
        self,
        action: str = None,
        conditions: List[main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreRequestConditions] = None,
        description: str = None,
        egress_proxy_rule_name: str = None,
        priority: int = None,
    ):
        # The action to perform on the matched traffic after the rule is hit. Valid values:
        # 
        # - **Allow**: Allows the traffic that matches the rule.
        # 
        # - **Deny**: Blocks the traffic that matches the rule.
        # 
        # This parameter is required.
        self.action = action
        # The list of matching conditions for the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues). The combination of a condition key and an operator cannot be duplicated within the same rule.
        # 
        # This parameter is required.
        self.conditions = conditions
        # The description of the egress rule. The description must be 2 to 256 characters in length and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The name of the egress rule. The name must be 2 to 128 characters in length, and must start with a letter or Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.egress_proxy_rule_name = egress_proxy_rule_name
        # The priority of the egress rule within its phase. Valid values: 1 to 1000. A smaller value indicates a higher priority. Within the same phase of a rule group, the priority of rules cannot be duplicated.
        # 
        # This parameter is required.
        self.priority = priority

    def validate(self):
        if self.conditions:
            for v1 in self.conditions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        result['Conditions'] = []
        if self.conditions is not None:
            for k1 in self.conditions:
                result['Conditions'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_rule_name is not None:
            result['EgressProxyRuleName'] = self.egress_proxy_rule_name

        if self.priority is not None:
            result['Priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        self.conditions = []
        if m.get('Conditions') is not None:
            for k1 in m.get('Conditions'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreRequestConditions()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyRuleName') is not None:
            self.egress_proxy_rule_name = m.get('EgressProxyRuleName')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        return self

class CreateEgressProxyRuleGroupRequestEgressProxyRulesPreRequestConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the matching condition. The value must match the effective phase of the rule and be used with the corresponding category of operator (ConditionOperator). Valid values:
        # 
        # - **request:SourceIp**: The source IP address of the request. Used with IP address operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:DestinationDomain**: The destination domain name of the request. Used with string operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:Http:Uri**: The URI of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Method**: The HTTP request method. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:UserAgent**: The User-Agent of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:ContentType**: The Content-Type of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Header**: The HTTP request header. Used with string operators. Supported in the PreRequest phase. When you use this key, append the header name to the key in the format of request:Http:Header/<HeaderName>.
        # 
        # - **request:Protocol**: The request protocol. Used with string operators. Supported in the PreRequest phase.
        # 
        # This parameter is required.
        self.condition_key = condition_key
        # The operator of the matching condition. It must be used with a condition key (ConditionKey). Valid values:
        # 
        # - **StringEquals**: The string exactly matches.
        # 
        # - **StringNotEquals**: The string does not match.
        # 
        # - **StringEqualsIgnoreCase**: The string exactly matches regardless of case.
        # 
        # - **StringNotEqualsIgnoreCase**: The string does not match regardless of case.
        # 
        # - **StringPrefixMatch**: The string prefix matches.
        # 
        # - **StringPrefixMatchIgnoreCase**: The string prefix matches regardless of case.
        # 
        # - **StringPrefixNotMatch**: The string prefix does not match.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: The string prefix does not match regardless of case.
        # 
        # - **StringSuffixMatch**: The string suffix matches.
        # 
        # - **StringSuffixMatchIgnoreCase**: The string suffix matches regardless of case.
        # 
        # - **StringSuffixNotMatch**: The string suffix does not match.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: The string suffix does not match regardless of case.
        # 
        # - **StringRegexMatch**: The string matches the regular expression.
        # 
        # - **StringRegexNotMatch**: The string does not match the regular expression.
        # 
        # - **StringWildcardMatch**: The string matches the wildcard.
        # 
        # - **StringWildcardMatchIgnoreCase**: The string matches the wildcard regardless of case.
        # 
        # - **StringWildcardNotMatch**: The string does not match the wildcard.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: The string does not match the wildcard regardless of case.
        # 
        # - **IpAddress**: The source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: The source IP address does not belong to the specified IP address or CIDR block.
        # 
        # This parameter is required.
        self.condition_operator = condition_operator
        # The list of condition values.
        # 
        # This parameter is required.
        self.condition_values = condition_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_key is not None:
            result['ConditionKey'] = self.condition_key

        if self.condition_operator is not None:
            result['ConditionOperator'] = self.condition_operator

        if self.condition_values is not None:
            result['ConditionValues'] = self.condition_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionKey') is not None:
            self.condition_key = m.get('ConditionKey')

        if m.get('ConditionOperator') is not None:
            self.condition_operator = m.get('ConditionOperator')

        if m.get('ConditionValues') is not None:
            self.condition_values = m.get('ConditionValues')

        return self

class CreateEgressProxyRuleGroupRequestEgressProxyRulesPreDns(DaraModel):
    def __init__(
        self,
        action: str = None,
        conditions: List[main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreDnsConditions] = None,
        description: str = None,
        egress_proxy_rule_name: str = None,
        priority: int = None,
    ):
        # The action to perform on the matched traffic after the rule is hit. Valid values:
        # 
        # - **Allow**: Allows the traffic that matches the rule.
        # 
        # - **Deny**: Blocks the traffic that matches the rule.
        # 
        # This parameter is required.
        self.action = action
        # The list of matching conditions for the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues). The combination of a condition key and an operator cannot be duplicated within the same rule.
        # 
        # This parameter is required.
        self.conditions = conditions
        # The description of the egress rule. The description must be 2 to 256 characters in length and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The name of the egress rule. The name must be 2 to 128 characters in length, and must start with a letter or Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.egress_proxy_rule_name = egress_proxy_rule_name
        # The priority of the egress rule within its phase. Valid values: 1 to 1000. A smaller value indicates a higher priority. Within the same phase of a rule group, the priority of rules cannot be duplicated.
        # 
        # This parameter is required.
        self.priority = priority

    def validate(self):
        if self.conditions:
            for v1 in self.conditions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        result['Conditions'] = []
        if self.conditions is not None:
            for k1 in self.conditions:
                result['Conditions'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_rule_name is not None:
            result['EgressProxyRuleName'] = self.egress_proxy_rule_name

        if self.priority is not None:
            result['Priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        self.conditions = []
        if m.get('Conditions') is not None:
            for k1 in m.get('Conditions'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPreDnsConditions()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyRuleName') is not None:
            self.egress_proxy_rule_name = m.get('EgressProxyRuleName')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        return self

class CreateEgressProxyRuleGroupRequestEgressProxyRulesPreDnsConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the matching condition. The value must match the effective phase of the rule and be used with the corresponding category of operator (ConditionOperator). Valid values:
        # 
        # - **request:SourceIp**: The source IP address of the request. Used with IP address operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:DestinationDomain**: The destination domain name of the request. Used with string operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:Http:Uri**: The URI of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Method**: The HTTP request method. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:UserAgent**: The User-Agent of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:ContentType**: The Content-Type of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Header**: The HTTP request header. Used with string operators. Supported in the PreRequest phase. When you use this key, append the header name to the key in the format of request:Http:Header/<HeaderName>.
        # 
        # - **request:Protocol**: The request protocol. Used with string operators. Supported in the PreRequest phase.
        # 
        # This parameter is required.
        self.condition_key = condition_key
        # The operator of the matching condition. It must be used with a condition key (ConditionKey). Valid values:
        # 
        # - **StringEquals**: The string exactly matches.
        # 
        # - **StringNotEquals**: The string does not match.
        # 
        # - **StringEqualsIgnoreCase**: The string exactly matches regardless of case.
        # 
        # - **StringNotEqualsIgnoreCase**: The string does not match regardless of case.
        # 
        # - **StringPrefixMatch**: The string prefix matches.
        # 
        # - **StringPrefixMatchIgnoreCase**: The string prefix matches regardless of case.
        # 
        # - **StringPrefixNotMatch**: The string prefix does not match.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: The string prefix does not match regardless of case.
        # 
        # - **StringSuffixMatch**: The string suffix matches.
        # 
        # - **StringSuffixMatchIgnoreCase**: The string suffix matches regardless of case.
        # 
        # - **StringSuffixNotMatch**: The string suffix does not match.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: The string suffix does not match regardless of case.
        # 
        # - **StringRegexMatch**: The string matches the regular expression.
        # 
        # - **StringRegexNotMatch**: The string does not match the regular expression.
        # 
        # - **StringWildcardMatch**: The string matches the wildcard.
        # 
        # - **StringWildcardMatchIgnoreCase**: The string matches the wildcard regardless of case.
        # 
        # - **StringWildcardNotMatch**: The string does not match the wildcard.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: The string does not match the wildcard regardless of case.
        # 
        # - **IpAddress**: The source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: The source IP address does not belong to the specified IP address or CIDR block.
        # 
        # This parameter is required.
        self.condition_operator = condition_operator
        # The list of condition values.
        # 
        # This parameter is required.
        self.condition_values = condition_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_key is not None:
            result['ConditionKey'] = self.condition_key

        if self.condition_operator is not None:
            result['ConditionOperator'] = self.condition_operator

        if self.condition_values is not None:
            result['ConditionValues'] = self.condition_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionKey') is not None:
            self.condition_key = m.get('ConditionKey')

        if m.get('ConditionOperator') is not None:
            self.condition_operator = m.get('ConditionOperator')

        if m.get('ConditionValues') is not None:
            self.condition_values = m.get('ConditionValues')

        return self

class CreateEgressProxyRuleGroupRequestEgressProxyRulesPostResponse(DaraModel):
    def __init__(
        self,
        action: str = None,
        conditions: List[main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPostResponseConditions] = None,
        description: str = None,
        egress_proxy_rule_name: str = None,
        priority: int = None,
    ):
        # The action to perform on the matched traffic after the rule is hit. Valid values:
        # 
        # - **Allow**: Allows the traffic that matches the rule.
        # 
        # - **Deny**: Blocks the traffic that matches the rule.
        # 
        # This parameter is required.
        self.action = action
        # The list of matching conditions for the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues). The combination of a condition key and an operator cannot be duplicated within the same rule.
        # 
        # This parameter is required.
        self.conditions = conditions
        # The description of the egress rule. The value must be 2 to 256 characters in length and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The name of the egress rule. The name must be 2 to 128 characters in length, and must start with a letter or Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.egress_proxy_rule_name = egress_proxy_rule_name
        # The priority of the egress rule within its phase. Valid values: 1 to 1000. A smaller value indicates a higher priority. Within the same phase of a rule group, the priority of rules cannot be duplicated.
        # 
        # This parameter is required.
        self.priority = priority

    def validate(self):
        if self.conditions:
            for v1 in self.conditions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        result['Conditions'] = []
        if self.conditions is not None:
            for k1 in self.conditions:
                result['Conditions'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_rule_name is not None:
            result['EgressProxyRuleName'] = self.egress_proxy_rule_name

        if self.priority is not None:
            result['Priority'] = self.priority

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        self.conditions = []
        if m.get('Conditions') is not None:
            for k1 in m.get('Conditions'):
                temp_model = main_models.CreateEgressProxyRuleGroupRequestEgressProxyRulesPostResponseConditions()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyRuleName') is not None:
            self.egress_proxy_rule_name = m.get('EgressProxyRuleName')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        return self

class CreateEgressProxyRuleGroupRequestEgressProxyRulesPostResponseConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the matching condition. The value must match the effective phase of the rule and be used with the corresponding category of operator (ConditionOperator). Valid values:
        # 
        # - **request:SourceIp**: The source IP address of the request. Used with IP address operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:DestinationDomain**: The destination domain name of the request. Used with string operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:Http:Uri**: The URI of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Method**: The HTTP request method. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:UserAgent**: The User-Agent of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:ContentType**: The Content-Type of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Header**: The HTTP request header. Used with string operators. Supported in the PreRequest phase. When you use this key, append the header name to the key in the format of request:Http:Header/<HeaderName>.
        # 
        # - **request:Protocol**: The request protocol. Used with string operators. Supported in the PreRequest phase.
        # 
        # This parameter is required.
        self.condition_key = condition_key
        # The operator of the matching condition. It must be used with a condition key (ConditionKey). Valid values:
        # 
        # - **StringEquals**: The string exactly matches.
        # 
        # - **StringNotEquals**: The string does not match.
        # 
        # - **StringEqualsIgnoreCase**: The string exactly matches regardless of case.
        # 
        # - **StringNotEqualsIgnoreCase**: The string does not match regardless of case.
        # 
        # - **StringPrefixMatch**: The string prefix matches.
        # 
        # - **StringPrefixMatchIgnoreCase**: The string prefix matches regardless of case.
        # 
        # - **StringPrefixNotMatch**: The string prefix does not match.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: The string prefix does not match regardless of case.
        # 
        # - **StringSuffixMatch**: The string suffix matches.
        # 
        # - **StringSuffixMatchIgnoreCase**: The string suffix matches regardless of case.
        # 
        # - **StringSuffixNotMatch**: The string suffix does not match.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: The string suffix does not match regardless of case.
        # 
        # - **StringRegexMatch**: The string matches the regular expression.
        # 
        # - **StringRegexNotMatch**: The string does not match the regular expression.
        # 
        # - **StringWildcardMatch**: The string matches the wildcard.
        # 
        # - **StringWildcardMatchIgnoreCase**: The string matches the wildcard regardless of case.
        # 
        # - **StringWildcardNotMatch**: The string does not match the wildcard.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: The string does not match the wildcard regardless of case.
        # 
        # - **IpAddress**: The source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: The source IP address does not belong to the specified IP address or CIDR block.
        # 
        # This parameter is required.
        self.condition_operator = condition_operator
        # The list of condition values.
        # 
        # This parameter is required.
        self.condition_values = condition_values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition_key is not None:
            result['ConditionKey'] = self.condition_key

        if self.condition_operator is not None:
            result['ConditionOperator'] = self.condition_operator

        if self.condition_values is not None:
            result['ConditionValues'] = self.condition_values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConditionKey') is not None:
            self.condition_key = m.get('ConditionKey')

        if m.get('ConditionOperator') is not None:
            self.condition_operator = m.get('ConditionOperator')

        if m.get('ConditionValues') is not None:
            self.condition_values = m.get('ConditionValues')

        return self

