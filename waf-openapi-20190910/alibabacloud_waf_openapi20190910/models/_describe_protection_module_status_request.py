# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionModuleStatusRequest(DaraModel):
    def __init__(
        self,
        defense_type: str = None,
        domain: str = None,
        instance_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The WAF protection feature module to query. Valid values:
        # 
        # - **waf**: rule protection engine
        # - **dld**: deep learning engine
        # - **tamperproof**: web tamper-proofing
        # - **dlp**: sensitive data leakage prevention
        # - **normalized**: proactive defense
        # - **bot_crawler**: allowed crawlers
        # - **bot_intelligence**: bot threat intelligence
        # - **antifraud**: data risk control
        # - **bot_algorithm**: intelligent algorithm
        # - **bot_wxbb**: app protection
        # - **bot_wxbb_pkg**: version protection in app protection
        # - **ac_cc**: CC security protection
        # - **ac_blacklist**: IP blacklist
        # - **ac_highfreq**: high-frequency web attack blocking in scan protection
        # - **ac_dirscan**: directory traversal protection in scan protection
        # - **ac_scantools**: scan tool blocking in scan protection
        # - **ac_collaborative**: collaborative defense in scan protection
        # - **ac_custom**: custom protection policy
        # 
        # > Only one feature module can be specified.
        # 
        # This parameter is required.
        self.defense_type = defense_type
        # The domain name of the website to query.
        # 
        # > You can call [DescribeDomainList](https://help.aliyun.com/document_detail/255880.html) to query all domain names that are added to WAF.
        # 
        # This parameter is required.
        self.domain = domain
        # The ID of the WAF instance to query.
        # 
        # > You can call [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) to query the ID of the current WAF instance.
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
        # For more information about resource groups, refer to [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id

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

        return self

