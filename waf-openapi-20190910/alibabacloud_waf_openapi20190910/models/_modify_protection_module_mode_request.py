# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyProtectionModuleModeRequest(DaraModel):
    def __init__(
        self,
        defense_type: str = None,
        domain: str = None,
        instance_id: str = None,
        mode: int = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The protection module. Valid values:
        # 
        # - **waf**: RegEx protection engine
        # 
        # - **dld**: big data deep learning engine
        # 
        # - **ac_cc**: CC attack protection
        # 
        # - **antifraud**: data risk control
        # 
        # - **normalized**: proactive defense.
        # 
        # This parameter is required.
        self.defense_type = defense_type
        # The domain name that has been added to WAF.
        # 
        # This parameter is required.
        self.domain = domain
        # The ID of the WAF instance.
        # 
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query the ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The protection mode.
        # 
        # > The meaning of the **Mode** value varies depending on the specified protection module (**DefenseType**).
        # 
        # - RegEx protection engine (**waf**)
        #     - **0**: Block mode.
        #     - **1**: Warn mode.
        # - Big data deep learning engine (**dld**)
        #     - **0**: Warn mode.
        #     - **1**: Block mode.
        # - CC attack protection (**ac_cc**)
        #     - **0**: Protection mode.
        #     - **1**: Protection-emergency mode.
        # - Data risk control (**antifraud**)
        #     - **0**: Warn mode.
        #     - **1**: Block mode.
        #     - **2**: Strict block mode.
        # - Proactive defense (**normalized**)
        #     - **1**: Block mode.
        #     - **0**: Warn mode.
        # 
        # This parameter is required.
        self.mode = mode
        # The region where the WAF instance is deployed. Valid values:
        # 
        # - **cn-hangzhou**: Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management. Default value: empty, which indicates the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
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

        if self.mode is not None:
            result['Mode'] = self.mode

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

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

