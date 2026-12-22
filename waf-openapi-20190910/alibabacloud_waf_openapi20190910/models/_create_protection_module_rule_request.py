# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateProtectionModuleRuleRequest(DaraModel):
    def __init__(
        self,
        defense_type: str = None,
        domain: str = None,
        instance_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        rule: str = None,
    ):
        # The protection feature to configure. Valid values:
        # 
        # - **waf-codec**: decoding settings of the rule protection DPI engine.
        # 
        # - **tamperproof**: website tamper-proofing rule configuration.
        # 
        # - **dlp**: sensitive information leakage prevention rule configuration.
        # 
        # - **ng_account**: account security rule configuration.
        # 
        # - **antifraud**: data risk control request configuration.
        # 
        # - **antifraud_js**: data risk control JavaScript insertion page configuration.
        # 
        # - **bot_algorithm**: intelligent algorithm rules for bot management.
        # 
        # - **bot_wxbb_pkg**: version protection rules for app protection.
        # 
        # - **bot_wxbb**: path protection rules for app protection.
        # 
        # - **ac_custom**: custom protection policy rule configuration.
        # 
        # - **whitelist**: whitelist rule configuration.
        # 
        # This parameter is required.
        self.defense_type = defense_type
        # The domain name for which you want to add a protection rule configuration.
        # 
        # > You can call the [DescribeDomainNames](https://help.aliyun.com/document_detail/86373.html) operation to query all domain names that are added to WAF for protection.
        # 
        # This parameter is required.
        self.domain = domain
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
        # The ID of the resource group to which the WAF instance belongs in Resource Management. Default value: empty, which indicates the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id
        # The rule configuration content, which is a JSON string constructed from a series of parameters.
        # 
        # > The specific parameters vary based on the specified protection module (**DefenseType**). For more information, see the detailed description of the Rule parameter.
        # 
        # This parameter is required.
        self.rule = rule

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

        if self.rule is not None:
            result['Rule'] = self.rule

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

        if m.get('Rule') is not None:
            self.rule = m.get('Rule')

        return self

