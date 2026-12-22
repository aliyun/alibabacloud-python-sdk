# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyProtectionModuleRuleRequest(DaraModel):
    def __init__(
        self,
        defense_type: str = None,
        domain: str = None,
        instance_id: str = None,
        lock_version: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        rule: str = None,
        rule_id: int = None,
    ):
        # The protection feature module to which the rule configuration belongs. Valid values:
        # 
        # - **tamperproof**: web tamper-proofing rules.
        # 
        # - **dlp**: sensitive information leak prevention rules.
        # 
        # - **ng_account**: account security rules.
        # 
        # - **bot_intelligence**: crawler threat intelligence.
        # 
        # - **antifraud**: data risk control protection requests.
        # 
        # - **antifraud_js**: data risk control JS insertion pages.
        # 
        # - **bot_algorithm**: intelligent algorithm rules for bot management.
        # 
        # - **bot_wxbb_pkg**: version protection rules for app protection.
        # 
        # - **bot_wxbb**: path protection rules for app protection.
        # 
        # - **ac_blacklist**: IP blacklist rules.
        # 
        # - **ac_highfreq**: automatic blocking rules for high-frequency web attack IP addresses.
        # 
        # - **ac_dirscan**: folder scan protection rules.
        # 
        # - **ac_custom**: custom mitigation policy rules.
        # 
        # - **whitelist**: whitelist rules.
        # 
        # This parameter is required.
        self.defense_type = defense_type
        # The domain name whose rule configurations you want to modify.
        # 
        # > You can call [DescribeDomainNames](https://help.aliyun.com/document_detail/86373.html) to query all domain names that are added to WAF for protection.
        # 
        # This parameter is required.
        self.domain = domain
        # Instance ID of the WAF instance.
        # 
        # > You can call [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) to query instance ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The version number of the rule configuration to modify.
        # 
        # > You can call [DescribeProtectionModuleRules](https://help.aliyun.com/document_detail/100398.html) to query the version number of a rule configuration.
        # 
        # This parameter is required.
        self.lock_version = lock_version
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The rule configuration content, specified as a string converted from a JSON object constructed with a series of parameters.
        # 
        # > The specific parameters vary depending on the protection module configuration (**DefenseType**) you specify. For more information, see the detailed description of the Rule parameter.
        # 
        # This parameter is required.
        self.rule = rule
        # The ID of the rule configuration to modify.
        # 
        # > You can call [DescribeProtectionModuleRules](https://help.aliyun.com/document_detail/100398.html) to query the IDs of all created rules.
        # 
        # This parameter is required.
        self.rule_id = rule_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.defense_type is not None:
            result['DefenseType'] = self.defense_type

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.lock_version is not None:
            result['LockVersion'] = self.lock_version

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.rule is not None:
            result['Rule'] = self.rule

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefenseType') is not None:
            self.defense_type = m.get('DefenseType')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('LockVersion') is not None:
            self.lock_version = m.get('LockVersion')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Rule') is not None:
            self.rule = m.get('Rule')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        return self

