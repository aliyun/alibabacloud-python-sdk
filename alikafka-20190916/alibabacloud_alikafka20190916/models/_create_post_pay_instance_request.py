# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alikafka20190916 import models as main_models
from darabonba.model import DaraModel

class CreatePostPayInstanceRequest(DaraModel):
    def __init__(
        self,
        deploy_type: int = None,
        disk_size: int = None,
        disk_type: str = None,
        eip_max: int = None,
        io_max_spec: str = None,
        paid_type: int = None,
        partition_num: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        serverless_config: main_models.CreatePostPayInstanceRequestServerlessConfig = None,
        spec_type: str = None,
        tag: List[main_models.CreatePostPayInstanceRequestTag] = None,
    ):
        # The deployment type. Valid values:
        # 
        # - **4**: Internet- and VPC-connected instance
        # 
        # - **5**: VPC-connected instance
        # 
        # This parameter is required.
        self.deploy_type = deploy_type
        # The cloud disk capacity.
        # 
        # For valid values, see [Billing overview](https://help.aliyun.com/document_detail/84737.html).
        # > This parameter is not required when you create a Serverless instance.
        self.disk_size = disk_size
        # The cloud disk type. Valid values:
        # 
        # - **0**: premium performance disk
        # 
        # - **1**: SSD
        # > This parameter is not required when you create a Serverless instance.
        self.disk_type = disk_type
        # The Internet traffic.
        # 
        # - Required if **DeployType** is set to **4**.
        # 
        # - For valid values, see [Billing overview](https://help.aliyun.com/document_detail/84737.html).
        # 
        # > This parameter is not required when you create a Serverless instance.
        self.eip_max = eip_max
        # The traffic specification.
        # 
        # - For valid values, see [Billing overview](https://help.aliyun.com/document_detail/84737.html).
        # 
        # > This parameter is not required when you create a Serverless instance.
        self.io_max_spec = io_max_spec
        # The billing method. Valid values:
        # 
        # - 1 (default): pay-as-you-go for reserved instances.
        # - 3: pay-as-you-go for reserved capacity of Serverless instances plus pay-as-you-go for Serverless elastic scaling.
        self.paid_type = paid_type
        # The number of partitions to purchase.
        # 
        # * For valid values, see [Billing overview](https://help.aliyun.com/document_detail/84737.html).
        # > This parameter is not required for Serverless instances.
        self.partition_num = partition_num
        # The region ID of the instance.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The resource group ID.
        # 
        # If not specified, the instance is added to the default resource group. You can view resource group IDs in the Resource Group console.
        self.resource_group_id = resource_group_id
        # The settings for the Serverless instance. Required when creating a Serverless instance.
        self.serverless_config = serverless_config
        # The instance type.
        # 
        # When PaidType is set to 1 (pay-as-you-go for reserved instances), valid values are:
        # 
        # - normal: Standard Edition (high-write)
        # - professional: Professional Edition (high-write)
        # - professionalForHighRead: Professional Edition (high-read)
        # 
        # When PaidType is set to 3 (pay-as-you-go for reserved capacity of Serverless instances plus pay-as-you-go for Serverless elastic scaling), valid values are:
        # 
        # - basic: Serverless Basic Edition
        # - normal: Serverless Standard Edition
        # - professional: Serverless Professional Edition
        # 
        # For descriptions of the above instance types, see [Billing overview](https://help.aliyun.com/document_detail/84737.html).
        self.spec_type = spec_type
        # The list of tags.
        self.tag = tag

    def validate(self):
        if self.serverless_config:
            self.serverless_config.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deploy_type is not None:
            result['DeployType'] = self.deploy_type

        if self.disk_size is not None:
            result['DiskSize'] = self.disk_size

        if self.disk_type is not None:
            result['DiskType'] = self.disk_type

        if self.eip_max is not None:
            result['EipMax'] = self.eip_max

        if self.io_max_spec is not None:
            result['IoMaxSpec'] = self.io_max_spec

        if self.paid_type is not None:
            result['PaidType'] = self.paid_type

        if self.partition_num is not None:
            result['PartitionNum'] = self.partition_num

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.serverless_config is not None:
            result['ServerlessConfig'] = self.serverless_config.to_map()

        if self.spec_type is not None:
            result['SpecType'] = self.spec_type

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeployType') is not None:
            self.deploy_type = m.get('DeployType')

        if m.get('DiskSize') is not None:
            self.disk_size = m.get('DiskSize')

        if m.get('DiskType') is not None:
            self.disk_type = m.get('DiskType')

        if m.get('EipMax') is not None:
            self.eip_max = m.get('EipMax')

        if m.get('IoMaxSpec') is not None:
            self.io_max_spec = m.get('IoMaxSpec')

        if m.get('PaidType') is not None:
            self.paid_type = m.get('PaidType')

        if m.get('PartitionNum') is not None:
            self.partition_num = m.get('PartitionNum')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ServerlessConfig') is not None:
            temp_model = main_models.CreatePostPayInstanceRequestServerlessConfig()
            self.serverless_config = temp_model.from_map(m.get('ServerlessConfig'))

        if m.get('SpecType') is not None:
            self.spec_type = m.get('SpecType')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreatePostPayInstanceRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class CreatePostPayInstanceRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the resource.
        # - N ranges from 1 to 20.
        # - If left empty, all tag keys are matched.
        # - The value can be up to 128 characters in length and cannot start with aliyun or acs:, or contain http:// or https://.
        # 
        # This parameter is required.
        self.key = key
        # The tag value of the resource.
        # - N ranges from 1 to 20.
        # - If the tag key is empty, this parameter must also be empty. If empty, all tag values are matched.
        # - The value can be up to 128 characters in length and cannot start with aliyun or acs:, or contain http:// or https://.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreatePostPayInstanceRequestServerlessConfig(DaraModel):
    def __init__(
        self,
        reserved_publish_capacity: int = None,
        reserved_subscribe_capacity: int = None,
    ):
        # The reserved publish throughput specification. Only integers are supported. The minimum value is 60. Required for Serverless instances.
        # 
        # > The actual upper limit is subject to available inventory in the current region. Refer to the available options on the purchase page.
        self.reserved_publish_capacity = reserved_publish_capacity
        # The reserved subscribe throughput specification. Only integers are supported. The minimum value is 20. Required for Serverless instances.
        # 
        # > The actual upper limit is subject to available inventory in the current region. Refer to the available options on the purchase page.
        self.reserved_subscribe_capacity = reserved_subscribe_capacity

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.reserved_publish_capacity is not None:
            result['ReservedPublishCapacity'] = self.reserved_publish_capacity

        if self.reserved_subscribe_capacity is not None:
            result['ReservedSubscribeCapacity'] = self.reserved_subscribe_capacity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ReservedPublishCapacity') is not None:
            self.reserved_publish_capacity = m.get('ReservedPublishCapacity')

        if m.get('ReservedSubscribeCapacity') is not None:
            self.reserved_subscribe_capacity = m.get('ReservedSubscribeCapacity')

        return self

