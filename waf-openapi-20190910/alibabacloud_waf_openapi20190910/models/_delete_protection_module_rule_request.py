# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteProtectionModuleRuleRequest(DaraModel):
    def __init__(
        self,
        defense_type: str = None,
        domain: str = None,
        instance_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        rule_id: int = None,
    ):
        # The protection feature module to which the rule to be deleted belongs. Valid values:
        # 
        # - **waf-codec**: the decoding settings of the rule protection DPI engine
        # 
        # - **tamperproof**: the website tamper-proofing rule configurations
        # 
        # - **dlp**: the sensitive information leak prevention rule configurations
        # 
        # - **ng_account**: the account security rule configurations
        # 
        # - **antifraud**: the data risk control protection request configurations
        # 
        # - **antifraud_js**: the JavaScript (JS) insertion page configurations for data risk control
        # 
        # - **bot_algorithm**: the intelligent algorithm rules for bot management
        # 
        # - **bot_wxbb_pkg**: the version protection rules for app protection
        # 
        # - **bot_wxbb**: the path protection rules for app protection
        # 
        # - **ac_custom**: the custom mitigation policy rule configurations
        # 
        # - **whitelist**: the whitelist rule configurations
        # 
        # This parameter is required.
        self.defense_type = defense_type
        # The domain name for which you want to delete the protection rule.
        # 
        # > You can call [DescribeDomainList](https://help.aliyun.com/document_detail/255880.html) to query all domain names that are added to WAF.
        # 
        # This parameter is required.
        self.domain = domain
        # The ID of the WAF instance.
        # 
        # > You can call [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) to query the ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland
        # 
        # - **ap-southeast-1**: outside the Chinese mainland
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management. Default value: empty, which indicates the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id
        # The ID of the protection rule to be deleted.
        # 
        # > You can call [DescribeProtectionModuleRules](https://help.aliyun.com/document_detail/100398.html) to query the IDs of all rules in a specified protection module.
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

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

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

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        return self

