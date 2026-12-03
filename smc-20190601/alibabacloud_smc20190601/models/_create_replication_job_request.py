# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class CreateReplicationJobRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        container_namespace: str = None,
        container_repository: str = None,
        container_tag: str = None,
        data_disk: List[main_models.CreateReplicationJobRequestDataDisk] = None,
        description: str = None,
        disks: main_models.CreateReplicationJobRequestDisks = None,
        frequency: int = None,
        image_name: str = None,
        instance_id: str = None,
        instance_ram_role: str = None,
        instance_type: str = None,
        job_type: int = None,
        launch_parameters: str = None,
        launch_template_id: str = None,
        launch_template_version: str = None,
        license_type: str = None,
        max_number_of_image_to_keep: int = None,
        name: str = None,
        net_mode: int = None,
        owner_id: int = None,
        region_id: str = None,
        replication_parameters: str = None,
        resource_group_id: str = None,
        resource_owner_account: str = None,
        run_once: bool = None,
        scheduled_start_time: str = None,
        source_id: str = None,
        system_disk_part: List[main_models.CreateReplicationJobRequestSystemDiskPart] = None,
        system_disk_size: int = None,
        tag: List[main_models.CreateReplicationJobRequestTag] = None,
        target_type: str = None,
        v_switch_id: str = None,
        valid_time: str = None,
        vpc_id: str = None,
    ):
        # Ensures the idempotence of the request. You can generate a parameter value of up to 64 ASCII characters from the client and assign the value to ClientToken to ensure the idempotence of retried requests. For more information, see [How to ensure idempotence](https://help.aliyun.com/document_detail/25693.html).
        self.client_token = client_token
        # The namespace of Docker. For more information about Docker container images, see [Container Registry](https://help.aliyun.com/document_detail/60744.html).
        self.container_namespace = container_namespace
        # The image repository of Docker. For more information about Docker container images, see [Container Registry](https://help.aliyun.com/document_detail/60744.html).
        self.container_repository = container_repository
        # The image tag of Docker. For more information about Docker container images, see [Container Registry](https://help.aliyun.com/document_detail/60744.html).
        self.container_tag = container_tag
        # The list of data cloud disk information.
        self.data_disk = data_disk
        # The description of the migration task.
        # 
        # The description must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It cannot start with `http://` or `https://`. It can contain digits, colons (:), underscores (_), and hyphens (-).
        self.description = description
        # The disk information.
        self.disks = disks
        # The time interval at which the incremental migration task runs. Unit: hours. Valid values: 1 to 168.
        # 
        # This parameter is required when the RunOnce parameter is set to false.
        # 
        # Default value: none.
        self.frequency = frequency
        # The name of the destination Alibaba Cloud image delivered by the migration task. The name of the destination image must meet the following requirements:
        # 
        # - The image name must be unique within the same Alibaba Cloud region.
        # - The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It cannot start with `http://` or `https://`. It can contain digits, colons (:), underscores (_), and hyphens (-).
        # 
        # > During the execution of the migration task, if an image with the same name already exists in the current region, the system automatically appends the migration task ID (JobId) to the image name as a suffix. Example: ImageName_j-2zexxxxxxxxxxxxx.
        self.image_name = image_name
        # The ID of the target instance.
        self.instance_id = instance_id
        # The name of the instance RAM role.
        self.instance_ram_role = instance_ram_role
        # The instance type of the intermediate instance.
        # 
        # You can call the [DescribeInstanceTypes](https://help.aliyun.com/document_detail/25620.html) operation to query the instance types provided by ECS servers.
        # 
        # - If you specify this parameter, the system uses this instance type to create the intermediate instance. If the inventory of this instance type is insufficient, the creation of the migration task fails.
        # - If you do not specify this parameter, the system selects an instance type in a specific order to create the intermediate instance by default. For more information, see [What are the instance types of intermediate instances?](https://help.aliyun.com/document_detail/121707.html) in the SMC FAQ.
        self.instance_type = instance_type
        # The type of the migration task. Valid values:
        # 
        # - 0: server migration.
        # - 1: operating system migration.
        # - 2: cross-zone migration.
        # - 3: VMware agentless migration.
        # - 8: scale-in migration.
        self.job_type = job_type
        # The launch parameters. This parameter is required when TargetType is set to NewInstance.
        self.launch_parameters = launch_parameters
        # The ID of the instance launch template.
        self.launch_template_id = launch_template_id
        # The version of the instance launch template.
        self.launch_template_version = launch_template_version
        # The license type. Valid values:
        # 
        # - Empty value: no license.
        # - BYOL: Bring Your Own License.
        # 
        # For more information, see [SMC FAQ](https://help.aliyun.com/document_detail/121707.html).
        self.license_type = license_type
        # The maximum number of images retained by default for the incremental migration task. Valid values: 1 to 10.
        # 
        # This parameter is required when the RunOnce parameter is set to false.
        # 
        # Default value: none.
        self.max_number_of_image_to_keep = max_number_of_image_to_keep
        # The name of the migration task. The name must meet the following requirements:
        # 
        # - The task name must be unique.
        # - The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It cannot start with `http://` or `https://`. It can contain digits, colons (:), underscores (_), and hyphens (-).
        self.name = name
        # The network mode for data transmission. Valid values:
        # 
        # - 0: Internet transmission mode. In this mode, your source server must be able to access the Internet, and the migration data is transmitted over the Internet.
        # - 2: Internal network transmission mode. If you select this mode, you must set the VSwitchId parameter. The VpcId parameter is optional because the service can query it internally through an API operation.
        # 
        # Default value: 0.
        self.net_mode = net_mode
        self.owner_id = owner_id
        # The ID of the destination Alibaba Cloud region to which the migration source is migrated.
        # 
        # For example, if you want to migrate the source server to Hangzhou, the corresponding Alibaba Cloud region ID is `cn-hangzhou`. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/25609.html) operation to query the latest list of Alibaba Cloud regions.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The parameter information of the replication driver. The parameter information is in the JSON format and consists of fixed key-value pairs. Maximum length: 2,048 characters.
        # 
        # A replication driver is a tool used to replicate data from the source server to the intermediate instance. Different replication drivers may support different parameters. The SMT replication driver currently supports the following parameters:
        # - bandwidth_limit: the bandwidth limit for the transmission speed.
        # - compress_level: the compression ratio for the transmission.
        # - checksum: specifies whether to enable checksum verification.
        # 
        # For the valid values of the replication driver, see the SourceServers.ReplicationDriver response parameter in [DescribeSourceServers](https://help.aliyun.com/document_detail/121818.html).
        self.replication_parameters = replication_parameters
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        self.resource_owner_account = resource_owner_account
        # Specifies whether to create a one-time migration task or an incremental migration task. Valid values:
        # 
        # - true: one-time migration task. After the task is created, it is executed only once. This is the default value.
        # 
        # - false: incremental migration task. After the task is created, it is automatically executed on a periodic basis based on the value of the Frequency parameter. You can use an incremental migration task to synchronize incremental data from the source server to Alibaba Cloud without interrupting your business, and generate a full data image of the source server at the time the task runs.
        # 
        # > You can specify this parameter only when you create a migration task. After the parameter is specified, it cannot be changed.
        self.run_once = run_once
        # The execution time of the migration task. The value of this parameter must meet the following requirements:
        # 
        # - The time must follow the ISO 8601 standard and use the UTC+0 time zone. The format is YYYY-MM-DDThh:mm:ssZ. For example, 2018-01-01T12:00:00Z specifies 20:00:00 on January 1, 2018 (UTC+8).
        # - The time must be later than the current time and within 30 days.
        # 
        # > If this parameter is left empty, SMC does not start the migration task. You must call the [StartReplicationJob](https://help.aliyun.com/document_detail/121823.html) operation to start the task.
        self.scheduled_start_time = scheduled_start_time
        # The ID of the migration source.
        # 
        # This parameter is required.
        self.source_id = source_id
        # The partition information of the system cloud disk.
        self.system_disk_part = system_disk_part
        # The size of the system cloud disk of the target ECS server. Unit: GiB. Valid values: 20 to 2048.
        # 
        # > The value of this parameter must be greater than the actual used space of the system cloud disk on the migration source. For example, if the size of the source system cloud disk is 500 GiB and the actual used space is 100 GiB, the value of this parameter must be greater than 100 GiB.
        self.system_disk_size = system_disk_size
        # The list of tags.
        self.tag = tag
        # The type of the migration target delivered by the migration task. Valid values:
        # - Image: After the migration succeeds, Server Migration Center (SMC) generates an Alibaba Cloud image for your migration source.
        # - ContainerImage: After the migration succeeds, SMC generates a Docker container image for your migration source.
        # - TargetInstance: After the migration succeeds, SMC migrates your migration source directly to the target instance. When you specify the value for this parameter, you must also specify the InstanceId parameter.
        self.target_type = target_type
        # The ID of the vSwitch in the specified VPC.
        # 
        # This parameter is required when you migrate data over a VPC internal network.
        self.v_switch_id = v_switch_id
        # The expiration time of the migration task. Valid values: 7 days to 90 days after the migration task is created.
        # 
        # - The expiration time must follow the ISO 8601 standard and use the UTC+0 time zone. The format is YYYY-MM-DDThh:mm:ssZ. For example, 2018-01-01T12:00:00Z specifies 20:00:00 on January 1, 2018 (UTC+8).
        # - If the expiration time is left empty, the task is valid indefinitely.
        # - After a task expires, it is marked as Expired and retained for 7 days. The system automatically cleans up the task after 7 days.
        # 
        # Default value: 30 days after the migration task is created. This indicates that the default validity period of the migration task is 30 days after creation.
        self.valid_time = valid_time
        # The ID of the virtual private cloud (VPC) that is configured with Express Connect or a VPN gateway.
        self.vpc_id = vpc_id

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()
        if self.disks:
            self.disks.validate()
        if self.system_disk_part:
            for v1 in self.system_disk_part:
                 if v1:
                    v1.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.container_namespace is not None:
            result['ContainerNamespace'] = self.container_namespace

        if self.container_repository is not None:
            result['ContainerRepository'] = self.container_repository

        if self.container_tag is not None:
            result['ContainerTag'] = self.container_tag

        result['DataDisk'] = []
        if self.data_disk is not None:
            for k1 in self.data_disk:
                result['DataDisk'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.disks is not None:
            result['Disks'] = self.disks.to_map()

        if self.frequency is not None:
            result['Frequency'] = self.frequency

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_ram_role is not None:
            result['InstanceRamRole'] = self.instance_ram_role

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.launch_parameters is not None:
            result['LaunchParameters'] = self.launch_parameters

        if self.launch_template_id is not None:
            result['LaunchTemplateId'] = self.launch_template_id

        if self.launch_template_version is not None:
            result['LaunchTemplateVersion'] = self.launch_template_version

        if self.license_type is not None:
            result['LicenseType'] = self.license_type

        if self.max_number_of_image_to_keep is not None:
            result['MaxNumberOfImageToKeep'] = self.max_number_of_image_to_keep

        if self.name is not None:
            result['Name'] = self.name

        if self.net_mode is not None:
            result['NetMode'] = self.net_mode

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.replication_parameters is not None:
            result['ReplicationParameters'] = self.replication_parameters

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.run_once is not None:
            result['RunOnce'] = self.run_once

        if self.scheduled_start_time is not None:
            result['ScheduledStartTime'] = self.scheduled_start_time

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        result['SystemDiskPart'] = []
        if self.system_disk_part is not None:
            for k1 in self.system_disk_part:
                result['SystemDiskPart'].append(k1.to_map() if k1 else None)

        if self.system_disk_size is not None:
            result['SystemDiskSize'] = self.system_disk_size

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.valid_time is not None:
            result['ValidTime'] = self.valid_time

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ContainerNamespace') is not None:
            self.container_namespace = m.get('ContainerNamespace')

        if m.get('ContainerRepository') is not None:
            self.container_repository = m.get('ContainerRepository')

        if m.get('ContainerTag') is not None:
            self.container_tag = m.get('ContainerTag')

        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.CreateReplicationJobRequestDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Disks') is not None:
            temp_model = main_models.CreateReplicationJobRequestDisks()
            self.disks = temp_model.from_map(m.get('Disks'))

        if m.get('Frequency') is not None:
            self.frequency = m.get('Frequency')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceRamRole') is not None:
            self.instance_ram_role = m.get('InstanceRamRole')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('LaunchParameters') is not None:
            self.launch_parameters = m.get('LaunchParameters')

        if m.get('LaunchTemplateId') is not None:
            self.launch_template_id = m.get('LaunchTemplateId')

        if m.get('LaunchTemplateVersion') is not None:
            self.launch_template_version = m.get('LaunchTemplateVersion')

        if m.get('LicenseType') is not None:
            self.license_type = m.get('LicenseType')

        if m.get('MaxNumberOfImageToKeep') is not None:
            self.max_number_of_image_to_keep = m.get('MaxNumberOfImageToKeep')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NetMode') is not None:
            self.net_mode = m.get('NetMode')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ReplicationParameters') is not None:
            self.replication_parameters = m.get('ReplicationParameters')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('RunOnce') is not None:
            self.run_once = m.get('RunOnce')

        if m.get('ScheduledStartTime') is not None:
            self.scheduled_start_time = m.get('ScheduledStartTime')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        self.system_disk_part = []
        if m.get('SystemDiskPart') is not None:
            for k1 in m.get('SystemDiskPart'):
                temp_model = main_models.CreateReplicationJobRequestSystemDiskPart()
                self.system_disk_part.append(temp_model.from_map(k1))

        if m.get('SystemDiskSize') is not None:
            self.system_disk_size = m.get('SystemDiskSize')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateReplicationJobRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ValidTime') is not None:
            self.valid_time = m.get('ValidTime')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class CreateReplicationJobRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the migration task. Valid values of N: 1 to 20.
        # 
        # Once specified, this value cannot be an empty string. It can be up to 128 characters in length and cannot start with `aliyun`, `acs:`, `http://`, or `https://`.
        self.key = key
        # The tag value of the migration task. Valid values of N: 1 to 20.
        # 
        # Once specified, this value can be an empty string. It can be up to 128 characters in length and cannot start with `aliyun`, `acs:`, `http://`, or `https://`.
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

class CreateReplicationJobRequestSystemDiskPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        device: str = None,
        size_bytes: int = None,
    ):
        # Specifies whether to enable block replication for system cloud disk partition N. Valid values:
        # - true
        # - false
        # 
        # Default value: true.
        self.block = block
        # The device identifier of destination system cloud disk partition N. For the actual value of N, refer to the partition device identifier of the migration source.
        # > When SystemDiskPart.N.SizeBytes is not empty, this parameter cannot be empty.
        self.device = device
        # The size of system cloud disk partition N. Unit: bytes. Default value: the size of the source system cloud disk partition.
        # > - The size of a partition cannot exceed the size of the system cloud disk, and the sum of the sizes of all partitions on the system cloud disk cannot exceed the size of the system cloud disk.
        # - When SystemDiskPart.N.Device is not empty, this parameter cannot be empty.
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.device is not None:
            result['Device'] = self.device

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

class CreateReplicationJobRequestDisks(DaraModel):
    def __init__(
        self,
        data: List[main_models.CreateReplicationJobRequestDisksData] = None,
        system: main_models.CreateReplicationJobRequestDisksSystem = None,
    ):
        # The partition information of the data cloud disk.
        self.data = data
        # The system cloud disk information.
        self.system = system

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()
        if self.system:
            self.system.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.system is not None:
            result['System'] = self.system.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.CreateReplicationJobRequestDisksData()
                self.data.append(temp_model.from_map(k1))

        if m.get('System') is not None:
            temp_model = main_models.CreateReplicationJobRequestDisksSystem()
            self.system = temp_model.from_map(m.get('System'))

        return self

class CreateReplicationJobRequestDisksSystem(DaraModel):
    def __init__(
        self,
        lvm: bool = None,
        part: List[main_models.CreateReplicationJobRequestDisksSystemPart] = None,
        size: int = None,
    ):
        # Specifies whether to use Logical Volume Manager (LVM). Valid values:
        # 
        # - true: uses LVM.
        # 
        # - false: does not use LVM.
        # 
        # LVM is not supported in the following scenarios:
        #   - The migration source runs a Windows operating system.
        #   - The system cloud disk does not have a boot partition.
        # 
        # If LVM is enabled, this feature does not take effect in the following scenarios:
        # 
        #   - The migration source does not support lvm2 or the lvm2 package is not installed.
        # 
        #   - The migration source runs a Debian operating system with a kernel version of 3.x or earlier, and a disk mounted with the XFS file system.
        self.lvm = lvm
        # The partition information of the system cloud disk.
        self.part = part
        # The size of the system cloud disk on the migration source. Unit: GiB. Valid values: 20 to 32768.
        # 
        # > The value of this parameter must be greater than the actual used space of the system cloud disk on the source server. For example, if the size of the source system cloud disk is 500 GiB and the actual used space is 100 GiB, the value of this parameter must be greater than 100 GiB.
        self.size = size

    def validate(self):
        if self.part:
            for v1 in self.part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lvm is not None:
            result['LVM'] = self.lvm

        result['Part'] = []
        if self.part is not None:
            for k1 in self.part:
                result['Part'].append(k1.to_map() if k1 else None)

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LVM') is not None:
            self.lvm = m.get('LVM')

        self.part = []
        if m.get('Part') is not None:
            for k1 in m.get('Part'):
                temp_model = main_models.CreateReplicationJobRequestDisksSystemPart()
                self.part.append(temp_model.from_map(k1))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class CreateReplicationJobRequestDisksSystemPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        path: str = None,
        size_bytes: int = None,
    ):
        # Specifies whether to enable block replication for the system cloud disk partition.
        self.block = block
        # The path of the system cloud disk partition.
        self.path = path
        # The size of the system cloud disk partition. Unit: bytes.
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

class CreateReplicationJobRequestDisksData(DaraModel):
    def __init__(
        self,
        disk_id: str = None,
        lvm: bool = None,
        part: List[main_models.CreateReplicationJobRequestDisksDataPart] = None,
        size: int = None,
    ):
        # The ID of the data cloud disk.
        self.disk_id = disk_id
        # Specifies whether to use LVM for the data cloud disk. Valid values:
        # 
        # - true: uses LVM.
        # 
        # - false: does not use LVM.
        self.lvm = lvm
        # The partition information of the data cloud disk.
        self.part = part
        # The size of the data cloud disk on the migration source. Unit: GiB.
        self.size = size

    def validate(self):
        if self.part:
            for v1 in self.part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_id is not None:
            result['DiskId'] = self.disk_id

        if self.lvm is not None:
            result['LVM'] = self.lvm

        result['Part'] = []
        if self.part is not None:
            for k1 in self.part:
                result['Part'].append(k1.to_map() if k1 else None)

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskId') is not None:
            self.disk_id = m.get('DiskId')

        if m.get('LVM') is not None:
            self.lvm = m.get('LVM')

        self.part = []
        if m.get('Part') is not None:
            for k1 in m.get('Part'):
                temp_model = main_models.CreateReplicationJobRequestDisksDataPart()
                self.part.append(temp_model.from_map(k1))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class CreateReplicationJobRequestDisksDataPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        path: str = None,
        size_bytes: int = None,
    ):
        # Specifies whether to enable block replication for the data cloud disk partition. Valid values:
        # 
        # - true: enables block replication for the data cloud disk partition.
        # - false: disables block replication for the data cloud disk partition.
        self.block = block
        # The path of the data cloud disk partition.
        self.path = path
        # The size of the data cloud disk partition. Unit: bytes.
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.path is not None:
            result['Path'] = self.path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

class CreateReplicationJobRequestDataDisk(DaraModel):
    def __init__(
        self,
        index: int = None,
        part: List[main_models.CreateReplicationJobRequestDataDiskPart] = None,
        size: int = None,
    ):
        # The sequence number of the data cloud disk of the target ECS server. The initial value is 1. Valid values: 1 to 16.
        # 
        # > You can only create target data cloud disks for the data cloud disks that exist on the migration source.
        self.index = index
        # The list of partitions.
        self.part = part
        # The size of the data cloud disk of the target ECS server. Unit: GiB. Valid values: 20 to 32768.
        # > The value of this parameter must be greater than the actual used space of the data cloud disk on the migration source. For example, if the size of the source data cloud disk is 500 GiB and the actual used space is 100 GiB, the value of this parameter must be greater than 100 GiB.
        self.size = size

    def validate(self):
        if self.part:
            for v1 in self.part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.index is not None:
            result['Index'] = self.index

        result['Part'] = []
        if self.part is not None:
            for k1 in self.part:
                result['Part'].append(k1.to_map() if k1 else None)

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Index') is not None:
            self.index = m.get('Index')

        self.part = []
        if m.get('Part') is not None:
            for k1 in m.get('Part'):
                temp_model = main_models.CreateReplicationJobRequestDataDiskPart()
                self.part.append(temp_model.from_map(k1))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class CreateReplicationJobRequestDataDiskPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        device: str = None,
        size_bytes: int = None,
    ):
        # Specifies whether to enable block replication for partition N on data cloud disk N. Valid values:
        # - true
        # - false
        # 
        # Default value: true.
        self.block = block
        # The device identifier of partition N on destination data cloud disk N. For the actual value of N, refer to the partition device identifier of the migration source.
        # > When DataDisk.N.Part.N.SizeBytes is not empty, this parameter cannot be empty.
        self.device = device
        # The size of partition N on destination data cloud disk N. Unit: bytes. Default value: the size of the source data cloud disk partition.
        # > - The size of a partition cannot exceed the size of the data cloud disk, and the sum of the sizes of all partitions on the same data cloud disk cannot exceed the size of the data cloud disk.
        # - When DataDisk.N.Part.N.Device is not empty, this parameter cannot be empty.
        self.size_bytes = size_bytes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.block is not None:
            result['Block'] = self.block

        if self.device is not None:
            result['Device'] = self.device

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Block') is not None:
            self.block = m.get('Block')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        return self

