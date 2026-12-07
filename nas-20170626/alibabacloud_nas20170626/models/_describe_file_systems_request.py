# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nas20170626 import models as main_models
from darabonba.model import DaraModel

class DescribeFileSystemsRequest(DaraModel):
    def __init__(
        self,
        file_system_id: str = None,
        file_system_type: str = None,
        page_number: int = None,
        page_size: int = None,
        resource_group_id: str = None,
        storage_type: str = None,
        tag: List[main_models.DescribeFileSystemsRequestTag] = None,
        vpc_id: str = None,
    ):
        # The ID of the file system.
        # - General-purpose NAS: 31a8e4****.
        # - Extreme NAS: must start with extreme-, for example, extreme-0015****.
        # - Cloud Paralleled File System (CPFS) (locally redundant edition): must start with cpfs-, for example, cpfs-125487****.
        # - CPFS SE (zone-redundant edition): must start with cpfsse-, for example, cpfsse-022c71b134****.
        self.file_system_id = file_system_id
        # The type of the file system.
        # 
        # Valid values:
        # 
        # - all (default): Queries all types.
        # - standard: General-purpose NAS.
        # - extreme: Extreme NAS.
        # - cpfs: Cloud Parallel File Storage (locally redundant edition).
        # - cpfsse: Cloud Parallel File Storage SE (zone-redundant edition).
        # 
        # > To query multiple types, separate them with commas.
        self.file_system_type = file_system_type
        # The page number of the file system list.
        # 
        # Starting value (default): 1.
        self.page_number = page_number
        # The number of file systems to return on each page for a paged query.
        # 
        # Valid values for paging: 1 to 100.
        # 
        # Default value: 10.
        self.page_size = page_size
        # The ID of the resource group.
        # 
        # You can view the resource group ID in the [Resource Management console](https://resourcemanager.console.aliyun.com/resource-groups?).
        self.resource_group_id = resource_group_id
        # The storage type. Currently, only the specifications of CPFS for Lingjun are supported for a filtered query. Other file system types are not supported. Valid values:
        # - bm_advance_400
        # - bm_advance_400_large
        # - bm_advance_new
        # - bm_advance_100
        # - cpfslight_100
        # - bm_p100_stepsize_300
        # - bm_p400_stepsize_1
        # - bm_p400_stepsize_300
        # 
        # You can specify multiple specifications at the same time. Separate multiple specifications with commas. Example: bm_advance_400,bm_advance_new.
        self.storage_type = storage_type
        # The tags.
        self.tag = tag
        # The ID of the virtual private cloud (VPC).
        # 
        # The VPC must be the same as that of the Elastic Computing Service (ECS) server to which you want to mount the file system.
        self.vpc_id = vpc_id

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.file_system_type is not None:
            result['FileSystemType'] = self.file_system_type

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('FileSystemType') is not None:
            self.file_system_type = m.get('FileSystemType')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeFileSystemsRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class DescribeFileSystemsRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        # 
        # Limits:
        # 
        # - Valid values of N: 1 to 20.
        # - Maximum length: 128 characters.
        # - Cannot start with `aliyun` or `acs:`.
        # - Cannot contain `http://` or `https://`.
        self.key = key
        # The tag value.
        # 
        # Limits:
        # 
        # - Valid values of N: 1 to 20.
        # - Maximum length: 128 characters.
        # - Cannot start with `aliyun` or `acs:`.
        # - Cannot contain `http://` or `https://`.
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

