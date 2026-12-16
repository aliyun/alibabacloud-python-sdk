# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_eflo_controller20221215 import models as main_models
from darabonba.model import DaraModel

class CreateNodeGroupRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        node_group: main_models.CreateNodeGroupRequestNodeGroup = None,
        node_unit: Dict[str, Any] = None,
    ):
        # The cluster ID.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The node ID.
        # 
        # This parameter is required.
        self.node_group = node_group
        # The node information.
        self.node_unit = node_unit

    def validate(self):
        if self.node_group:
            self.node_group.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.node_group is not None:
            result['NodeGroup'] = self.node_group.to_map()

        if self.node_unit is not None:
            result['NodeUnit'] = self.node_unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('NodeGroup') is not None:
            temp_model = main_models.CreateNodeGroupRequestNodeGroup()
            self.node_group = temp_model.from_map(m.get('NodeGroup'))

        if m.get('NodeUnit') is not None:
            self.node_unit = m.get('NodeUnit')

        return self

class CreateNodeGroupRequestNodeGroup(DaraModel):
    def __init__(
        self,
        az: str = None,
        file_system_mount_enabled: bool = None,
        image_id: str = None,
        key_pair_name: str = None,
        login_password: str = None,
        machine_type: str = None,
        network_interface: List[main_models.CreateNodeGroupRequestNodeGroupNetworkInterface] = None,
        node_group_description: str = None,
        node_group_name: str = None,
        ram_role_name: str = None,
        system_disk: main_models.CreateNodeGroupRequestNodeGroupSystemDisk = None,
        user_data: str = None,
        virtual_gpu_enabled: bool = None,
    ):
        # The zone.
        # 
        # This parameter is required.
        self.az = az
        # Specifies whether file storage mounting is supported.
        self.file_system_mount_enabled = file_system_mount_enabled
        # The image ID.
        # 
        # This parameter is required.
        self.image_id = image_id
        # The name of the key pair. You must specify at least one of LoginPassword and KeyPairName. If neither is specified, the API returns InvalidParameter.
        self.key_pair_name = key_pair_name
        # The logon password. You must specify at least one of LoginPassword and KeyPairName. If neither is specified, the API returns InvalidParameter.
        self.login_password = login_password
        # The instance type.
        # 
        # This parameter is required.
        self.machine_type = machine_type
        # The parameters related to the network interface.
        self.network_interface = network_interface
        # The description of the node group.
        self.node_group_description = node_group_description
        # The name of the node group.
        # 
        # This parameter is required.
        self.node_group_name = node_group_name
        # The name of the RAM role for the node. You can call the ListRoles API operation of Resource Access Management (RAM) to query the RAM roles that you have created. The trusted entity of the specified role must be Lingjun Intelligent Computing. Note: You cannot clear an existing role.
        self.ram_role_name = ram_role_name
        # The configuration details of the system cloud disk for the node.
        self.system_disk = system_disk
        # The custom executable shell script. The script must be Base64-encoded. The maximum size of the raw data is 16 KB.
        self.user_data = user_data
        # Specifies whether to enable GPU virtualization splitting.
        self.virtual_gpu_enabled = virtual_gpu_enabled

    def validate(self):
        if self.network_interface:
            for v1 in self.network_interface:
                 if v1:
                    v1.validate()
        if self.system_disk:
            self.system_disk.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.az is not None:
            result['Az'] = self.az

        if self.file_system_mount_enabled is not None:
            result['FileSystemMountEnabled'] = self.file_system_mount_enabled

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.key_pair_name is not None:
            result['KeyPairName'] = self.key_pair_name

        if self.login_password is not None:
            result['LoginPassword'] = self.login_password

        if self.machine_type is not None:
            result['MachineType'] = self.machine_type

        result['NetworkInterface'] = []
        if self.network_interface is not None:
            for k1 in self.network_interface:
                result['NetworkInterface'].append(k1.to_map() if k1 else None)

        if self.node_group_description is not None:
            result['NodeGroupDescription'] = self.node_group_description

        if self.node_group_name is not None:
            result['NodeGroupName'] = self.node_group_name

        if self.ram_role_name is not None:
            result['RamRoleName'] = self.ram_role_name

        if self.system_disk is not None:
            result['SystemDisk'] = self.system_disk.to_map()

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.virtual_gpu_enabled is not None:
            result['VirtualGpuEnabled'] = self.virtual_gpu_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Az') is not None:
            self.az = m.get('Az')

        if m.get('FileSystemMountEnabled') is not None:
            self.file_system_mount_enabled = m.get('FileSystemMountEnabled')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('KeyPairName') is not None:
            self.key_pair_name = m.get('KeyPairName')

        if m.get('LoginPassword') is not None:
            self.login_password = m.get('LoginPassword')

        if m.get('MachineType') is not None:
            self.machine_type = m.get('MachineType')

        self.network_interface = []
        if m.get('NetworkInterface') is not None:
            for k1 in m.get('NetworkInterface'):
                temp_model = main_models.CreateNodeGroupRequestNodeGroupNetworkInterface()
                self.network_interface.append(temp_model.from_map(k1))

        if m.get('NodeGroupDescription') is not None:
            self.node_group_description = m.get('NodeGroupDescription')

        if m.get('NodeGroupName') is not None:
            self.node_group_name = m.get('NodeGroupName')

        if m.get('RamRoleName') is not None:
            self.ram_role_name = m.get('RamRoleName')

        if m.get('SystemDisk') is not None:
            temp_model = main_models.CreateNodeGroupRequestNodeGroupSystemDisk()
            self.system_disk = temp_model.from_map(m.get('SystemDisk'))

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('VirtualGpuEnabled') is not None:
            self.virtual_gpu_enabled = m.get('VirtualGpuEnabled')

        return self

class CreateNodeGroupRequestNodeGroupSystemDisk(DaraModel):
    def __init__(
        self,
        category: str = None,
        encrypted: bool = None,
        kmskey_id: str = None,
        performance_level: str = None,
        size: int = None,
    ):
        # The category of the cloud disk. Valid values:
        # 
        #  - cloud_essd: ESSD cloud disk (not standard SSD).
        self.category = category
        # Specifies whether to encrypt the system cloud disk. Valid values:
        # - true: Encrypts the system cloud disk.
        # - false: Does not encrypt the system cloud disk.
        # 
        # Default value: false.
        # 
        # 
        # >Notice: When you use a shared encrypted image to create a cloud disk based on an encrypted snapshot, you must set the Encrypted request parameter to true for the cloud disk to ensure that the created cloud disk uses the key of the account that receives the shared image.
        # 
        # > System cloud disk encryption during instance creation is not supported in China (Hong Kong) Zone D and Singapore Zone A.
        self.encrypted = encrypted
        # The KMS key ID for the system cloud disk.
        # 
        # If the Encrypted Settings is true but KMSKeyId is not specified, the default key is used for encryption, and the KMSKeyId value is returned after the instance is created.
        # - If the cloud disk is created from a non-shared encrypted snapshot, the encryption key used for the snapshot is used by default.
        # - If the cloud disk is created from a shared encrypted snapshot, the service key is used by default.
        # - If the cloud disk is created in a region where account-level default encryption for Elastic Block Storage (EBS) is enabled, the specified account-level key is used by default.
        # - In other cases, the service key is used by default.
        self.kmskey_id = kmskey_id
        # The performance level Settings of the ESSD cloud disk used as the system cloud disk. Note that this applies to ESSD rather than standard SSD. Valid values:
        # - PL0: A single disk can deliver up to 10,000 random read/write IOPS.
        # - PL1: A single disk can deliver up to 50,000 random read/write IOPS.
        self.performance_level = performance_level
        # The size of the cloud disk. Unit: GB.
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

class CreateNodeGroupRequestNodeGroupNetworkInterface(DaraModel):
    def __init__(
        self,
        network_interface_traffic_mode: str = None,
        network_interface_type: str = None,
        queue_pair_number: int = None,
    ):
        # The traffic mode of the network interface. Valid values: Standard: uses the TCP traffic mode (default). HighPerformance: enables the Elastic RDMA Interface (ERI) and uses the RDMA traffic mode.
        self.network_interface_traffic_mode = network_interface_traffic_mode
        # The type of elastic network interfaces (ENIs). Valid value: Primary: primary network interface controller (NIC).
        self.network_interface_type = network_interface_type
        # The number of queue pairs for the RDMA network interface. If you want to attach multiple RDMA network interfaces to the instance, we recommend that you manually specify the QueuePairNumber for each network interface based on the maximum QueuePairNumber supported by the instance type and the number of network interfaces you plan to use. Make sure that the total number of queue pairs for all network interfaces does not exceed the maximum value allowed for the instance type. Call the DescribeNodeType operation to view the upper limit of the instance type. Note: This parameter takes effect only when NetworkInterfaceTrafficMode is set to HighPerformance. If you do not specify this parameter, the primary network interface uses the maximum number of queue pairs allowed for the instance type, which is 120.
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

