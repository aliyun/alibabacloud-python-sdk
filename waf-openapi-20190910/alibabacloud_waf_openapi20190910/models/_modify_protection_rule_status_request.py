# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyProtectionRuleStatusRequest(DaraModel):
    def __init__(
        self,
        defense_type: str = None,
        domain: str = None,
        instance_id: str = None,
        lock_version: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        rule_id: int = None,
        rule_status: int = None,
    ):
        # The protection feature module. Valid values:
        # 
        # - **tamperproof**: web tamper-proofing
        # 
        # - **bot_crawler**: the legitimate search engine whitelist in the legitimate crawlers feature module
        # 
        # - **bot_intelligence**: crawler threat intelligence
        # 
        # - **ac_custom**: custom protection policy
        # 
        # - **whitelist**: website whitelist
        # 
        # This parameter is required.
        self.defense_type = defense_type
        # The domain name that has been added.
        # 
        # This parameter is required.
        self.domain = domain
        # Instance ID of the WAF instance.
        # 
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query instance ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The version number of the rule configuration record.
        # 
        # This parameter is required.
        self.lock_version = lock_version
        # The region where the WAF instance is deployed. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management. By default, this parameter is empty, which indicates that the instance belongs to the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id
        # The ID of the protection rule.
        # 
        # > You can call the [DescribeProtectionModuleRules](https://help.aliyun.com/document_detail/100398.html) operation to query all rule IDs.
        # 
        # This parameter is required.
        self.rule_id = rule_id
        # The status of the protection rule. Valid values:
        # 
        # - **0**: disabled
        # - **1**: enabled.
        # 
        # This parameter is required.
        self.rule_status = rule_status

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

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_status is not None:
            result['RuleStatus'] = self.rule_status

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

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleStatus') is not None:
            self.rule_status = m.get('RuleStatus')

        return self

