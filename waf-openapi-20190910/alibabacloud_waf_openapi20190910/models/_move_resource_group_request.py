# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MoveResourceGroupRequest(DaraModel):
    def __init__(
        self,
        region_id: str = None,
        resource_group_id: str = None,
        resource_id: str = None,
        resource_type: str = None,
    ):
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which you want to move the WAF resource.
        # 
        # After you create a resource group in Resource Management, a unique identifier is generated for the resource group, which is the resource group ID (ResourceGroupId).
        # 
        # You can view all resource group IDs on the **Resource Group** page in the [Resource Management console](https://resourcemanager.console.aliyun.com/resource-groups), or call the [ListResourceGroups](https://help.aliyun.com/document_detail/158855.html) operation provided by Resource Management to query all resource group IDs.
        # 
        # This parameter is required.
        self.resource_group_id = resource_group_id
        # The ID of the WAF resource to move.
        # 
        # After you configure a Website Config for a domain name in WAF, the domain name represents a WAF resource. A WAF resource uses a resource ID (ResourceId) as its unique identity in Resource Management. The resource ID of a WAF resource is in the format of `<InstanceId>~<Domain>`:
        # 
        # - `<InstanceId>` specifies the ID of the current WAF instance. You can invoke the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation in the WAF API to query the ID of the current WAF instance.
        # 
        # - `<Domain>` specifies the website domain name that is added to the WAF instance for protection. You can invoke the [DescribeDomainList](https://help.aliyun.com/document_detail/255880.html) operation in the WAF API to query all domain names added to the WAF instance for protection.
        # 
        # - `<InstanceId>` and `<Domain>` are connected by `~` to form the resource ID of the WAF domain name resource.
        # 
        # This parameter is required.
        self.resource_id = resource_id
        # The type of the WAF resource. Set the value to **domain**, which indicates that the WAF resource type is domain name only.
        # 
        # This parameter is required.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        return self

