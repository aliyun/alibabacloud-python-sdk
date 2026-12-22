# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeProtectionModuleCodeConfigRequest(DaraModel):
    def __init__(
        self,
        code_type: int = None,
        code_value: int = None,
        instance_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The type of code to query. Set the value to **14**, which indicates region codes applicable to the region-level IP blacklist configuration of WAF.
        # 
        # This parameter is required.
        self.code_type = code_type
        # The type of region code to query. Valid values:
        # - **0**: queries region codes for regions inside the Chinese mainland.
        # - **1**: queries region codes for regions outside the Chinese mainland.
        # 
        # If you do not specify this parameter, region codes of all types are queried.
        self.code_value = code_value
        # The ID of the WAF instance.
        # 
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query the ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The region where the WAF instance resides. Valid values: cn-hangzhou for the Chinese mainland, and ap-southeast-1 for regions outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which the website domain name belongs in Resource Management. If you do not specify this parameter, the default resource group is used.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_type is not None:
            result['CodeType'] = self.code_type

        if self.code_value is not None:
            result['CodeValue'] = self.code_value

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CodeType') is not None:
            self.code_type = m.get('CodeType')

        if m.get('CodeValue') is not None:
            self.code_value = m.get('CodeValue')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

