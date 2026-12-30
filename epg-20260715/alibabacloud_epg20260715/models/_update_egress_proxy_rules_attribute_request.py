# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class UpdateEgressProxyRulesAttributeRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        egress_proxy_rule_group_id: str = None,
        egress_proxy_rules: List[main_models.UpdateEgressProxyRulesAttributeRequestEgressProxyRules] = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must ensure that it is unique among different requests. The ClientToken parameter can contain only ASCII characters.
        # 
        # > Note If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request is different.
        self.client_token = client_token
        # Specifies whether to perform only a dry run on the request. Valid values:
        # 
        # - **true**: performs a dry run and does not update the rules. The system checks whether required parameters are specified, the request format is valid, and the service limits are met. If the request fails the dry run, an error message is returned. If the request passes the dry run, the DryRunOperation error code is returned.
        # 
        # - **false** (default): performs a normal request. If the request passes the dry run, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the egress rule group.
        # 
        # This parameter is required.
        self.egress_proxy_rule_group_id = egress_proxy_rule_group_id
        # The list of egress proxy rules.
        # 
        # This parameter is required.
        self.egress_proxy_rules = egress_proxy_rules

    def validate(self):
        if self.egress_proxy_rules:
            for v1 in self.egress_proxy_rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.egress_proxy_rule_group_id is not None:
            result['EgressProxyRuleGroupId'] = self.egress_proxy_rule_group_id

        result['EgressProxyRules'] = []
        if self.egress_proxy_rules is not None:
            for k1 in self.egress_proxy_rules:
                result['EgressProxyRules'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EgressProxyRuleGroupId') is not None:
            self.egress_proxy_rule_group_id = m.get('EgressProxyRuleGroupId')

        self.egress_proxy_rules = []
        if m.get('EgressProxyRules') is not None:
            for k1 in m.get('EgressProxyRules'):
                temp_model = main_models.UpdateEgressProxyRulesAttributeRequestEgressProxyRules()
                self.egress_proxy_rules.append(temp_model.from_map(k1))

        return self

class UpdateEgressProxyRulesAttributeRequestEgressProxyRules(DaraModel):
    def __init__(
        self,
        action: str = None,
        add_conditions: List[main_models.UpdateEgressProxyRulesAttributeRequestEgressProxyRulesAddConditions] = None,
        description: str = None,
        egress_proxy_rule_id: str = None,
        egress_proxy_rule_name: str = None,
        priority: int = None,
        remove_conditions: List[main_models.UpdateEgressProxyRulesAttributeRequestEgressProxyRulesRemoveConditions] = None,
    ):
        # The action to perform on the matched traffic after the rule is hit. Valid values:
        # 
        # - **Allow**: allows the traffic that matches the rule.
        # 
        # - **Deny**: blocks the traffic that matches the rule.
        self.action = action
        # The list of match conditions added to the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues).
        self.add_conditions = add_conditions
        # The description of the egress proxy rule.
        # The description must be 2 to 256 characters in length. It can contain Chinese characters, letters, digits, hyphens (-), forward slashes (/), periods (.), and underscores (_).
        self.description = description
        # The ID of the egress proxy rule.
        # 
        # This parameter is required.
        self.egress_proxy_rule_id = egress_proxy_rule_id
        # The name of the egress proxy rule. The name must be 2 to 128 characters in length. It must start with a letter or a Chinese character and can contain digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_rule_name = egress_proxy_rule_name
        # The priority of the egress proxy rule within its phase. Valid values: 1 to 1000. A smaller value indicates a higher priority. Rule priorities must be unique within the same phase of a rule group.
        self.priority = priority
        # The list of match conditions removed from the rule. Each condition consists of a condition key (ConditionKey), an operator (ConditionOperator), and condition values (ConditionValues).
        self.remove_conditions = remove_conditions

    def validate(self):
        if self.add_conditions:
            for v1 in self.add_conditions:
                 if v1:
                    v1.validate()
        if self.remove_conditions:
            for v1 in self.remove_conditions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        result['AddConditions'] = []
        if self.add_conditions is not None:
            for k1 in self.add_conditions:
                result['AddConditions'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_rule_id is not None:
            result['EgressProxyRuleId'] = self.egress_proxy_rule_id

        if self.egress_proxy_rule_name is not None:
            result['EgressProxyRuleName'] = self.egress_proxy_rule_name

        if self.priority is not None:
            result['Priority'] = self.priority

        result['RemoveConditions'] = []
        if self.remove_conditions is not None:
            for k1 in self.remove_conditions:
                result['RemoveConditions'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        self.add_conditions = []
        if m.get('AddConditions') is not None:
            for k1 in m.get('AddConditions'):
                temp_model = main_models.UpdateEgressProxyRulesAttributeRequestEgressProxyRulesAddConditions()
                self.add_conditions.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyRuleId') is not None:
            self.egress_proxy_rule_id = m.get('EgressProxyRuleId')

        if m.get('EgressProxyRuleName') is not None:
            self.egress_proxy_rule_name = m.get('EgressProxyRuleName')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        self.remove_conditions = []
        if m.get('RemoveConditions') is not None:
            for k1 in m.get('RemoveConditions'):
                temp_model = main_models.UpdateEgressProxyRulesAttributeRequestEgressProxyRulesRemoveConditions()
                self.remove_conditions.append(temp_model.from_map(k1))

        return self

class UpdateEgressProxyRulesAttributeRequestEgressProxyRulesRemoveConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the match condition. The value must match the effective phase of the rule and be used with the corresponding category of operator. Valid values:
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
        # 
        # This parameter is required.
        self.condition_key = condition_key
        # The operator of the match condition. Must be used with a condition key. Valid values:
        # 
        # - **StringEquals**: exact string match.
        # 
        # - **StringNotEquals**: string not equal.
        # 
        # - **StringEqualsIgnoreCase**: case-insensitive exact string match.
        # 
        # - **StringNotEqualsIgnoreCase**: case-insensitive string not equal.
        # 
        # - **StringPrefixMatch**: string prefix match.
        # 
        # - **StringPrefixMatchIgnoreCase**: case-insensitive string prefix match.
        # 
        # - **StringPrefixNotMatch**: string prefix not match.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: case-insensitive string prefix not match.
        # 
        # - **StringSuffixMatch**: string suffix match.
        # 
        # - **StringSuffixMatchIgnoreCase**: case-insensitive string suffix match.
        # 
        # - **StringSuffixNotMatch**: string suffix not match.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: case-insensitive string suffix not match.
        # 
        # - **StringRegexMatch**: string regular expression match.
        # 
        # - **StringRegexNotMatch**: string regular expression not match.
        # 
        # - **StringWildcardMatch**: string wildcard match.
        # 
        # - **StringWildcardMatchIgnoreCase**: case-insensitive string wildcard match.
        # 
        # - **StringWildcardNotMatch**: string wildcard not match.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: case-insensitive string wildcard not match.
        # 
        # - **IpAddress**: the source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: the source IP address does not belong to the specified IP address or CIDR block.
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

class UpdateEgressProxyRulesAttributeRequestEgressProxyRulesAddConditions(DaraModel):
    def __init__(
        self,
        condition_key: str = None,
        condition_operator: str = None,
        condition_values: List[str] = None,
    ):
        # The key of the match condition. The value must match the effective phase of the rule and be used with the corresponding category of operator. Valid values:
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
        # 
        # This parameter is required.
        self.condition_key = condition_key
        # The operator of the match condition. Must be used with a condition key. Valid values:
        # 
        # - **StringEquals**: exact string match.
        # 
        # - **StringNotEquals**: string not equal.
        # 
        # - **StringEqualsIgnoreCase**: case-insensitive exact string match.
        # 
        # - **StringNotEqualsIgnoreCase**: case-insensitive string not equal.
        # 
        # - **StringPrefixMatch**: string prefix match.
        # 
        # - **StringPrefixMatchIgnoreCase**: case-insensitive string prefix match.
        # 
        # - **StringPrefixNotMatch**: string prefix not match.
        # 
        # - **StringPrefixNotMatchIgnoreCase**: case-insensitive string prefix not match.
        # 
        # - **StringSuffixMatch**: string suffix match.
        # 
        # - **StringSuffixMatchIgnoreCase**: case-insensitive string suffix match.
        # 
        # - **StringSuffixNotMatch**: string suffix not match.
        # 
        # - **StringSuffixNotMatchIgnoreCase**: case-insensitive string suffix not match.
        # 
        # - **StringRegexMatch**: string regular expression match.
        # 
        # - **StringRegexNotMatch**: string regular expression not match.
        # 
        # - **StringWildcardMatch**: string wildcard match.
        # 
        # - **StringWildcardMatchIgnoreCase**: case-insensitive string wildcard match.
        # 
        # - **StringWildcardNotMatch**: string wildcard not match.
        # 
        # - **StringWildcardNotMatchIgnoreCase**: case-insensitive string wildcard not match.
        # 
        # - **IpAddress**: the source IP address belongs to the specified IP address or CIDR block.
        # 
        # - **NotIpAddress**: the source IP address does not belong to the specified IP address or CIDR block.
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

