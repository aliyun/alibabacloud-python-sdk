# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetDomainRuleGroupRequest(DaraModel):
    def __init__(
        self,
        domains: str = None,
        instance_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        rule_group_id: int = None,
        waf_ai_status: int = None,
        waf_version: int = None,
    ):
        # The list of domain names for which you want to configure the protection rule group. The value is a string converted from an array.
        # 
        # You can configure multiple domain names at a time in the following format: `["<Domain name 1>","<Domain name 2>",...]`.
        # 
        # > You can call the [DescribeDomainList](https://help.aliyun.com/document_detail/255880.html) operation to query all domain names that are added to WAF.
        # 
        # This parameter is required.
        self.domains = domains
        # Instance ID of the WAF instance.
        # 
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query instance ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which the website domain name belongs in Resource Management.
        # 
        # If you do not specify this parameter, the default resource group is used.
        self.resource_group_id = resource_group_id
        # The ID of the protection rule group to be applied to the rule protection engine. Valid values:
        # 
        # - **1011**: the built-in strict rule group of WAF.
        # - **1012**: the built-in medium rule group of WAF.
        # - **1013**: the built-in loose rule group of WAF.
        # 
        # In addition to the preceding built-in rule groups, you can also specify the ID of a custom rule group.
        # 
        # > You can obtain the ID of a custom rule group on the **Protection Rule Group** page in the [Web Application Firewall console](https://yundun.console.aliyun.com/?p=wafnext).
        # 
        # This parameter is required.
        self.rule_group_id = rule_group_id
        # Specifies whether to enable the intelligent rule hosting feature. Valid values:
        # - **0**: disables the feature.
        # - **1**: enables the feature. This is the default value.
        # 
        # Intelligent rule hosting allows WAF to intelligently learn the behavior patterns of historical service traffic, identify protection rules that may cause false positives for normal services, and automatically configure the web intrusion protection whitelist to bypass the corresponding protection rules in specific service protection scenarios. After the risk of false positives is eliminated, the bypassed protection rules are restored.
        self.waf_ai_status = waf_ai_status
        # The version number configured for the current settings to implement optimistic locking.
        self.waf_version = waf_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domains is not None:
            result['Domains'] = self.domains

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.rule_group_id is not None:
            result['RuleGroupId'] = self.rule_group_id

        if self.waf_ai_status is not None:
            result['WafAiStatus'] = self.waf_ai_status

        if self.waf_version is not None:
            result['WafVersion'] = self.waf_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domains') is not None:
            self.domains = m.get('Domains')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RuleGroupId') is not None:
            self.rule_group_id = m.get('RuleGroupId')

        if m.get('WafAiStatus') is not None:
            self.waf_ai_status = m.get('WafAiStatus')

        if m.get('WafVersion') is not None:
            self.waf_version = m.get('WafVersion')

        return self

