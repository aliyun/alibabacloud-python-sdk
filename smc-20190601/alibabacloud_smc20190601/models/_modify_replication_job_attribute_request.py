# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_smc20190601 import models as main_models
from darabonba.model import DaraModel

class ModifyReplicationJobAttributeRequest(DaraModel):
    def __init__(
        self,
        container_namespace: str = None,
        container_repository: str = None,
        container_tag: str = None,
        data_disk: List[main_models.ModifyReplicationJobAttributeRequestDataDisk] = None,
        description: str = None,
        frequency: int = None,
        image_name: str = None,
        instance_id: str = None,
        instance_ram_role: str = None,
        instance_type: str = None,
        job_id: str = None,
        launch_parameters: str = None,
        launch_template_id: str = None,
        launch_template_version: str = None,
        max_number_of_image_to_keep: int = None,
        name: str = None,
        net_mode: int = None,
        owner_id: int = None,
        replication_parameters: str = None,
        resource_owner_account: str = None,
        scheduled_start_time: str = None,
        system_disk_part: List[main_models.ModifyReplicationJobAttributeRequestSystemDiskPart] = None,
        system_disk_size: int = None,
        target_type: str = None,
        v_switch_id: str = None,
        valid_time: str = None,
        vpc_id: str = None,
    ):
        # The Docker namespace. For more information about Docker container images, see [Container Registry](https://help.aliyun.com/document_detail/60744.html).
        self.container_namespace = container_namespace
        # The Docker image repository. For more information about Docker container images, see [Container Registry](https://help.aliyun.com/document_detail/60744.html).
        self.container_repository = container_repository
        # The Docker image tag. For more information about Docker container images, see [Container Registry](https://help.aliyun.com/document_detail/60744.html).
        self.container_tag = container_tag
        # The list of data cloud disks.
        self.data_disk = data_disk
        # The description of the migration task. The description must be 2 to 128 characters in length and start with a letter or a Chinese character. It cannot start with `http://` or `https://`. It can contain digits, colons (:), underscores (_), and hyphens (-).
        self.description = description
        # The interval at which the incremental migration task runs. Unit: hours. Valid values: 1 to 168.
        # 
        # This parameter is required when the `RunOnce` parameter is set to false.
        self.frequency = frequency
        # The name of the destination image delivered by the migration task. The name of the destination image must meet the following requirements:
        # 
        # - The image name must be unique within the same Alibaba Cloud region.
        # - It must be 2 to 128 characters in length, must start with a letter or a Chinese character, and cannot start with `http://` or `https://`. It can contain digits, half-width colons (:), underscores (_), and hyphens (-).
        # 
        # > If an image with the same name already exists in the current region when the migration task is running, the system automatically appends the migration task ID (JobId) to the image name as a suffix, such as ImageName-JobId.
        self.image_name = image_name
        # The target instance ID.
        self.instance_id = instance_id
        # The name of the RAM role for the instance.
        self.instance_ram_role = instance_ram_role
        # The instance type of the intermediate instance.
        # 
        # You can call the [DescribeInstanceTypes](https://help.aliyun.com/document_detail/25620.html) operation to query the instance types provided by Elastic Compute Service (ECS) servers.
        # 
        # - If you specify this parameter, the system uses this instance type to create the intermediate instance. If the inventory of this instance type is insufficient, the migration task fails to be created.
        # - If you do not specify this parameter, the system by default selects an instance type in a specific order to create the intermediate instance. For more information, see [SMC FAQ: What are the instance types of intermediate instances?](https://help.aliyun.com/document_detail/121707.html).
        self.instance_type = instance_type
        # The ID of the migration task.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The LaunchParameters parameter takes effect only when TargetType is set to NewInstance.
        self.launch_parameters = launch_parameters
        # The ID of the instance launch template.
        self.launch_template_id = launch_template_id
        # The version of the instance launch template.
        self.launch_template_version = launch_template_version
        # The maximum number of images retained by default for the incremental migration task. Valid values: 1 to 10.
        # 
        # This parameter is required when the `RunOnce` parameter is set to false.
        self.max_number_of_image_to_keep = max_number_of_image_to_keep
        # The name of the migration task. The name must meet the following requirements:
        # 
        # - The task name must be unique.
        # - The name must be 2 to 128 characters in length. It must start with a letter or a Chinese character and cannot start with `http://` or `https://`. It can contain digits, colons (:), underscores (_), and hyphens (-).
        self.name = name
        # The network mode for data transmission. Valid values:
        # 
        # - 0: Internet transmission mode. This mode requires that your source server can access the Internet. Migration data is transmitted over the Internet.
        # - 2: Internal network transmission mode. If you select this mode, you must specify the VSwitchId parameter. The VpcId parameter is optional because the service can query it internally through an API operation.
        self.net_mode = net_mode
        self.owner_id = owner_id
        # The parameter information of the replication driver. The parameter information is a JSON-formatted key-value pair with fixed keys. Maximum length: 2,048 characters.
        # 
        # A replication driver is a tool used to replicate data from the source server to the intermediate instance. Different replication drivers may support different parameters. The SMT replication driver currently supports the following parameters:
        # 
        # - bandwidth_limit: the bandwidth limit for transmission speed.
        # - compress_level: the compression ratio for transmission.
        # - checksum: specifies whether to enable checksum verification.
        # 
        # For the values of the replication driver, see the `SourceServers.ReplicationDriver` response parameter in [DescribeSourceServers](https://help.aliyun.com/document_detail/2402126.html).
        self.replication_parameters = replication_parameters
        self.resource_owner_account = resource_owner_account
        # The scheduled start time of the migration task. SMC automatically starts the migration task at the specified time.
        # 
        # The time must follow the ISO 8601 standard and use UTC. The format is YYYY-MM-DDThh:mm:ssZ. For example, 2018-01-01T12:00:00Z indicates 20:00:00 on January 1, 2018 (UTC+8).
        # 
        # > If the start time is left empty, SMC does not automatically start the migration task. You must call the [StartReplicationJob](https://help.aliyun.com/document_detail/121823.html) operation to start the task.
        self.scheduled_start_time = scheduled_start_time
        # The partition list of the system cloud disk.
        self.system_disk_part = system_disk_part
        # The size of the system cloud disk on the target ECS instance. Unit: GiB. Valid values: 20 to 500.
        # 
        # > The value of this parameter must be greater than the actual used space of the system cloud disk on the source server. For example, if the source system cloud disk is 500 GiB in size and 100 GiB is actually used, the value of this parameter must be greater than 100 GiB.
        self.system_disk_size = system_disk_size
        # The target type for migration delivery. This parameter can only be modified before the migration task is started. Valid values:
        # - Image: After the migration succeeds, Server Migration Center (SMC) generates an Alibaba Cloud image for your source server. You can use this image to create an ECS instance to complete the migration to Alibaba Cloud.
        # - ContainerImage: After the migration succeeds, SMC generates a container image for your source server. You can use this image in Container Registry.
        # - TargetInstance: After the migration succeeds, SMC migrates your migration source directly to the target instance. When you set this parameter to TargetInstance, you must also specify the `InstanceId` parameter.
        # 
        # > - The value of this parameter is not case-sensitive.
        # - Windows and ARM-based operating systems do not support migration to container images.
        self.target_type = target_type
        # The ID of the vSwitch in the specified VPC.
        self.v_switch_id = v_switch_id
        # The expiration time of the migration task. Valid values: 7 days to 90 days after the migration task is created.
        # 
        # - The expiration time can only be modified when the migration task is in the Ready, Running, Stopped, InError, or Waiting state.
        # - The expiration time must follow the ISO 8601 standard and use UTC. The format is `YYYY-MM-DDThh:mm:ssZ`. For example, 2018-01-01T12:00:00Z indicates 20:00:00 on January 1, 2018 (UTC+8).
        # - If the expiration time is left empty, the task is valid indefinitely.
        # - After the task expires, it is marked as expired and retained for 7 days. The system automatically cleans it up after 7 days.
        # 
        # Default value: 30 days after the migration task is created, which means the default validity period of the migration task is 30 days after creation.
        self.valid_time = valid_time
        # The ID of the VPC that is configured with Express Connect or a VPN gateway.
        self.vpc_id = vpc_id

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()
        if self.system_disk_part:
            for v1 in self.system_disk_part:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.launch_parameters is not None:
            result['LaunchParameters'] = self.launch_parameters

        if self.launch_template_id is not None:
            result['LaunchTemplateId'] = self.launch_template_id

        if self.launch_template_version is not None:
            result['LaunchTemplateVersion'] = self.launch_template_version

        if self.max_number_of_image_to_keep is not None:
            result['MaxNumberOfImageToKeep'] = self.max_number_of_image_to_keep

        if self.name is not None:
            result['Name'] = self.name

        if self.net_mode is not None:
            result['NetMode'] = self.net_mode

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.replication_parameters is not None:
            result['ReplicationParameters'] = self.replication_parameters

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.scheduled_start_time is not None:
            result['ScheduledStartTime'] = self.scheduled_start_time

        result['SystemDiskPart'] = []
        if self.system_disk_part is not None:
            for k1 in self.system_disk_part:
                result['SystemDiskPart'].append(k1.to_map() if k1 else None)

        if self.system_disk_size is not None:
            result['SystemDiskSize'] = self.system_disk_size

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
        if m.get('ContainerNamespace') is not None:
            self.container_namespace = m.get('ContainerNamespace')

        if m.get('ContainerRepository') is not None:
            self.container_repository = m.get('ContainerRepository')

        if m.get('ContainerTag') is not None:
            self.container_tag = m.get('ContainerTag')

        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.ModifyReplicationJobAttributeRequestDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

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

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('LaunchParameters') is not None:
            self.launch_parameters = m.get('LaunchParameters')

        if m.get('LaunchTemplateId') is not None:
            self.launch_template_id = m.get('LaunchTemplateId')

        if m.get('LaunchTemplateVersion') is not None:
            self.launch_template_version = m.get('LaunchTemplateVersion')

        if m.get('MaxNumberOfImageToKeep') is not None:
            self.max_number_of_image_to_keep = m.get('MaxNumberOfImageToKeep')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NetMode') is not None:
            self.net_mode = m.get('NetMode')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ReplicationParameters') is not None:
            self.replication_parameters = m.get('ReplicationParameters')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ScheduledStartTime') is not None:
            self.scheduled_start_time = m.get('ScheduledStartTime')

        self.system_disk_part = []
        if m.get('SystemDiskPart') is not None:
            for k1 in m.get('SystemDiskPart'):
                temp_model = main_models.ModifyReplicationJobAttributeRequestSystemDiskPart()
                self.system_disk_part.append(temp_model.from_map(k1))

        if m.get('SystemDiskSize') is not None:
            self.system_disk_size = m.get('SystemDiskSize')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ValidTime') is not None:
            self.valid_time = m.get('ValidTime')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class ModifyReplicationJobAttributeRequestSystemDiskPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        device: str = None,
        size_bytes: int = None,
    ):
        # Specifies whether to enable block replication for partition N on the target system cloud disk. Valid values:
        # - true
        # - false
        self.block = block
        # The device identifier of partition N on the target system cloud disk.
        # > For the actual value of N, refer to the partition device identifier of the migration source.
        self.device = device
        # The size of partition N on the target system cloud disk. Unit: bytes. Default value: the size of the corresponding partition on the source system cloud disk.
        # > The size of a partition cannot exceed the size of the system cloud disk, and the total size of all partitions on the system cloud disk cannot exceed the size of the system cloud disk.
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

class ModifyReplicationJobAttributeRequestDataDisk(DaraModel):
    def __init__(
        self,
        index: int = None,
        part: List[main_models.ModifyReplicationJobAttributeRequestDataDiskPart] = None,
        size: int = None,
    ):
        # The index of the data cloud disk on the target ECS instance. Valid values: 1 to 16.
        # 
        # The initial value is 1.
        # 
        # > You can only create target data cloud disks for data cloud disks that exist on the source server.
        self.index = index
        # The partition list.
        self.part = part
        # The size of the data cloud disk on the target ECS instance. Unit: GiB. Valid values: 20 to 32768.
        # 
        # > The value of this parameter must be greater than the actual used space of the data cloud disk on the source server. For example, if the source data cloud disk is 500 GiB in size and 100 GiB is actually used, the value of this parameter must be greater than 100 GiB.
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
                temp_model = main_models.ModifyReplicationJobAttributeRequestDataDiskPart()
                self.part.append(temp_model.from_map(k1))

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class ModifyReplicationJobAttributeRequestDataDiskPart(DaraModel):
    def __init__(
        self,
        block: bool = None,
        device: str = None,
        size_bytes: int = None,
    ):
        # Specifies whether to enable block replication for partition N on target data cloud disk N. Valid values:
        # - true
        # - false
        self.block = block
        # The device identifier of partition N on target data cloud disk N.
        # > For the actual value of N, refer to the partition device identifier of the migration source.
        self.device = device
        # The size of partition N on target data cloud disk N. Unit: bytes. Default value: the size of the corresponding partition on the source data cloud disk.
        # > The size of a partition cannot exceed the size of the data cloud disk, and the total size of all partitions on the same data cloud disk cannot exceed the size of the data cloud disk.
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

