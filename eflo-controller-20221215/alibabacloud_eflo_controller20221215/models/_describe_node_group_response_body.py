# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eflo_controller20221215 import models as main_models
from darabonba.model import DaraModel

class DescribeNodeGroupResponseBody(DaraModel):
    def __init__(
        self,
        az: str = None,
        cluster_id: str = None,
        cluster_name: str = None,
        create_time: str = None,
        file_system_mount_enabled: bool = None,
        image_id: str = None,
        image_name: str = None,
        key_pair_name: str = None,
        login_type: str = None,
        machine_type: str = None,
        network_interface: List[main_models.DescribeNodeGroupResponseBodyNetworkInterface] = None,
        network_options: main_models.DescribeNodeGroupResponseBodyNetworkOptions = None,
        node_count: str = None,
        node_group_description: str = None,
        node_group_id: str = None,
        node_group_name: str = None,
        ram_role_name: str = None,
        request_id: str = None,
        system_disk: main_models.DescribeNodeGroupResponseBodySystemDisk = None,
        update_time: str = None,
        user_data: str = None,
        virtual_gpu_enabled: bool = None,
    ):
        # The zone.
        self.az = az
        # The ID of the cluster.
        self.cluster_id = cluster_id
        # The name of the cluster.
        self.cluster_name = cluster_name
        # The creation time. The time follows the ISO 8601 standard.
        self.create_time = create_time
        # Specifies whether file storage mounting is supported.
        self.file_system_mount_enabled = file_system_mount_enabled
        # The ID of the image.
        self.image_id = image_id
        # The name of the image.
        self.image_name = image_name
        # The name of the key pair.
        self.key_pair_name = key_pair_name
        # Valid values:
        # - password: The current group supports only password logon. 
        # - keypair: The current group supports only key pair logon. 
        # - both: The current group supports both password and key pair logon.
        # 
        # If this parameter is empty, no logon method is configured for the group.
        self.login_type = login_type
        # The machine type.
        self.machine_type = machine_type
        # The network interface parameters.
        self.network_interface = network_interface
        # The network attribute configurations.
        self.network_options = network_options
        # The number of nodes.
        self.node_count = node_count
        # The description of the node group.
        self.node_group_description = node_group_description
        # The ID of the node group.
        self.node_group_id = node_group_id
        # The name of the node group.
        self.node_group_name = node_group_name
        # The name of the node RAM role. You can call the ListRoles operation of Resource Access Management (RAM) to query the node RAM roles that you have created.
        self.ram_role_name = ram_role_name
        # Id of the request
        self.request_id = request_id
        # The system cloud disk information.
        self.system_disk = system_disk
        # The update time. The time follows the ISO 8601 standard.
        self.update_time = update_time
        # The custom user data script.
        self.user_data = user_data
        # Specifies whether GPU virtualization and splitting are supported.
        self.virtual_gpu_enabled = virtual_gpu_enabled

    def validate(self):
        if self.network_interface:
            for v1 in self.network_interface:
                 if v1:
                    v1.validate()
        if self.network_options:
            self.network_options.validate()
        if self.system_disk:
            self.system_disk.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.az is not None:
            result['Az'] = self.az

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.file_system_mount_enabled is not None:
            result['FileSystemMountEnabled'] = self.file_system_mount_enabled

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.key_pair_name is not None:
            result['KeyPairName'] = self.key_pair_name

        if self.login_type is not None:
            result['LoginType'] = self.login_type

        if self.machine_type is not None:
            result['MachineType'] = self.machine_type

        result['NetworkInterface'] = []
        if self.network_interface is not None:
            for k1 in self.network_interface:
                result['NetworkInterface'].append(k1.to_map() if k1 else None)

        if self.network_options is not None:
            result['NetworkOptions'] = self.network_options.to_map()

        if self.node_count is not None:
            result['NodeCount'] = self.node_count

        if self.node_group_description is not None:
            result['NodeGroupDescription'] = self.node_group_description

        if self.node_group_id is not None:
            result['NodeGroupId'] = self.node_group_id

        if self.node_group_name is not None:
            result['NodeGroupName'] = self.node_group_name

        if self.ram_role_name is not None:
            result['RamRoleName'] = self.ram_role_name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.system_disk is not None:
            result['SystemDisk'] = self.system_disk.to_map()

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.virtual_gpu_enabled is not None:
            result['VirtualGpuEnabled'] = self.virtual_gpu_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Az') is not None:
            self.az = m.get('Az')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('FileSystemMountEnabled') is not None:
            self.file_system_mount_enabled = m.get('FileSystemMountEnabled')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('KeyPairName') is not None:
            self.key_pair_name = m.get('KeyPairName')

        if m.get('LoginType') is not None:
            self.login_type = m.get('LoginType')

        if m.get('MachineType') is not None:
            self.machine_type = m.get('MachineType')

        self.network_interface = []
        if m.get('NetworkInterface') is not None:
            for k1 in m.get('NetworkInterface'):
                temp_model = main_models.DescribeNodeGroupResponseBodyNetworkInterface()
                self.network_interface.append(temp_model.from_map(k1))

        if m.get('NetworkOptions') is not None:
            temp_model = main_models.DescribeNodeGroupResponseBodyNetworkOptions()
            self.network_options = temp_model.from_map(m.get('NetworkOptions'))

        if m.get('NodeCount') is not None:
            self.node_count = m.get('NodeCount')

        if m.get('NodeGroupDescription') is not None:
            self.node_group_description = m.get('NodeGroupDescription')

        if m.get('NodeGroupId') is not None:
            self.node_group_id = m.get('NodeGroupId')

        if m.get('NodeGroupName') is not None:
            self.node_group_name = m.get('NodeGroupName')

        if m.get('RamRoleName') is not None:
            self.ram_role_name = m.get('RamRoleName')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SystemDisk') is not None:
            temp_model = main_models.DescribeNodeGroupResponseBodySystemDisk()
            self.system_disk = temp_model.from_map(m.get('SystemDisk'))

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('VirtualGpuEnabled') is not None:
            self.virtual_gpu_enabled = m.get('VirtualGpuEnabled')

        return self

class DescribeNodeGroupResponseBodySystemDisk(DaraModel):
    def __init__(
        self,
        category: str = None,
        encrypted: bool = None,
        kmskey_id: str = None,
        performance_level: str = None,
        size: int = None,
    ):
        # The category of the cloud disk.
        self.category = category
        # Specifies whether the system cloud disk is encrypted. Valid values:
        # - true: The system cloud disk is encrypted.
        # - false: The system cloud disk is not encrypted.
        # 
        # Default value: false.
        # 
        # 
        # >Notice: When you use a shared encrypted image to create a cloud disk based on an encrypted snapshot, you must set the Encrypted request parameter to true for the cloud disk. This ensures that the created cloud disk uses the key of the recipient account.
        # 
        # > System cloud disk encryption during instance creation is not supported in Hong Kong (China) Zone D and Singapore Zone A.
        self.encrypted = encrypted
        # The KMS key ID corresponding to the system cloud disk.
        # 
        # If Encrypted is set to true and KMSKeyId is not specified, the default key is used for encryption, and the KMSKeyId value is returned after the instance is created.
        # - If the cloud disk is created from a non-shared encrypted snapshot, the encryption key used by the snapshot is used by default.
        # - If the cloud disk is created from a shared encrypted snapshot, the service key is used by default.
        # - If the cloud disk is created in a region where account-level default encryption for Elastic Block Storage (EBS) is enabled, the specified account-level key is used by default.
        # - In other cases, the service key is used by default.
        self.kmskey_id = kmskey_id
        # The performance level settings when an ESSD is used as the system cloud disk. Valid values:
        # - PL0: A single ESSD can deliver up to 10,000 random read/write IOPS.
        # - PL1: A single ESSD can deliver up to 50,000 random read/write IOPS.
        self.performance_level = performance_level
        # The size of the system cloud disk. Unit: GiB. Valid values:
        # 
        # - Ultra disk: 20 to 500.
        # - ESSD:
        #   - PL0: 1 to 2048.
        #   - PL1: 20 to 2048.
        #   - PL2: 461 to 2048.
        #   - PL3: 1261 to 2048.
        # - ESSD AutoPL: 1 to 2048.
        # - Other cloud disk types: 20 to 2048.
        # 
        # Default value: the maximum value between 20 and the size of the image specified by the ImageId parameter.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.encrypted is not None:
            result['Encrypted'] = self.encrypted

        if self.kmskey_id is not None:
            result['KMSKeyId'] = self.kmskey_id

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Encrypted') is not None:
            self.encrypted = m.get('Encrypted')

        if m.get('KMSKeyId') is not None:
            self.kmskey_id = m.get('KMSKeyId')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class DescribeNodeGroupResponseBodyNetworkOptions(DaraModel):
    def __init__(
        self,
        enable_jumbo_frame: bool = None,
    ):
        # Specifies whether jumbo frames are enabled for the current group. If the machine type supports jumbo frames, the value is determined based on whether jumbo frames are enabled for the group. If jumbo frames are not configured for the group, the cluster configuration is returned. If the machine type does not support jumbo frames, false is returned.
        self.enable_jumbo_frame = enable_jumbo_frame

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_jumbo_frame is not None:
            result['EnableJumboFrame'] = self.enable_jumbo_frame

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableJumboFrame') is not None:
            self.enable_jumbo_frame = m.get('EnableJumboFrame')

        return self

class DescribeNodeGroupResponseBodyNetworkInterface(DaraModel):
    def __init__(
        self,
        network_interface_traffic_mode: str = None,
        network_interface_type: str = None,
        queue_pair_number: int = None,
    ):
        # The communication mode of the network interface. Valid values: Standard: uses the TCP communication mode. HighPerformance: enables the Elastic RDMA Interface (ERI) and uses the RDMA communication mode.
        self.network_interface_traffic_mode = network_interface_traffic_mode
        # The type of the elastic network interface (ENI). Valid value: Primary: primary ENI.
        self.network_interface_type = network_interface_type
        # The number of queue pairs for the RDMA network interface. If you want to attach multiple RDMA network interfaces to the instance, we recommend that you manually specify the QueuePairNumber for each network interface based on the maximum QueuePairNumber supported by the instance type and the planned number of network interfaces. Ensure that the total number of queue pairs for all network interfaces does not exceed the maximum value allowed for the instance type. Call the DescribeNodeType operation to view the upper limit of the instance type.
        self.queue_pair_number = queue_pair_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.network_interface_traffic_mode is not None:
            result['NetworkInterfaceTrafficMode'] = self.network_interface_traffic_mode

        if self.network_interface_type is not None:
            result['NetworkInterfaceType'] = self.network_interface_type

        if self.queue_pair_number is not None:
            result['QueuePairNumber'] = self.queue_pair_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NetworkInterfaceTrafficMode') is not None:
            self.network_interface_traffic_mode = m.get('NetworkInterfaceTrafficMode')

        if m.get('NetworkInterfaceType') is not None:
            self.network_interface_type = m.get('NetworkInterfaceType')

        if m.get('QueuePairNumber') is not None:
            self.queue_pair_number = m.get('QueuePairNumber')

        return self

