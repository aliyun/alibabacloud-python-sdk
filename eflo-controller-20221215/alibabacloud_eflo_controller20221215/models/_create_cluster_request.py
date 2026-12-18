# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_eflo_controller20221215 import models as main_models
from darabonba.model import DaraModel

class CreateClusterRequest(DaraModel):
    def __init__(
        self,
        cluster_description: str = None,
        cluster_name: str = None,
        cluster_type: str = None,
        components: List[main_models.CreateClusterRequestComponents] = None,
        hpn_zone: str = None,
        ignore_failed_node_tasks: bool = None,
        networks: main_models.CreateClusterRequestNetworks = None,
        nimiz_vswitches: List[str] = None,
        node_groups: List[main_models.CreateClusterRequestNodeGroups] = None,
        open_eni_jumbo_frame: bool = None,
        resource_group_id: str = None,
        tag: List[main_models.CreateClusterRequestTag] = None,
    ):
        # The description of the cluster.
        self.cluster_description = cluster_description
        # The name of the cluster.
        self.cluster_name = cluster_name
        # The type of the cluster.
        self.cluster_type = cluster_type
        # The components, which are software instances.
        self.components = components
        # The cluster number.
        self.hpn_zone = hpn_zone
        # Specifies whether to skip failed node tasks. Default value: false.
        self.ignore_failed_node_tasks = ignore_failed_node_tasks
        # The network information.
        self.networks = networks
        # The node vSwitches.
        self.nimiz_vswitches = nimiz_vswitches
        # The list of node groups. This parameter is actually required. If it is not provided, the API returns InvalidParameter (NodeGroups field required).
        self.node_groups = node_groups
        # Specifies whether the network interface supports jumbo frames.
        self.open_eni_jumbo_frame = open_eni_jumbo_frame
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The resource tags.
        self.tag = tag

    def validate(self):
        if self.components:
            for v1 in self.components:
                 if v1:
                    v1.validate()
        if self.networks:
            self.networks.validate()
        if self.node_groups:
            for v1 in self.node_groups:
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
        if self.cluster_description is not None:
            result['ClusterDescription'] = self.cluster_description

        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.cluster_type is not None:
            result['ClusterType'] = self.cluster_type

        result['Components'] = []
        if self.components is not None:
            for k1 in self.components:
                result['Components'].append(k1.to_map() if k1 else None)

        if self.hpn_zone is not None:
            result['HpnZone'] = self.hpn_zone

        if self.ignore_failed_node_tasks is not None:
            result['IgnoreFailedNodeTasks'] = self.ignore_failed_node_tasks

        if self.networks is not None:
            result['Networks'] = self.networks.to_map()

        if self.nimiz_vswitches is not None:
            result['NimizVSwitches'] = self.nimiz_vswitches

        result['NodeGroups'] = []
        if self.node_groups is not None:
            for k1 in self.node_groups:
                result['NodeGroups'].append(k1.to_map() if k1 else None)

        if self.open_eni_jumbo_frame is not None:
            result['OpenEniJumboFrame'] = self.open_eni_jumbo_frame

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterDescription') is not None:
            self.cluster_description = m.get('ClusterDescription')

        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('ClusterType') is not None:
            self.cluster_type = m.get('ClusterType')

        self.components = []
        if m.get('Components') is not None:
            for k1 in m.get('Components'):
                temp_model = main_models.CreateClusterRequestComponents()
                self.components.append(temp_model.from_map(k1))

        if m.get('HpnZone') is not None:
            self.hpn_zone = m.get('HpnZone')

        if m.get('IgnoreFailedNodeTasks') is not None:
            self.ignore_failed_node_tasks = m.get('IgnoreFailedNodeTasks')

        if m.get('Networks') is not None:
            temp_model = main_models.CreateClusterRequestNetworks()
            self.networks = temp_model.from_map(m.get('Networks'))

        if m.get('NimizVSwitches') is not None:
            self.nimiz_vswitches = m.get('NimizVSwitches')

        self.node_groups = []
        if m.get('NodeGroups') is not None:
            for k1 in m.get('NodeGroups'):
                temp_model = main_models.CreateClusterRequestNodeGroups()
                self.node_groups.append(temp_model.from_map(k1))

        if m.get('OpenEniJumboFrame') is not None:
            self.open_eni_jumbo_frame = m.get('OpenEniJumboFrame')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateClusterRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class CreateClusterRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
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

class CreateClusterRequestNodeGroups(DaraModel):
    def __init__(
        self,
        file_system_mount_enabled: bool = None,
        hyper_nodes: List[main_models.CreateClusterRequestNodeGroupsHyperNodes] = None,
        image_id: str = None,
        key_pair_name: str = None,
        login_password: str = None,
        machine_type: str = None,
        network_interface: List[main_models.CreateClusterRequestNodeGroupsNetworkInterface] = None,
        network_options: main_models.CreateClusterRequestNodeGroupsNetworkOptions = None,
        node_group_description: str = None,
        node_group_name: str = None,
        nodes: List[main_models.CreateClusterRequestNodeGroupsNodes] = None,
        ram_role_name: str = None,
        system_disk: main_models.CreateClusterRequestNodeGroupsSystemDisk = None,
        user_data: str = None,
        virtual_gpu_enabled: bool = None,
        zone_id: str = None,
    ):
        # Specifies whether file system mounting is supported.
        self.file_system_mount_enabled = file_system_mount_enabled
        # The list of hypernodes.
        self.hyper_nodes = hyper_nodes
        # The system image ID.
        self.image_id = image_id
        # The name of the key pair. You must specify at least one of LoginPassword and KeyPairName. If neither is specified, the API returns InvalidParameter.
        self.key_pair_name = key_pair_name
        # The logon password. You must specify at least one of LoginPassword and KeyPairName. If neither is specified, the API returns InvalidParameter.
        self.login_password = login_password
        # The machine type.
        self.machine_type = machine_type
        # The network interface parameters.
        self.network_interface = network_interface
        # The network property settings.
        self.network_options = network_options
        # The description of the node group.
        self.node_group_description = node_group_description
        # The name of the node group.
        self.node_group_name = node_group_name
        # The list of nodes.
        self.nodes = nodes
        # The name of the RAM role for the node. You can call the ListRoles API operation of RAM to query the RAM roles that you have created. The trusted entity of the specified role must be Lingjun AI Computing Service.
        # Note: You cannot clear an existing role.
        self.ram_role_name = ram_role_name
        # The system cloud disk information.
        self.system_disk = system_disk
        # The custom executable shell script. The script must be encoded in Base64. The maximum size of the raw data is 16 KB.
        self.user_data = user_data
        # Specifies whether to enable GPU virtualization splitting.
        self.virtual_gpu_enabled = virtual_gpu_enabled
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        if self.hyper_nodes:
            for v1 in self.hyper_nodes:
                 if v1:
                    v1.validate()
        if self.network_interface:
            for v1 in self.network_interface:
                 if v1:
                    v1.validate()
        if self.network_options:
            self.network_options.validate()
        if self.nodes:
            for v1 in self.nodes:
                 if v1:
                    v1.validate()
        if self.system_disk:
            self.system_disk.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_system_mount_enabled is not None:
            result['FileSystemMountEnabled'] = self.file_system_mount_enabled

        result['HyperNodes'] = []
        if self.hyper_nodes is not None:
            for k1 in self.hyper_nodes:
                result['HyperNodes'].append(k1.to_map() if k1 else None)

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

        if self.network_options is not None:
            result['NetworkOptions'] = self.network_options.to_map()

        if self.node_group_description is not None:
            result['NodeGroupDescription'] = self.node_group_description

        if self.node_group_name is not None:
            result['NodeGroupName'] = self.node_group_name

        result['Nodes'] = []
        if self.nodes is not None:
            for k1 in self.nodes:
                result['Nodes'].append(k1.to_map() if k1 else None)

        if self.ram_role_name is not None:
            result['RamRoleName'] = self.ram_role_name

        if self.system_disk is not None:
            result['SystemDisk'] = self.system_disk.to_map()

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.virtual_gpu_enabled is not None:
            result['VirtualGpuEnabled'] = self.virtual_gpu_enabled

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemMountEnabled') is not None:
            self.file_system_mount_enabled = m.get('FileSystemMountEnabled')

        self.hyper_nodes = []
        if m.get('HyperNodes') is not None:
            for k1 in m.get('HyperNodes'):
                temp_model = main_models.CreateClusterRequestNodeGroupsHyperNodes()
                self.hyper_nodes.append(temp_model.from_map(k1))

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
                temp_model = main_models.CreateClusterRequestNodeGroupsNetworkInterface()
                self.network_interface.append(temp_model.from_map(k1))

        if m.get('NetworkOptions') is not None:
            temp_model = main_models.CreateClusterRequestNodeGroupsNetworkOptions()
            self.network_options = temp_model.from_map(m.get('NetworkOptions'))

        if m.get('NodeGroupDescription') is not None:
            self.node_group_description = m.get('NodeGroupDescription')

        if m.get('NodeGroupName') is not None:
            self.node_group_name = m.get('NodeGroupName')

        self.nodes = []
        if m.get('Nodes') is not None:
            for k1 in m.get('Nodes'):
                temp_model = main_models.CreateClusterRequestNodeGroupsNodes()
                self.nodes.append(temp_model.from_map(k1))

        if m.get('RamRoleName') is not None:
            self.ram_role_name = m.get('RamRoleName')

        if m.get('SystemDisk') is not None:
            temp_model = main_models.CreateClusterRequestNodeGroupsSystemDisk()
            self.system_disk = temp_model.from_map(m.get('SystemDisk'))

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('VirtualGpuEnabled') is not None:
            self.virtual_gpu_enabled = m.get('VirtualGpuEnabled')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateClusterRequestNodeGroupsSystemDisk(DaraModel):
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
        #  - cloud_essd: ESSD.
        self.category = category
        # Specifies whether to encrypt the system cloud disk. Valid values:
        # - true: Encrypt the system cloud disk.
        # - false: Do not encrypt the system cloud disk.
        # 
        # Default value: false.
        # 
        # 
        # >Notice: When you use a shared encrypted image to create a cloud disk based on an encrypted snapshot, you must specify the request parameter Encrypted=true for the cloud disk. This ensures that the created cloud disk uses the key of the shared party.
        # 
        # > System cloud disk encryption during instance creation is not supported in Hong Kong (China) Zone D and Singapore Zone A.
        self.encrypted = encrypted
        # The KMS key ID corresponding to the system cloud disk.
        # 
        # If Encrypted is set to true and KMSKeyId is not specified, the default key is used for encryption, and the KMSKeyId value is returned after the instance is created.
        # - If the cloud disk is created from an unshared encrypted snapshot, the encryption key used by the snapshot is used by default.
        # - If the cloud disk is created from a shared encrypted snapshot, the service key is used by default.
        # - If the cloud disk is created in a region where account-level default encryption for Block Storage is enabled, the specified account-level key is used by default.
        # - In other cases, the service key is used by default.
        self.kmskey_id = kmskey_id
        # When you create an ESSD as the system cloud disk, set the performance level of the cloud disk. Valid values:
        # - PL0: The cloud disk can deliver up to 10,000 random read/write IOPS.
        # - PL1: The cloud disk can deliver up to 50,000 random read/write IOPS.
        self.performance_level = performance_level
        # The size of the system cloud disk. Unit: GB.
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

class CreateClusterRequestNodeGroupsNodes(DaraModel):
    def __init__(
        self,
        data_disk: List[main_models.CreateClusterRequestNodeGroupsNodesDataDisk] = None,
        hostname: str = None,
        login_password: str = None,
        node_id: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The data cloud disk specifications.
        self.data_disk = data_disk
        # The hostname.
        self.hostname = hostname
        # The logon password.
        self.login_password = login_password
        # The node ID.
        self.node_id = node_id
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DataDisk'] = []
        if self.data_disk is not None:
            for k1 in self.data_disk:
                result['DataDisk'].append(k1.to_map() if k1 else None)

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.login_password is not None:
            result['LoginPassword'] = self.login_password

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.CreateClusterRequestNodeGroupsNodesDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('LoginPassword') is not None:
            self.login_password = m.get('LoginPassword')

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class CreateClusterRequestNodeGroupsNodesDataDisk(DaraModel):
    def __init__(
        self,
        bursting_enabled: bool = None,
        category: str = None,
        delete_with_node: bool = None,
        device: str = None,
        encrypted: bool = None,
        kmskey_id: str = None,
        performance_level: str = None,
        provisioned_iops: int = None,
        size: int = None,
    ):
        # Specifies whether to enable the burst feature (performance burst).
        self.bursting_enabled = bursting_enabled
        # The category of the data cloud disk.
        self.category = category
        # Specifies whether to delete the data cloud disk when the node is unsubscribed.
        self.delete_with_node = delete_with_node
        # The device name of the data cloud disk. This parameter is only used in full image scenarios. You can use this parameter to set the device name of the data cloud disk to match the source data cloud disk in the full image, and modify the properties of the corresponding data cloud disk. For scale-out without a full image, Device is set by the system by default. When you use a full image for scale-out:
        # 
        # - Regardless of whether the data cloud disk parameters are explicitly set, the system restores the data cloud disks from the source image for the user, and the content is consistent with the source image data cloud disks.
        # - If data cloud disks are explicitly specified but the Device parameter is not set, additional empty data cloud disks are created. The quantity and properties are specified by the user data cloud disk parameters.
        # - If the Device of the explicitly specified data cloud disk does not match the Device of the source image data cloud disk, additional empty data cloud disks are created. The quantity and properties are specified by the user data cloud disk parameters.
        # - If multiple data cloud disks and their Devices are explicitly specified, but all Devices point to the device of a single data cloud disk in the source image, only one of the user-specified data cloud disks matches and overwrites the source image data cloud disk via the device. The other specified data cloud disks are silently discarded, and no additional empty data cloud disks are created.
        # - If the Device of the explicitly specified data cloud disk matches the Device of the source image data cloud disk, no additional empty data cloud disks are created. The user-specified data cloud disks correspond one-to-one with the source image data cloud disks via the device. If the Size of the data cloud disk set by the user is less than the Size of the source image data cloud disk, the system returns HTTP status code 417 and the error message: Data disk Size can not be less than the image data disk snapshot size for Device \"/dev/xvdb\".
        # - The number of data cloud disks explicitly mounted to the node plus the number of data cloud disks restored from the image: for common cloud disk groups, the total cannot exceed 16; if CPFS is enabled, the total cannot exceed 4.
        self.device = device
        # Specifies whether to encrypt the data cloud disk. Valid values:
        # - true: Encrypt the data cloud disk.
        # - false: Do not encrypt the data cloud disk.
        # 
        # Default value: false.
        # 
        # 
        # >Notice: When you use a shared encrypted image to create a cloud disk based on an encrypted snapshot, you must specify the request parameter Encrypted=true for the cloud disk. This ensures that the created cloud disk uses the key of the shared party.
        self.encrypted = encrypted
        # The KMS key ID corresponding to the data cloud disk.
        # 
        # If Encrypted is set to true and KMSKeyId is not specified, the default key is used for encryption, and the KMSKeyId value is returned after the instance is created.
        # - If the cloud disk is created from an unshared encrypted snapshot, the encryption key used by the snapshot is used by default.
        # - If the cloud disk is created from a shared encrypted snapshot, the service key is used by default.
        # - If the cloud disk is created in a region where account-level default encryption for Block Storage is enabled, the specified account-level key is used by default.
        # - In other cases, the service key is used by default.
        self.kmskey_id = kmskey_id
        # The performance metric of the data cloud disk.
        self.performance_level = performance_level
        # The provisioned performance (IOPS). Valid values: 0 to 50000.
        self.provisioned_iops = provisioned_iops
        # The size of the cloud disk.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bursting_enabled is not None:
            result['BurstingEnabled'] = self.bursting_enabled

        if self.category is not None:
            result['Category'] = self.category

        if self.delete_with_node is not None:
            result['DeleteWithNode'] = self.delete_with_node

        if self.device is not None:
            result['Device'] = self.device

        if self.encrypted is not None:
            result['Encrypted'] = self.encrypted

        if self.kmskey_id is not None:
            result['KMSKeyId'] = self.kmskey_id

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.provisioned_iops is not None:
            result['ProvisionedIops'] = self.provisioned_iops

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BurstingEnabled') is not None:
            self.bursting_enabled = m.get('BurstingEnabled')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('DeleteWithNode') is not None:
            self.delete_with_node = m.get('DeleteWithNode')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('Encrypted') is not None:
            self.encrypted = m.get('Encrypted')

        if m.get('KMSKeyId') is not None:
            self.kmskey_id = m.get('KMSKeyId')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('ProvisionedIops') is not None:
            self.provisioned_iops = m.get('ProvisionedIops')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class CreateClusterRequestNodeGroupsNetworkOptions(DaraModel):
    def __init__(
        self,
        enable_jumbo_frame: bool = None,
    ):
        # The group-level jumbo frame settings. When the instance type supports jumbo frames, you can choose to enable or disable them. Nodes are scaled out according to the group-level jumbo frame settings. If not set for the group, the cluster-level jumbo frame configuration is used for scale-out. When the instance type does not support jumbo frames, explicitly passing true or false is rejected and a 400 InvalidParameter error is returned. You can call ListMachineNetworkInfo to check whether the instance type supports jumbo frames.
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

class CreateClusterRequestNodeGroupsNetworkInterface(DaraModel):
    def __init__(
        self,
        network_interface_traffic_mode: str = None,
        network_interface_type: str = None,
        queue_pair_number: int = None,
    ):
        # The network interface traffic mode. Valid values:
        # - Standard: Uses the TCP traffic mode (default).
        # - HighPerformance: Enables the Elastic RDMA Interface (ERI) and uses the RDMA traffic mode.
        self.network_interface_traffic_mode = network_interface_traffic_mode
        # The type of elastic network interface (ENI). Valid values: Primary: primary network interface controller (NIC).
        self.network_interface_type = network_interface_type
        # The number of queue pairs for the RDMA network interface at the node level. To attach multiple RDMA network interfaces to an instance, manually specify the QueuePairNumber for each network interface based on the maximum QueuePairNumber supported by the instance type and the planned number of network interfaces. Ensure that the total number of queue pairs across all network interfaces does not exceed the maximum value allowed for the instance type. Call DescribeNodeType to view the upper limit for the instance type. Note: This parameter takes effect only when NetworkInterfaceTrafficMode is set to HighPerformance. If this parameter is not specified, the primary network interface occupies the maximum number of queue pairs allowed for the instance type, which is 120.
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

class CreateClusterRequestNodeGroupsHyperNodes(DaraModel):
    def __init__(
        self,
        data_disk: List[main_models.CreateClusterRequestNodeGroupsHyperNodesDataDisk] = None,
        hostname: str = None,
        hyper_node_id: str = None,
        login_password: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The list of data cloud disks.
        self.data_disk = data_disk
        # The hostname.
        self.hostname = hostname
        # The hypernode ID.
        self.hyper_node_id = hyper_node_id
        # The logon password.
        self.login_password = login_password
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The VPC ID.
        self.vpc_id = vpc_id

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DataDisk'] = []
        if self.data_disk is not None:
            for k1 in self.data_disk:
                result['DataDisk'].append(k1.to_map() if k1 else None)

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.hyper_node_id is not None:
            result['HyperNodeId'] = self.hyper_node_id

        if self.login_password is not None:
            result['LoginPassword'] = self.login_password

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.CreateClusterRequestNodeGroupsHyperNodesDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('HyperNodeId') is not None:
            self.hyper_node_id = m.get('HyperNodeId')

        if m.get('LoginPassword') is not None:
            self.login_password = m.get('LoginPassword')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class CreateClusterRequestNodeGroupsHyperNodesDataDisk(DaraModel):
    def __init__(
        self,
        bursting_enabled: bool = None,
        category: str = None,
        delete_with_node: bool = None,
        device: str = None,
        encrypted: bool = None,
        kmskey_id: str = None,
        performance_level: str = None,
        provisioned_iops: int = None,
        size: int = None,
    ):
        # Specifies whether to enable the burst feature (performance burst).
        self.bursting_enabled = bursting_enabled
        # The category of the cloud disk. Valid values:
        # 
        #  - cloud_essd: ESSD.
        self.category = category
        # Specifies whether to delete the data cloud disk when the node is unsubscribed.
        self.delete_with_node = delete_with_node
        # The device name of the data cloud disk. This parameter is only used in full image scenarios. You can use this parameter to set the device name of the data cloud disk to match the source data cloud disk in the full image, and modify the properties of the corresponding data cloud disk. For scale-out without a full image, Device is set by the system by default. When you use a full image for scale-out:
        # 
        # - Regardless of whether the data cloud disk parameters are explicitly set, the system restores the data cloud disks from the source image for the user, and the content is consistent with the source image data cloud disks.
        # - If data cloud disks are explicitly specified but the Device parameter is not set, additional empty data cloud disks are created. The quantity and properties are specified by the user data cloud disk parameters.
        # - If the Device of the explicitly specified data cloud disk does not match the Device of the source image data cloud disk, additional empty data cloud disks are created. The quantity and properties are specified by the user data cloud disk parameters.
        # - If multiple data cloud disks and their Devices are explicitly specified, but all Devices point to the device of a single data cloud disk in the source image, only one of the user-specified data cloud disks matches and overwrites the source image data cloud disk via the device. The other specified data cloud disks are silently discarded, and no additional empty data cloud disks are created.
        # - If the Device of the explicitly specified data cloud disk matches the Device of the source image data cloud disk, no additional empty data cloud disks are created. The user-specified data cloud disks correspond one-to-one with the source image data cloud disks via the device. If the Size of the data cloud disk set by the user is less than the Size of the source image data cloud disk, the system returns HTTP status code 417 and the error message: Data disk Size can not be less than the image data disk snapshot size for Device \"/dev/xvdb\".
        # - The number of data cloud disks explicitly mounted to the node plus the number of data cloud disks restored from the image: for common cloud disk groups, the total cannot exceed 16; if CPFS is enabled, the total cannot exceed 4.
        self.device = device
        # Specifies whether to encrypt the data cloud disk. Valid values:
        # - true: Encrypt the data cloud disk.
        # - false: Do not encrypt the data cloud disk.
        # 
        # Default value: false.
        # 
        # 
        # >Notice: When you use a shared encrypted image to create a cloud disk based on an encrypted snapshot, you must specify the request parameter Encrypted=true for the cloud disk. This ensures that the created cloud disk uses the key of the shared party.
        self.encrypted = encrypted
        # The KMS key ID corresponding to the data cloud disk.
        # 
        # If Encrypted is set to true and KMSKeyId is not specified, the default key is used for encryption, and the KMSKeyId value is returned after the instance is created.
        # - If the cloud disk is created from an unshared encrypted snapshot, the encryption key used by the snapshot is used by default.
        # - If the cloud disk is created from a shared encrypted snapshot, the service key is used by default.
        # - If the cloud disk is created in a region where account-level default encryption for Block Storage is enabled, the specified account-level key is used by default.
        # - In other cases, the service key is used by default.
        self.kmskey_id = kmskey_id
        # When you create an ESSD as the data cloud disk, set the performance level of the cloud disk. Valid values:
        # - PL0: The cloud disk can deliver up to 10,000 random read/write IOPS.
        # - PL1: The cloud disk can deliver up to 50,000 random read/write IOPS.
        # - PL2: The cloud disk can deliver up to 100,000 random read/write IOPS.
        # - PL3: The cloud disk can deliver up to 1,000,000 random read/write IOPS.
        # 
        # Default value: PL1.
        self.performance_level = performance_level
        # The read/write IOPS of the provisioned performance for a single ESSD AutoPL cloud disk.
        self.provisioned_iops = provisioned_iops
        # The size of the cloud disk. Unit: GiB.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bursting_enabled is not None:
            result['BurstingEnabled'] = self.bursting_enabled

        if self.category is not None:
            result['Category'] = self.category

        if self.delete_with_node is not None:
            result['DeleteWithNode'] = self.delete_with_node

        if self.device is not None:
            result['Device'] = self.device

        if self.encrypted is not None:
            result['Encrypted'] = self.encrypted

        if self.kmskey_id is not None:
            result['KMSKeyId'] = self.kmskey_id

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.provisioned_iops is not None:
            result['ProvisionedIops'] = self.provisioned_iops

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BurstingEnabled') is not None:
            self.bursting_enabled = m.get('BurstingEnabled')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('DeleteWithNode') is not None:
            self.delete_with_node = m.get('DeleteWithNode')

        if m.get('Device') is not None:
            self.device = m.get('Device')

        if m.get('Encrypted') is not None:
            self.encrypted = m.get('Encrypted')

        if m.get('KMSKeyId') is not None:
            self.kmskey_id = m.get('KMSKeyId')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('ProvisionedIops') is not None:
            self.provisioned_iops = m.get('ProvisionedIops')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

class CreateClusterRequestNetworks(DaraModel):
    def __init__(
        self,
        ip_allocation_policy: List[main_models.CreateClusterRequestNetworksIpAllocationPolicy] = None,
        new_vpd_info: main_models.CreateClusterRequestNetworksNewVpdInfo = None,
        security_group_id: str = None,
        tail_ip_version: str = None,
        v_switch_id: str = None,
        v_switch_zone_id: str = None,
        vpc_id: str = None,
        vpd_info: main_models.CreateClusterRequestNetworksVpdInfo = None,
    ):
        # The IP address allocation policy.
        self.ip_allocation_policy = ip_allocation_policy
        # The VPD configuration information.
        self.new_vpd_info = new_vpd_info
        # The security group ID.
        self.security_group_id = security_group_id
        # The IP version.
        self.tail_ip_version = tail_ip_version
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The zone ID of the vSwitch.
        self.v_switch_zone_id = v_switch_zone_id
        # The VPC ID.
        self.vpc_id = vpc_id
        # The reused VPD information.
        self.vpd_info = vpd_info

    def validate(self):
        if self.ip_allocation_policy:
            for v1 in self.ip_allocation_policy:
                 if v1:
                    v1.validate()
        if self.new_vpd_info:
            self.new_vpd_info.validate()
        if self.vpd_info:
            self.vpd_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['IpAllocationPolicy'] = []
        if self.ip_allocation_policy is not None:
            for k1 in self.ip_allocation_policy:
                result['IpAllocationPolicy'].append(k1.to_map() if k1 else None)

        if self.new_vpd_info is not None:
            result['NewVpdInfo'] = self.new_vpd_info.to_map()

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.tail_ip_version is not None:
            result['TailIpVersion'] = self.tail_ip_version

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.v_switch_zone_id is not None:
            result['VSwitchZoneId'] = self.v_switch_zone_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpd_info is not None:
            result['VpdInfo'] = self.vpd_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ip_allocation_policy = []
        if m.get('IpAllocationPolicy') is not None:
            for k1 in m.get('IpAllocationPolicy'):
                temp_model = main_models.CreateClusterRequestNetworksIpAllocationPolicy()
                self.ip_allocation_policy.append(temp_model.from_map(k1))

        if m.get('NewVpdInfo') is not None:
            temp_model = main_models.CreateClusterRequestNetworksNewVpdInfo()
            self.new_vpd_info = temp_model.from_map(m.get('NewVpdInfo'))

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('TailIpVersion') is not None:
            self.tail_ip_version = m.get('TailIpVersion')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VSwitchZoneId') is not None:
            self.v_switch_zone_id = m.get('VSwitchZoneId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpdInfo') is not None:
            temp_model = main_models.CreateClusterRequestNetworksVpdInfo()
            self.vpd_info = temp_model.from_map(m.get('VpdInfo'))

        return self

class CreateClusterRequestNetworksVpdInfo(DaraModel):
    def __init__(
        self,
        vpd_id: str = None,
        vpd_subnets: List[str] = None,
    ):
        # The VPC ID.
        self.vpd_id = vpd_id
        # The list of cluster subnet IDs. This parameter is required when you use VpdInfo to reuse an existing VPD. If you provide only VpdId and omit this parameter, the API returns InvalidParameter.
        self.vpd_subnets = vpd_subnets

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vpd_id is not None:
            result['VpdId'] = self.vpd_id

        if self.vpd_subnets is not None:
            result['VpdSubnets'] = self.vpd_subnets

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VpdId') is not None:
            self.vpd_id = m.get('VpdId')

        if m.get('VpdSubnets') is not None:
            self.vpd_subnets = m.get('VpdSubnets')

        return self

class CreateClusterRequestNetworksNewVpdInfo(DaraModel):
    def __init__(
        self,
        cen_id: str = None,
        cloud_link_cidr: str = None,
        cloud_link_id: str = None,
        monitor_vpc_id: str = None,
        monitor_vswitch_id: str = None,
        vpd_cidr: str = None,
        vpd_subnets: List[main_models.CreateClusterRequestNetworksNewVpdInfoVpdSubnets] = None,
    ):
        # The Cloud Enterprise Network (CEN) ID.
        self.cen_id = cen_id
        # The cloud link CIDR block.
        self.cloud_link_cidr = cloud_link_cidr
        # The cloud link ID.
        self.cloud_link_id = cloud_link_id
        # The virtual private cloud (VPC).
        self.monitor_vpc_id = monitor_vpc_id
        # The vSwitch.
        self.monitor_vswitch_id = monitor_vswitch_id
        # The cluster CIDR block.
        self.vpd_cidr = vpd_cidr
        # The cluster subnets.
        self.vpd_subnets = vpd_subnets

    def validate(self):
        if self.vpd_subnets:
            for v1 in self.vpd_subnets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cen_id is not None:
            result['CenId'] = self.cen_id

        if self.cloud_link_cidr is not None:
            result['CloudLinkCidr'] = self.cloud_link_cidr

        if self.cloud_link_id is not None:
            result['CloudLinkId'] = self.cloud_link_id

        if self.monitor_vpc_id is not None:
            result['MonitorVpcId'] = self.monitor_vpc_id

        if self.monitor_vswitch_id is not None:
            result['MonitorVswitchId'] = self.monitor_vswitch_id

        if self.vpd_cidr is not None:
            result['VpdCidr'] = self.vpd_cidr

        result['VpdSubnets'] = []
        if self.vpd_subnets is not None:
            for k1 in self.vpd_subnets:
                result['VpdSubnets'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CenId') is not None:
            self.cen_id = m.get('CenId')

        if m.get('CloudLinkCidr') is not None:
            self.cloud_link_cidr = m.get('CloudLinkCidr')

        if m.get('CloudLinkId') is not None:
            self.cloud_link_id = m.get('CloudLinkId')

        if m.get('MonitorVpcId') is not None:
            self.monitor_vpc_id = m.get('MonitorVpcId')

        if m.get('MonitorVswitchId') is not None:
            self.monitor_vswitch_id = m.get('MonitorVswitchId')

        if m.get('VpdCidr') is not None:
            self.vpd_cidr = m.get('VpdCidr')

        self.vpd_subnets = []
        if m.get('VpdSubnets') is not None:
            for k1 in m.get('VpdSubnets'):
                temp_model = main_models.CreateClusterRequestNetworksNewVpdInfoVpdSubnets()
                self.vpd_subnets.append(temp_model.from_map(k1))

        return self

class CreateClusterRequestNetworksNewVpdInfoVpdSubnets(DaraModel):
    def __init__(
        self,
        subnet_cidr: str = None,
        subnet_type: str = None,
        zone_id: str = None,
    ):
        # The subnet CIDR block.
        self.subnet_cidr = subnet_cidr
        # The subnet type.
        self.subnet_type = subnet_type
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.subnet_cidr is not None:
            result['SubnetCidr'] = self.subnet_cidr

        if self.subnet_type is not None:
            result['SubnetType'] = self.subnet_type

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SubnetCidr') is not None:
            self.subnet_cidr = m.get('SubnetCidr')

        if m.get('SubnetType') is not None:
            self.subnet_type = m.get('SubnetType')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateClusterRequestNetworksIpAllocationPolicy(DaraModel):
    def __init__(
        self,
        bond_policy: main_models.CreateClusterRequestNetworksIpAllocationPolicyBondPolicy = None,
        machine_type_policy: List[main_models.CreateClusterRequestNetworksIpAllocationPolicyMachineTypePolicy] = None,
        node_policy: List[main_models.CreateClusterRequestNetworksIpAllocationPolicyNodePolicy] = None,
    ):
        # The bond policy.
        self.bond_policy = bond_policy
        # The machine type allocation policy.
        self.machine_type_policy = machine_type_policy
        # The node allocation policy.
        self.node_policy = node_policy

    def validate(self):
        if self.bond_policy:
            self.bond_policy.validate()
        if self.machine_type_policy:
            for v1 in self.machine_type_policy:
                 if v1:
                    v1.validate()
        if self.node_policy:
            for v1 in self.node_policy:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bond_policy is not None:
            result['BondPolicy'] = self.bond_policy.to_map()

        result['MachineTypePolicy'] = []
        if self.machine_type_policy is not None:
            for k1 in self.machine_type_policy:
                result['MachineTypePolicy'].append(k1.to_map() if k1 else None)

        result['NodePolicy'] = []
        if self.node_policy is not None:
            for k1 in self.node_policy:
                result['NodePolicy'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BondPolicy') is not None:
            temp_model = main_models.CreateClusterRequestNetworksIpAllocationPolicyBondPolicy()
            self.bond_policy = temp_model.from_map(m.get('BondPolicy'))

        self.machine_type_policy = []
        if m.get('MachineTypePolicy') is not None:
            for k1 in m.get('MachineTypePolicy'):
                temp_model = main_models.CreateClusterRequestNetworksIpAllocationPolicyMachineTypePolicy()
                self.machine_type_policy.append(temp_model.from_map(k1))

        self.node_policy = []
        if m.get('NodePolicy') is not None:
            for k1 in m.get('NodePolicy'):
                temp_model = main_models.CreateClusterRequestNetworksIpAllocationPolicyNodePolicy()
                self.node_policy.append(temp_model.from_map(k1))

        return self

class CreateClusterRequestNetworksIpAllocationPolicyNodePolicy(DaraModel):
    def __init__(
        self,
        bonds: List[main_models.CreateClusterRequestNetworksIpAllocationPolicyNodePolicyBonds] = None,
        node_id: str = None,
    ):
        # The bond information.
        self.bonds = bonds
        # The node ID.
        self.node_id = node_id

    def validate(self):
        if self.bonds:
            for v1 in self.bonds:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Bonds'] = []
        if self.bonds is not None:
            for k1 in self.bonds:
                result['Bonds'].append(k1.to_map() if k1 else None)

        if self.node_id is not None:
            result['NodeId'] = self.node_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.bonds = []
        if m.get('Bonds') is not None:
            for k1 in m.get('Bonds'):
                temp_model = main_models.CreateClusterRequestNetworksIpAllocationPolicyNodePolicyBonds()
                self.bonds.append(temp_model.from_map(k1))

        if m.get('NodeId') is not None:
            self.node_id = m.get('NodeId')

        return self

class CreateClusterRequestNetworksIpAllocationPolicyNodePolicyBonds(DaraModel):
    def __init__(
        self,
        name: str = None,
        subnet: str = None,
    ):
        # The bond name.
        self.name = name
        # The cluster subnet from which IP addresses are allocated.
        self.subnet = subnet

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.subnet is not None:
            result['Subnet'] = self.subnet

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Subnet') is not None:
            self.subnet = m.get('Subnet')

        return self

class CreateClusterRequestNetworksIpAllocationPolicyMachineTypePolicy(DaraModel):
    def __init__(
        self,
        bonds: List[main_models.CreateClusterRequestNetworksIpAllocationPolicyMachineTypePolicyBonds] = None,
        machine_type: str = None,
    ):
        # The bond information.
        self.bonds = bonds
        # The machine type.
        self.machine_type = machine_type

    def validate(self):
        if self.bonds:
            for v1 in self.bonds:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Bonds'] = []
        if self.bonds is not None:
            for k1 in self.bonds:
                result['Bonds'].append(k1.to_map() if k1 else None)

        if self.machine_type is not None:
            result['MachineType'] = self.machine_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.bonds = []
        if m.get('Bonds') is not None:
            for k1 in m.get('Bonds'):
                temp_model = main_models.CreateClusterRequestNetworksIpAllocationPolicyMachineTypePolicyBonds()
                self.bonds.append(temp_model.from_map(k1))

        if m.get('MachineType') is not None:
            self.machine_type = m.get('MachineType')

        return self

class CreateClusterRequestNetworksIpAllocationPolicyMachineTypePolicyBonds(DaraModel):
    def __init__(
        self,
        name: str = None,
        subnet: str = None,
    ):
        # The bond name.
        self.name = name
        # The cluster subnet from which IP addresses are allocated.
        self.subnet = subnet

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.subnet is not None:
            result['Subnet'] = self.subnet

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Subnet') is not None:
            self.subnet = m.get('Subnet')

        return self

class CreateClusterRequestNetworksIpAllocationPolicyBondPolicy(DaraModel):
    def __init__(
        self,
        bond_default_subnet: str = None,
        bonds: List[main_models.CreateClusterRequestNetworksIpAllocationPolicyBondPolicyBonds] = None,
    ):
        # The default cluster subnet for the bond.
        self.bond_default_subnet = bond_default_subnet
        # The bond information.
        self.bonds = bonds

    def validate(self):
        if self.bonds:
            for v1 in self.bonds:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bond_default_subnet is not None:
            result['BondDefaultSubnet'] = self.bond_default_subnet

        result['Bonds'] = []
        if self.bonds is not None:
            for k1 in self.bonds:
                result['Bonds'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BondDefaultSubnet') is not None:
            self.bond_default_subnet = m.get('BondDefaultSubnet')

        self.bonds = []
        if m.get('Bonds') is not None:
            for k1 in m.get('Bonds'):
                temp_model = main_models.CreateClusterRequestNetworksIpAllocationPolicyBondPolicyBonds()
                self.bonds.append(temp_model.from_map(k1))

        return self

class CreateClusterRequestNetworksIpAllocationPolicyBondPolicyBonds(DaraModel):
    def __init__(
        self,
        name: str = None,
        subnet: str = None,
    ):
        # The bond name.
        self.name = name
        # The cluster subnet from which IP addresses are allocated.
        self.subnet = subnet

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.subnet is not None:
            result['Subnet'] = self.subnet

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Subnet') is not None:
            self.subnet = m.get('Subnet')

        return self

class CreateClusterRequestComponents(DaraModel):
    def __init__(
        self,
        component_config: main_models.CreateClusterRequestComponentsComponentConfig = None,
        component_type: str = None,
    ):
        # The component configuration.
        self.component_config = component_config
        # The component type.
        self.component_type = component_type

    def validate(self):
        if self.component_config:
            self.component_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.component_config is not None:
            result['ComponentConfig'] = self.component_config.to_map()

        if self.component_type is not None:
            result['ComponentType'] = self.component_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ComponentConfig') is not None:
            temp_model = main_models.CreateClusterRequestComponentsComponentConfig()
            self.component_config = temp_model.from_map(m.get('ComponentConfig'))

        if m.get('ComponentType') is not None:
            self.component_type = m.get('ComponentType')

        return self

class CreateClusterRequestComponentsComponentConfig(DaraModel):
    def __init__(
        self,
        basic_args: Any = None,
        node_units: List[Any] = None,
    ):
        # The basic parameters of the component.
        self.basic_args = basic_args
        # The node pool configuration, which is used to establish the mapping between node groups and node pools. This parameter is required when ComponentType is set to ACKEdge. Leave this parameter empty for other component types.
        self.node_units = node_units

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.basic_args is not None:
            result['BasicArgs'] = self.basic_args

        if self.node_units is not None:
            result['NodeUnits'] = self.node_units

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BasicArgs') is not None:
            self.basic_args = m.get('BasicArgs')

        if m.get('NodeUnits') is not None:
            self.node_units = m.get('NodeUnits')

        return self

