# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecs20140526 import models as main_models
from darabonba.model import DaraModel

class DescribeImagesRequest(DaraModel):
    def __init__(
        self,
        action_type: str = None,
        architecture: str = None,
        dry_run: bool = None,
        filter: List[main_models.DescribeImagesRequestFilter] = None,
        image_family: str = None,
        image_id: str = None,
        image_name: str = None,
        image_owner_alias: str = None,
        image_owner_id: int = None,
        instance_options: main_models.DescribeImagesRequestInstanceOptions = None,
        instance_type: str = None,
        is_public: bool = None,
        is_support_cloudinit: bool = None,
        is_support_io_optimized: bool = None,
        ostype: str = None,
        owner_account: str = None,
        owner_id: int = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        show_expired: bool = None,
        snapshot_id: str = None,
        status: str = None,
        tag: List[main_models.DescribeImagesRequestTag] = None,
        usable: bool = None,
        usage: str = None,
    ):
        # The scenario where the image is used. Valid values:
        # 
        # - CreateEcs (default): Creates an instance.
        # - ChangeOS: Replaces the system disk or operating system.
        self.action_type = action_type
        # The architecture of the image. Valid values:
        # 
        # - i386
        # - x86_64
        # - arm64
        self.architecture = architecture
        # Specifies whether to only perform a dry run on this request.
        #          
        # - true: Sends a check request and does not query resources. Check items include whether the AccessKey pair is valid, the authorization of the Resource Access Management (RAM) user, and whether required parameters are specified. If the check fails, an error is returned. If the check succeeds, the DryRunOperation error code is returned.  
        # - false: Sends a normal request. If the check succeeds, the 2XX HTTP status code is returned and resources are queried. 
        # 
        # Default value: false.
        self.dry_run = dry_run
        # The list of filter conditions used when querying resources.
        self.filter = filter
        # The name of the image family. You can set this parameter to filter images that belong to the specified image family when you query images.
        # 
        # Default value: null.
        # > For information about the image family associated with official Alibaba Cloud images, see [Overview of public images](https://help.aliyun.com/document_detail/108393.html).
        self.image_family = image_family
        # The image ID.
        # 
        # <details>
        # <summary>Naming conventions for image IDs</summary>
        # 
        # - Public images: named after the operating system version, architecture, language, and release date. For example, the image ID for the 64-bit English version of Windows Server 2008 R2 Enterprise Edition is win2008r2_64_ent_sp1_en-us_40G_alibase_20190318.vhd.
        # 
        # - Custom images, shared images, Alibaba Cloud Marketplace images, and community images: start with the letter m.
        # 
        # </details>
        self.image_id = image_id
        # The image name. Fuzzy search is supported.
        self.image_name = image_name
        # The source of the image. Valid values:
        # 
        # - system: Public images provided by Alibaba Cloud that are not published in Alibaba Cloud Marketplace. This is different from the concept of public images in the console.
        # - self: Custom images that you created.
        # - others: Shared images that are directly shared with you by other Alibaba Cloud users, and community images that are custom images made fully public and shared by any Alibaba Cloud user. Note the following:
        #     - When you search for community images, IsPublic must be set to true.
        #     - When you search for shared images, IsPublic must be set to false or left empty.
        # - marketplace: Images published in Alibaba Cloud Marketplace by Alibaba Cloud or third-party independent software vendors (ISVs). These images must be purchased together with ECS instances. Check the billing details of Alibaba Cloud Marketplace images.
        # 
        # Default value: null.
        # 
        # > A null value indicates that the results include images whose source is system, self, or others.
        self.image_owner_alias = image_owner_alias
        # The Alibaba Cloud account ID to which the image belongs. This parameter takes effect only when you query shared images and community images.
        self.image_owner_id = image_owner_id
        # The instance-related filter parameters used when querying images.
        self.instance_options = instance_options
        # The instance type for which available images are queried.
        self.instance_type = instance_type
        # Specifies whether to query published community images. Valid values:
        # 
        # - true: Queries published community images. When you set this parameter to true, ImageOwnerAlias must be set to others.
        # - false: Queries image types other than community images. The specific image types are subject to the value of the ImageOwnerAlias parameter.
        # 
        # Default value: false.
        self.is_public = is_public
        # Specifies whether the image supports cloud-init.
        self.is_support_cloudinit = is_support_cloudinit
        # Specifies whether the image can run on I/O optimized instances.
        self.is_support_io_optimized = is_support_io_optimized
        # The operating system type of the image. Valid values:
        # 
        # - windows
        # - linux
        self.ostype = ostype
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The page number of the image resources.
        # 
        # Starting value: 1.
        # 
        # Default value: 1.
        self.page_number = page_number
        # The number of entries per page in a paged query.
        # 
        # Maximum value: 100.
        # 
        # Default value: 10.
        self.page_size = page_size
        # The region ID of the image. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/25609.html) operation to query the latest list of Alibaba Cloud regions.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the enterprise resource group to which the custom image belongs. When you use this parameter to filter resources, the resource count cannot exceed 1,000.
        # 
        # > Filtering by the default resource group is not supported.
        self.resource_group_id = resource_group_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # Specifies whether the subscription image has expired.
        self.show_expired = show_expired
        # The ID of the snapshot that is used to create the custom image.
        self.snapshot_id = snapshot_id
        # The status of the images to query. Valid values:
        # 
        # - Creating: The image is being created.
        # - Waiting: The image creation task is queued.
        # - Available: The image is available.
        # - UnAvailable: The image is unavailable.
        # - CreateFailed: The image failed to be created.
        # - Deprecated: The image is deprecated.
        # - ALL: all image states.
        # 
        # Default value: Available. This parameter is required and has no default value only when Usable is used.
        # > This parameter supports multiple specific status values at the same time, separated by commas (,). When the parameter is set to ALL, images in all states can be queried. ALL cannot be used together with other status values.
        self.status = status
        # The list of tags.
        self.tag = tag
        # Specifies whether the image is available.
        # > An available image can be immediately used to create an instance. For more available scenarios, see [Image instant access feature](https://help.aliyun.com/document_detail/3044728.html).
        self.usable = usable
        # Specifies whether the image is running on an ECS instance. Valid values:
        # 
        # - instance: The image is running and used by an ECS instance.
        # - none: The image is idle and not used by any ECS instance.
        self.usage = usage

    def validate(self):
        if self.filter:
            for v1 in self.filter:
                 if v1:
                    v1.validate()
        if self.instance_options:
            self.instance_options.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_type is not None:
            result['ActionType'] = self.action_type

        if self.architecture is not None:
            result['Architecture'] = self.architecture

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        result['Filter'] = []
        if self.filter is not None:
            for k1 in self.filter:
                result['Filter'].append(k1.to_map() if k1 else None)

        if self.image_family is not None:
            result['ImageFamily'] = self.image_family

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.image_owner_alias is not None:
            result['ImageOwnerAlias'] = self.image_owner_alias

        if self.image_owner_id is not None:
            result['ImageOwnerId'] = self.image_owner_id

        if self.instance_options is not None:
            result['InstanceOptions'] = self.instance_options.to_map()

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.is_public is not None:
            result['IsPublic'] = self.is_public

        if self.is_support_cloudinit is not None:
            result['IsSupportCloudinit'] = self.is_support_cloudinit

        if self.is_support_io_optimized is not None:
            result['IsSupportIoOptimized'] = self.is_support_io_optimized

        if self.ostype is not None:
            result['OSType'] = self.ostype

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.show_expired is not None:
            result['ShowExpired'] = self.show_expired

        if self.snapshot_id is not None:
            result['SnapshotId'] = self.snapshot_id

        if self.status is not None:
            result['Status'] = self.status

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.usable is not None:
            result['Usable'] = self.usable

        if self.usage is not None:
            result['Usage'] = self.usage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionType') is not None:
            self.action_type = m.get('ActionType')

        if m.get('Architecture') is not None:
            self.architecture = m.get('Architecture')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        self.filter = []
        if m.get('Filter') is not None:
            for k1 in m.get('Filter'):
                temp_model = main_models.DescribeImagesRequestFilter()
                self.filter.append(temp_model.from_map(k1))

        if m.get('ImageFamily') is not None:
            self.image_family = m.get('ImageFamily')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('ImageOwnerAlias') is not None:
            self.image_owner_alias = m.get('ImageOwnerAlias')

        if m.get('ImageOwnerId') is not None:
            self.image_owner_id = m.get('ImageOwnerId')

        if m.get('InstanceOptions') is not None:
            temp_model = main_models.DescribeImagesRequestInstanceOptions()
            self.instance_options = temp_model.from_map(m.get('InstanceOptions'))

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('IsPublic') is not None:
            self.is_public = m.get('IsPublic')

        if m.get('IsSupportCloudinit') is not None:
            self.is_support_cloudinit = m.get('IsSupportCloudinit')

        if m.get('IsSupportIoOptimized') is not None:
            self.is_support_io_optimized = m.get('IsSupportIoOptimized')

        if m.get('OSType') is not None:
            self.ostype = m.get('OSType')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('ShowExpired') is not None:
            self.show_expired = m.get('ShowExpired')

        if m.get('SnapshotId') is not None:
            self.snapshot_id = m.get('SnapshotId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeImagesRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('Usable') is not None:
            self.usable = m.get('Usable')

        if m.get('Usage') is not None:
            self.usage = m.get('Usage')

        return self

class DescribeImagesRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the image. Valid values of N: 1 to 20.
        # 
        # When you use a single tag to filter resources, the resource count under the tag cannot exceed 1,000. When you use multiple tags to filter resources, the resource count of queried resources that attach all the specified tags cannot exceed 1,000. If the resource count exceeds 1,000, use the [ListTagResources](https://help.aliyun.com/document_detail/110425.html) operation to query the resources.
        self.key = key
        # The tag value of the image. Valid values of N: 1 to 20.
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

class DescribeImagesRequestInstanceOptions(DaraModel):
    def __init__(
        self,
        cpu_platform: List[str] = None,
    ):
        # The CPU platform on which the instance runs. This parameter is valid only for instances of cross-platform instance types. Valid values:
        # 
        # - intel
        # - amd
        self.cpu_platform = cpu_platform

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu_platform is not None:
            result['CpuPlatform'] = self.cpu_platform

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CpuPlatform') is not None:
            self.cpu_platform = m.get('CpuPlatform')

        return self

class DescribeImagesRequestFilter(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The filter key used when querying resources. Valid values:
        # 
        # - When this parameter is set to `CreationStartTime`, you can query the resources created after the specified point in time (`Filter.N.Value`).
        # - When this parameter is set to `CreationEndTime`, you can query the resources created before the specified point in time (`Filter.N.Value`).
        # - When this parameter is set to `NetworkType`, you can query the resources of the specified network type.
        # - When this parameter is set to any of the following values: `CpuOnlineUpgrade`, `CpuOnlineDowngrade`, `MemoryOnlineUpgrade`, and `MemoryOnlineDowngrade`, you can query whether the specified image supports CPU or memory hot-plugging.
        # 
        # Default value: null.
        self.key = key
        # The filter value used when querying resources.
        # - When `Filter.N.Key` is set to `CreationStartTime` or `CreationEndTime`, the format is `yyyy-MM-ddTHH:mmZ`. The time is displayed in UTC+0.
        # - When `Filter.N.Key` is set to `NetworkType`, valid values for the network type include `vpc` and `classic`.
        # 
        # - When `Filter.N.Key` is set to `CpuOnlineUpgrade`, `CpuOnlineDowngrade`, `MemoryOnlineUpgrade`, or `MemoryOnlineDowngrade`, valid values are `supported` and `unsupported`.
        # 
        # Default value: null.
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

