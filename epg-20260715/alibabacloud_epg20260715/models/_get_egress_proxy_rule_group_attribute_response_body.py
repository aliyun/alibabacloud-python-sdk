# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class GetEgressProxyRuleGroupAttributeResponseBody(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        egress_proxy_ip_pool_id: str = None,
        egress_proxy_rule_group_id: str = None,
        egress_proxy_rule_group_name: str = None,
        egress_proxy_rules: main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRules = None,
        forward_policy: main_models.GetEgressProxyRuleGroupAttributeResponseBodyForwardPolicy = None,
        request_id: str = None,
        resource_group_id: str = None,
        status: str = None,
        tags: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyTags] = None,
    ):
        # The time when the egress rule group was created. The time is displayed in UTC in the yyyy-MM-ddTHH:mm:ssZ format.
        self.create_time = create_time
        # The description of the egress proxy rule group. The description must be 2 to 256 characters in length, and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The ID of the egress IP pool associated with the egress proxy rule group.
        self.egress_proxy_ip_pool_id = egress_proxy_ip_pool_id
        # The ID of the egress proxy rule group.
        self.egress_proxy_rule_group_id = egress_proxy_rule_group_id
        # The name of the egress proxy rule group. The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_rule_group_name = egress_proxy_rule_group_name
        # The list of egress proxy rules. The rules are grouped by effective phase and sorted by priority in ascending order within the same phase.
        self.egress_proxy_rules = egress_proxy_rules
        # The forwarding policy. This field is not returned when the forwarding mode is Direct and no upstream proxy is associated.
        self.forward_policy = forward_policy
        # The ID of the request.
        self.request_id = request_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The status of the egress rule group. Valid values:
        # 
        # - **Provisioning**: creating
        # 
        # - **Available**: available
        # 
        # - **Configuring**: changing specifications
        # 
        # - **Attaching**: attaching
        # 
        # - **Detaching**: detaching
        self.status = status
        # The tags of the egress rule group.
        self.tags = tags

    def validate(self):
        if self.egress_proxy_rules:
            self.egress_proxy_rules.validate()
        if self.forward_policy:
            self.forward_policy.validate()
        if self.tags:
            for v1 in self.tags:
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

        if self.egress_proxy_ip_pool_id is not None:
            result['EgressProxyIpPoolId'] = self.egress_proxy_ip_pool_id

        if self.egress_proxy_rule_group_id is not None:
            result['EgressProxyRuleGroupId'] = self.egress_proxy_rule_group_id

        if self.egress_proxy_rule_group_name is not None:
            result['EgressProxyRuleGroupName'] = self.egress_proxy_rule_group_name

        if self.egress_proxy_rules is not None:
            result['EgressProxyRules'] = self.egress_proxy_rules.to_map()

        if self.forward_policy is not None:
            result['ForwardPolicy'] = self.forward_policy.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.status is not None:
            result['Status'] = self.status

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyIpPoolId') is not None:
            self.egress_proxy_ip_pool_id = m.get('EgressProxyIpPoolId')

        if m.get('EgressProxyRuleGroupId') is not None:
            self.egress_proxy_rule_group_id = m.get('EgressProxyRuleGroupId')

        if m.get('EgressProxyRuleGroupName') is not None:
            self.egress_proxy_rule_group_name = m.get('EgressProxyRuleGroupName')

        if m.get('EgressProxyRules') is not None:
            temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRules()
            self.egress_proxy_rules = temp_model.from_map(m.get('EgressProxyRules'))

        if m.get('ForwardPolicy') is not None:
            temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyForwardPolicy()
            self.forward_policy = temp_model.from_map(m.get('ForwardPolicy'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class GetEgressProxyRuleGroupAttributeResponseBodyTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The key can be up to 128 characters in length and cannot start with `aliyun` or `acs:`. It cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. The value can be up to 256 characters in length and cannot contain `http://` or `https://`.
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

class GetEgressProxyRuleGroupAttributeResponseBodyForwardPolicy(DaraModel):
    def __init__(
        self,
        mode: str = None,
        upstream_proxies: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyForwardPolicyUpstreamProxies] = None,
    ):
        # The forwarding mode. Valid values:
        # - Direct: direct forwarding
        # - UpstreamProxy: forwarding through an upstream proxy
        self.mode = mode
        # The list of associated upstream proxies.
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
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyForwardPolicyUpstreamProxies()
                self.upstream_proxies.append(temp_model.from_map(k1))

        return self

class GetEgressProxyRuleGroupAttributeResponseBodyForwardPolicyUpstreamProxies(DaraModel):
    def __init__(
        self,
        egress_proxy_upstream_id: str = None,
    ):
        # The ID of the upstream proxy.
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

class GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRules(DaraModel):
    def __init__(
        self,
        post_response: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPostResponse] = None,
        pre_dns: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreDns] = None,
        pre_request: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreRequest] = None,
    ):
        # The list of rules for the PostResponse stage (after the response is returned).
        self.post_response = post_response
        # The list of rules in the PreDns phase (before DNS resolution).
        self.pre_dns = pre_dns
        # The list of rules in the PreRequest phase (before request forwarding).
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
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPostResponse()
                self.post_response.append(temp_model.from_map(k1))

        self.pre_dns = []
        if m.get('PreDns') is not None:
            for k1 in m.get('PreDns'):
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreDns()
                self.pre_dns.append(temp_model.from_map(k1))

        self.pre_request = []
        if m.get('PreRequest') is not None:
            for k1 in m.get('PreRequest'):
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreRequest()
                self.pre_request.append(temp_model.from_map(k1))

        return self

class GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreRequest(DaraModel):
    def __init__(
        self,
        action: str = None,
        conditions: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreRequestConditions] = None,
        create_time: str = None,
        description: str = None,
        egress_proxy_rule_id: str = None,
        egress_proxy_rule_name: str = None,
        priority: int = None,
    ):
        # The action to perform on the matched traffic after the rule is hit. Valid values:
        # 
        # - **Allow**: allows the traffic that matches the rule to pass through.
        # 
        # - **Deny**: denies the traffic that matches the rule.
        self.action = action
        # The list of matching conditions for the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues). The combination of a condition key and an operator must be unique within the same rule.
        self.conditions = conditions
        # The time when the egress proxy rule was created. The time is displayed in UTC in the yyyy-MM-ddTHH:mm:ssZ format.
        self.create_time = create_time
        # The description of the egress proxy rule. The description must be 2 to 256 characters in length, and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The ID of the egress proxy rule.
        self.egress_proxy_rule_id = egress_proxy_rule_id
        # The name of the egress proxy rule. The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_rule_name = egress_proxy_rule_name
        # The priority of the egress proxy rule within its phase. Valid values: 1 to 1000. A smaller value indicates a higher priority. Rule priorities must be unique within the same phase of a rule group.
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

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_rule_id is not None:
            result['EgressProxyRuleId'] = self.egress_proxy_rule_id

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
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreRequestConditions()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyRuleId') is not None:
            self.egress_proxy_rule_id = m.get('EgressProxyRuleId')

        if m.get('EgressProxyRuleName') is not None:
            self.egress_proxy_rule_name = m.get('EgressProxyRuleName')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        return self

class GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreRequestConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the matching condition. The value must match the effective phase of the rule and be used with the corresponding category of operator (ConditionOperator). Valid values:
        # 
        # - **request:SourceIp**: the source IP address of the request. Used with IP address operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:DestinationDomain**: the destination domain name of the request. Used with string operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:Http:Uri**: the URI of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Method**: the HTTP request method. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:UserAgent**: the User-Agent of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:ContentType**: the Content-Type of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Header**: the HTTP request header. Used with string operators. Supported in the PreRequest phase. When used, append the header name to the key in the format of request:Http:Header/<HeaderName>.
        # 
        # - **request:Protocol**: the request protocol. Used with string operators. Supported in the PreRequest phase.
        self.condition_key = condition_key
        # The operator of the matching condition. Must be used with a condition key (ConditionKey). Valid values:
        # 
        # - **StringEquals**: exact string equality.
        # 
        # - **StringNotEquals**: string inequality.
        # 
        # - **StringEqualsIgnoreCase**: case-insensitive exact string equality.
        # 
        # - **StringNotEqualsIgnoreCase**: case-insensitive string inequality.
        # 
        # - **StringPrefixMatch**: string prefix match.
        # 
        # - **StringPrefixMatchIgnoreCase**: case-insensitive string prefix match.
        # 
        # - **StringPrefixNotMatch**: string prefix mismatch.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: case-insensitive string prefix mismatch.
        # 
        # - **StringSuffixMatch**: string suffix match.
        # 
        # - **StringSuffixMatchIgnoreCase**: case-insensitive string suffix match.
        # 
        # - **StringSuffixNotMatch**: string suffix mismatch.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: case-insensitive string suffix mismatch.
        # 
        # - **StringRegexMatch**: string regular expression match.
        # 
        # - **StringRegexNotMatch**: string regular expression mismatch.
        # 
        # - **StringWildcardMatch**: string wildcard match.
        # 
        # - **StringWildcardMatchIgnoreCase**: case-insensitive string wildcard match.
        # 
        # - **StringWildcardNotMatch**: string wildcard mismatch.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: case-insensitive string wildcard mismatch.
        # 
        # - **IpAddress**: the source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: the source IP address does not belong to the specified IP address or CIDR block.
        self.condition_operator = condition_operator
        # The list of condition values.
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

class GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreDns(DaraModel):
    def __init__(
        self,
        action: str = None,
        conditions: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreDnsConditions] = None,
        create_time: str = None,
        description: str = None,
        egress_proxy_rule_id: str = None,
        egress_proxy_rule_name: str = None,
        priority: int = None,
    ):
        # The action to perform on the matched traffic after the rule is hit. Valid values:
        # 
        # - **Allow**: allows the traffic that matches the rule to pass through.
        # 
        # - **Deny**: denies the traffic that matches the rule.
        self.action = action
        # The list of matching conditions for the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues). The combination of a condition key and an operator must be unique within the same rule.
        self.conditions = conditions
        # The time when the egress proxy rule was created. The time is displayed in UTC in the yyyy-MM-ddTHH:mm:ssZ format.
        self.create_time = create_time
        # The description of the egress proxy rule. The description must be 2 to 256 characters in length, and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The ID of the egress proxy rule.
        self.egress_proxy_rule_id = egress_proxy_rule_id
        # The name of the egress proxy rule. The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_rule_name = egress_proxy_rule_name
        # The priority of the egress proxy rule within its phase. Valid values: 1 to 1000. A smaller value indicates a higher priority. Rule priorities must be unique within the same phase of a rule group.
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

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_rule_id is not None:
            result['EgressProxyRuleId'] = self.egress_proxy_rule_id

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
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreDnsConditions()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyRuleId') is not None:
            self.egress_proxy_rule_id = m.get('EgressProxyRuleId')

        if m.get('EgressProxyRuleName') is not None:
            self.egress_proxy_rule_name = m.get('EgressProxyRuleName')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        return self

class GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPreDnsConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the matching condition. The value must match the effective phase of the rule and be used with the corresponding category of operator (ConditionOperator). Valid values:
        # 
        # - **request:SourceIp**: the source IP address of the request. Used with IP address operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:DestinationDomain**: the destination domain name of the request. Used with string operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:Http:Uri**: the URI of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Method**: the HTTP request method. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:UserAgent**: the User-Agent of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:ContentType**: the Content-Type of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Header**: the HTTP request header. Used with string operators. Supported in the PreRequest phase. When used, append the header name to the key in the format of request:Http:Header/<HeaderName>.
        # 
        # - **request:Protocol**: the request protocol. Used with string operators. Supported in the PreRequest phase.
        self.condition_key = condition_key
        # The operator of the matching condition. Must be used with a condition key (ConditionKey). Valid values:
        # 
        # - **StringEquals**: exact string equality.
        # 
        # - **StringNotEquals**: string inequality.
        # 
        # - **StringEqualsIgnoreCase**: case-insensitive exact string equality.
        # 
        # - **StringNotEqualsIgnoreCase**: case-insensitive string inequality.
        # 
        # - **StringPrefixMatch**: string prefix match.
        # 
        # - **StringPrefixMatchIgnoreCase**: case-insensitive string prefix match.
        # 
        # - **StringPrefixNotMatch**: string prefix mismatch.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: case-insensitive string prefix mismatch.
        # 
        # - **StringSuffixMatch**: string suffix match.
        # 
        # - **StringSuffixMatchIgnoreCase**: case-insensitive string suffix match.
        # 
        # - **StringSuffixNotMatch**: string suffix mismatch.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: case-insensitive string suffix mismatch.
        # 
        # - **StringRegexMatch**: string regular expression match.
        # 
        # - **StringRegexNotMatch**: string regular expression mismatch.
        # 
        # - **StringWildcardMatch**: string wildcard match.
        # 
        # - **StringWildcardMatchIgnoreCase**: case-insensitive string wildcard match.
        # 
        # - **StringWildcardNotMatch**: string wildcard mismatch.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: case-insensitive string wildcard mismatch.
        # 
        # - **IpAddress**: the source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: the source IP address does not belong to the specified IP address or CIDR block.
        self.condition_operator = condition_operator
        # The list of condition values.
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

class GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPostResponse(DaraModel):
    def __init__(
        self,
        action: str = None,
        conditions: List[main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPostResponseConditions] = None,
        create_time: str = None,
        description: str = None,
        egress_proxy_rule_id: str = None,
        egress_proxy_rule_name: str = None,
        priority: int = None,
    ):
        # The action to perform on the matched traffic after the rule is hit. Valid values:
        # 
        # - **Allow**: allows the traffic that matches the rule to pass through.
        # 
        # - **Deny**: denies the traffic that matches the rule.
        self.action = action
        # The list of matching conditions for the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues). The combination of a condition key and an operator must be unique within the same rule.
        self.conditions = conditions
        # The time when the egress proxy rule was created. The time is displayed in UTC in the yyyy-MM-ddTHH:mm:ssZ format.
        self.create_time = create_time
        # The description of the egress proxy rule. The description must be 2 to 256 characters in length, and can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The ID of the egress proxy rule.
        self.egress_proxy_rule_id = egress_proxy_rule_id
        # The name of the egress proxy rule. The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_rule_name = egress_proxy_rule_name
        # The priority of the egress proxy rule within its phase. Valid values: 1 to 1000. A smaller value indicates a higher priority. Rule priorities must be unique within the same phase of a rule group.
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

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_rule_id is not None:
            result['EgressProxyRuleId'] = self.egress_proxy_rule_id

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
                temp_model = main_models.GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPostResponseConditions()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyRuleId') is not None:
            self.egress_proxy_rule_id = m.get('EgressProxyRuleId')

        if m.get('EgressProxyRuleName') is not None:
            self.egress_proxy_rule_name = m.get('EgressProxyRuleName')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        return self

class GetEgressProxyRuleGroupAttributeResponseBodyEgressProxyRulesPostResponseConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the matching condition. The value must match the effective phase of the rule and be used with the corresponding category of operator (ConditionOperator). Valid values:
        # 
        # - **request:SourceIp**: the source IP address of the request. Used with IP address operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:DestinationDomain**: the destination domain name of the request. Used with string operators. Supported in the PreDns and PreRequest phases.
        # 
        # - **request:Http:Uri**: the URI of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Method**: the HTTP request method. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:UserAgent**: the User-Agent of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:ContentType**: the Content-Type of the HTTP request. Used with string operators. Supported in the PreRequest phase.
        # 
        # - **request:Http:Header**: the HTTP request header. Used with string operators. Supported in the PreRequest phase. When used, append the header name to the key in the format of request:Http:Header/<HeaderName>.
        # 
        # - **request:Protocol**: the request protocol. Used with string operators. Supported in the PreRequest phase.
        self.condition_key = condition_key
        # The operator of the matching condition. Must be used with a condition key (ConditionKey). Valid values:
        # 
        # - **StringEquals**: exact string equality.
        # 
        # - **StringNotEquals**: string inequality.
        # 
        # - **StringEqualsIgnoreCase**: case-insensitive exact string equality.
        # 
        # - **StringNotEqualsIgnoreCase**: case-insensitive string inequality.
        # 
        # - **StringPrefixMatch**: string prefix match.
        # 
        # - **StringPrefixMatchIgnoreCase**: case-insensitive string prefix match.
        # 
        # - **StringPrefixNotMatch**: string prefix mismatch.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: case-insensitive string prefix mismatch.
        # 
        # - **StringSuffixMatch**: string suffix match.
        # 
        # - **StringSuffixMatchIgnoreCase**: case-insensitive string suffix match.
        # 
        # - **StringSuffixNotMatch**: string suffix mismatch.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: case-insensitive string suffix mismatch.
        # 
        # - **StringRegexMatch**: string regular expression match.
        # 
        # - **StringRegexNotMatch**: string regular expression mismatch.
        # 
        # - **StringWildcardMatch**: string wildcard match.
        # 
        # - **StringWildcardMatchIgnoreCase**: case-insensitive string wildcard match.
        # 
        # - **StringWildcardNotMatch**: string wildcard mismatch.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: case-insensitive string wildcard mismatch.
        # 
        # - **IpAddress**: the source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: the source IP address does not belong to the specified IP address or CIDR block.
        self.condition_operator = condition_operator
        # The list of condition values.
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

