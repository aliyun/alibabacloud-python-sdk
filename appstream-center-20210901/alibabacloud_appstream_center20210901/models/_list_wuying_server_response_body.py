# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class ListWuyingServerResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
        wuying_server_list: List[main_models.ListWuyingServerResponseBodyWuyingServerList] = None,
    ):
        # The page number.
        self.page_number = page_number
        # The page size.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total count.
        self.total_count = total_count
        # The list of workstation information.
        self.wuying_server_list = wuying_server_list

    def validate(self):
        if self.wuying_server_list:
            for v1 in self.wuying_server_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        result['WuyingServerList'] = []
        if self.wuying_server_list is not None:
            for k1 in self.wuying_server_list:
                result['WuyingServerList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        self.wuying_server_list = []
        if m.get('WuyingServerList') is not None:
            for k1 in m.get('WuyingServerList'):
                temp_model = main_models.ListWuyingServerResponseBodyWuyingServerList()
                self.wuying_server_list.append(temp_model.from_map(k1))

        return self

class ListWuyingServerResponseBodyWuyingServerList(DaraModel):
    def __init__(
        self,
        add_virtual_node_pool_status: str = None,
        ali_uid: int = None,
        bandwidth: int = None,
        biz_region_id: str = None,
        charge_type: str = None,
        create_time: str = None,
        data_disk: List[main_models.ListWuyingServerResponseBodyWuyingServerListDataDisk] = None,
        eni_private_ip_address_quantity: int = None,
        erdma_status: str = None,
        expired_time: str = None,
        fota_version: str = None,
        image_id: str = None,
        image_name: str = None,
        instance_info_list: List[main_models.ListWuyingServerResponseBodyWuyingServerListInstanceInfoList] = None,
        max_price: float = None,
        network_interface_ip: str = None,
        office_site_id: str = None,
        office_site_name: str = None,
        office_site_type: str = None,
        os_type: str = None,
        policy_group_id_list: List[str] = None,
        private_ip_sets: List[main_models.ListWuyingServerResponseBodyWuyingServerListPrivateIpSets] = None,
        resource_session_status: str = None,
        security_group_ids: List[str] = None,
        server_instance_type_info: main_models.ListWuyingServerResponseBodyWuyingServerListServerInstanceTypeInfo = None,
        server_model_info: main_models.ListWuyingServerResponseBodyWuyingServerListServerModelInfo = None,
        sessions: List[main_models.ListWuyingServerResponseBodyWuyingServerListSessions] = None,
        status: str = None,
        sub_pay_type: str = None,
        support_asp: bool = None,
        system_disk_category: str = None,
        system_disk_id: str = None,
        system_disk_performance_level: str = None,
        system_disk_size: int = None,
        timer_group_id: str = None,
        users: List[str] = None,
        virtual_kubelet_ip: str = None,
        virtual_node_pool_id: str = None,
        vk_upgrade_needed: bool = None,
        vk_version: str = None,
        wuying_server_id: str = None,
        wuying_server_name: str = None,
        zone_id: str = None,
    ):
        # The status of adding the instance to a virtual node pool.
        self.add_virtual_node_pool_status = add_virtual_node_pool_status
        # The tenant UID.
        self.ali_uid = ali_uid
        # The bandwidth in Mbps.
        self.bandwidth = bandwidth
        # The region ID.
        self.biz_region_id = biz_region_id
        # The billing method.
        self.charge_type = charge_type
        # The creation time in ISO 8601 format.
        self.create_time = create_time
        # The list of data cloud disks.
        self.data_disk = data_disk
        # The maximum number of private IP addresses per elastic network interface (ENI), including the primary IP address.
        self.eni_private_ip_address_quantity = eni_private_ip_address_quantity
        # The eRDMA activation status. Valid values: disabled, enabling, enabled, and failed.
        self.erdma_status = erdma_status
        # The expiration time in ISO 8601 format.
        self.expired_time = expired_time
        # The FOTA version.
        self.fota_version = fota_version
        # The image ID.
        self.image_id = image_id
        # The image name.
        self.image_name = image_name
        # The list of workspace instances.
        self.instance_info_list = instance_info_list
        # The maximum price for a spot instance.
        self.max_price = max_price
        # The internal IP address.
        self.network_interface_ip = network_interface_ip
        # The office network ID.
        self.office_site_id = office_site_id
        # The office network name.
        self.office_site_name = office_site_name
        # The office network type.
        self.office_site_type = office_site_type
        # The operating system type.
        self.os_type = os_type
        # The list of policy group IDs.
        self.policy_group_id_list = policy_group_id_list
        # The set of private IP addresses, including the primary and secondary IP addresses.
        self.private_ip_sets = private_ip_sets
        # The status of the resource session.
        self.resource_session_status = resource_session_status
        # The list of security group IDs.
        self.security_group_ids = security_group_ids
        # The instance specifications.
        self.server_instance_type_info = server_instance_type_info
        # The model workspace information. This parameter is returned when a real model ID is configured for the delivery group.
        self.server_model_info = server_model_info
        # The list of sessions.
        self.sessions = sessions
        # The workstation status.
        self.status = status
        # The sub-payment method.
        self.sub_pay_type = sub_pay_type
        # Whether ASP streaming connection is supported.
        self.support_asp = support_asp
        # The system cloud disk category.
        self.system_disk_category = system_disk_category
        # The ID of the system cloud disk.
        self.system_disk_id = system_disk_id
        # The system cloud disk performance level.
        self.system_disk_performance_level = system_disk_performance_level
        # The system cloud disk size in GB.
        self.system_disk_size = system_disk_size
        # The ID of the scheduled task group.
        self.timer_group_id = timer_group_id
        # The list of authorized users.
        self.users = users
        # The IP address of the Virtual Kubelet node.
        self.virtual_kubelet_ip = virtual_kubelet_ip
        # The virtual node pool ID.
        self.virtual_node_pool_id = virtual_node_pool_id
        # Indicates whether a Virtual Kubelet upgrade is required.
        self.vk_upgrade_needed = vk_upgrade_needed
        # The Virtual Kubelet version.
        self.vk_version = vk_version
        # The workstation ID.
        self.wuying_server_id = wuying_server_id
        # The workstation name.
        self.wuying_server_name = wuying_server_name
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        if self.data_disk:
            for v1 in self.data_disk:
                 if v1:
                    v1.validate()
        if self.instance_info_list:
            for v1 in self.instance_info_list:
                 if v1:
                    v1.validate()
        if self.private_ip_sets:
            for v1 in self.private_ip_sets:
                 if v1:
                    v1.validate()
        if self.server_instance_type_info:
            self.server_instance_type_info.validate()
        if self.server_model_info:
            self.server_model_info.validate()
        if self.sessions:
            for v1 in self.sessions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add_virtual_node_pool_status is not None:
            result['AddVirtualNodePoolStatus'] = self.add_virtual_node_pool_status

        if self.ali_uid is not None:
            result['AliUid'] = self.ali_uid

        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        result['DataDisk'] = []
        if self.data_disk is not None:
            for k1 in self.data_disk:
                result['DataDisk'].append(k1.to_map() if k1 else None)

        if self.eni_private_ip_address_quantity is not None:
            result['EniPrivateIpAddressQuantity'] = self.eni_private_ip_address_quantity

        if self.erdma_status is not None:
            result['ErdmaStatus'] = self.erdma_status

        if self.expired_time is not None:
            result['ExpiredTime'] = self.expired_time

        if self.fota_version is not None:
            result['FotaVersion'] = self.fota_version

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        result['InstanceInfoList'] = []
        if self.instance_info_list is not None:
            for k1 in self.instance_info_list:
                result['InstanceInfoList'].append(k1.to_map() if k1 else None)

        if self.max_price is not None:
            result['MaxPrice'] = self.max_price

        if self.network_interface_ip is not None:
            result['NetworkInterfaceIp'] = self.network_interface_ip

        if self.office_site_id is not None:
            result['OfficeSiteId'] = self.office_site_id

        if self.office_site_name is not None:
            result['OfficeSiteName'] = self.office_site_name

        if self.office_site_type is not None:
            result['OfficeSiteType'] = self.office_site_type

        if self.os_type is not None:
            result['OsType'] = self.os_type

        if self.policy_group_id_list is not None:
            result['PolicyGroupIdList'] = self.policy_group_id_list

        result['PrivateIpSets'] = []
        if self.private_ip_sets is not None:
            for k1 in self.private_ip_sets:
                result['PrivateIpSets'].append(k1.to_map() if k1 else None)

        if self.resource_session_status is not None:
            result['ResourceSessionStatus'] = self.resource_session_status

        if self.security_group_ids is not None:
            result['SecurityGroupIds'] = self.security_group_ids

        if self.server_instance_type_info is not None:
            result['ServerInstanceTypeInfo'] = self.server_instance_type_info.to_map()

        if self.server_model_info is not None:
            result['ServerModelInfo'] = self.server_model_info.to_map()

        result['Sessions'] = []
        if self.sessions is not None:
            for k1 in self.sessions:
                result['Sessions'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        if self.sub_pay_type is not None:
            result['SubPayType'] = self.sub_pay_type

        if self.support_asp is not None:
            result['SupportASP'] = self.support_asp

        if self.system_disk_category is not None:
            result['SystemDiskCategory'] = self.system_disk_category

        if self.system_disk_id is not None:
            result['SystemDiskId'] = self.system_disk_id

        if self.system_disk_performance_level is not None:
            result['SystemDiskPerformanceLevel'] = self.system_disk_performance_level

        if self.system_disk_size is not None:
            result['SystemDiskSize'] = self.system_disk_size

        if self.timer_group_id is not None:
            result['TimerGroupId'] = self.timer_group_id

        if self.users is not None:
            result['Users'] = self.users

        if self.virtual_kubelet_ip is not None:
            result['VirtualKubeletIp'] = self.virtual_kubelet_ip

        if self.virtual_node_pool_id is not None:
            result['VirtualNodePoolId'] = self.virtual_node_pool_id

        if self.vk_upgrade_needed is not None:
            result['VkUpgradeNeeded'] = self.vk_upgrade_needed

        if self.vk_version is not None:
            result['VkVersion'] = self.vk_version

        if self.wuying_server_id is not None:
            result['WuyingServerId'] = self.wuying_server_id

        if self.wuying_server_name is not None:
            result['WuyingServerName'] = self.wuying_server_name

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddVirtualNodePoolStatus') is not None:
            self.add_virtual_node_pool_status = m.get('AddVirtualNodePoolStatus')

        if m.get('AliUid') is not None:
            self.ali_uid = m.get('AliUid')

        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        self.data_disk = []
        if m.get('DataDisk') is not None:
            for k1 in m.get('DataDisk'):
                temp_model = main_models.ListWuyingServerResponseBodyWuyingServerListDataDisk()
                self.data_disk.append(temp_model.from_map(k1))

        if m.get('EniPrivateIpAddressQuantity') is not None:
            self.eni_private_ip_address_quantity = m.get('EniPrivateIpAddressQuantity')

        if m.get('ErdmaStatus') is not None:
            self.erdma_status = m.get('ErdmaStatus')

        if m.get('ExpiredTime') is not None:
            self.expired_time = m.get('ExpiredTime')

        if m.get('FotaVersion') is not None:
            self.fota_version = m.get('FotaVersion')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        self.instance_info_list = []
        if m.get('InstanceInfoList') is not None:
            for k1 in m.get('InstanceInfoList'):
                temp_model = main_models.ListWuyingServerResponseBodyWuyingServerListInstanceInfoList()
                self.instance_info_list.append(temp_model.from_map(k1))

        if m.get('MaxPrice') is not None:
            self.max_price = m.get('MaxPrice')

        if m.get('NetworkInterfaceIp') is not None:
            self.network_interface_ip = m.get('NetworkInterfaceIp')

        if m.get('OfficeSiteId') is not None:
            self.office_site_id = m.get('OfficeSiteId')

        if m.get('OfficeSiteName') is not None:
            self.office_site_name = m.get('OfficeSiteName')

        if m.get('OfficeSiteType') is not None:
            self.office_site_type = m.get('OfficeSiteType')

        if m.get('OsType') is not None:
            self.os_type = m.get('OsType')

        if m.get('PolicyGroupIdList') is not None:
            self.policy_group_id_list = m.get('PolicyGroupIdList')

        self.private_ip_sets = []
        if m.get('PrivateIpSets') is not None:
            for k1 in m.get('PrivateIpSets'):
                temp_model = main_models.ListWuyingServerResponseBodyWuyingServerListPrivateIpSets()
                self.private_ip_sets.append(temp_model.from_map(k1))

        if m.get('ResourceSessionStatus') is not None:
            self.resource_session_status = m.get('ResourceSessionStatus')

        if m.get('SecurityGroupIds') is not None:
            self.security_group_ids = m.get('SecurityGroupIds')

        if m.get('ServerInstanceTypeInfo') is not None:
            temp_model = main_models.ListWuyingServerResponseBodyWuyingServerListServerInstanceTypeInfo()
            self.server_instance_type_info = temp_model.from_map(m.get('ServerInstanceTypeInfo'))

        if m.get('ServerModelInfo') is not None:
            temp_model = main_models.ListWuyingServerResponseBodyWuyingServerListServerModelInfo()
            self.server_model_info = temp_model.from_map(m.get('ServerModelInfo'))

        self.sessions = []
        if m.get('Sessions') is not None:
            for k1 in m.get('Sessions'):
                temp_model = main_models.ListWuyingServerResponseBodyWuyingServerListSessions()
                self.sessions.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubPayType') is not None:
            self.sub_pay_type = m.get('SubPayType')

        if m.get('SupportASP') is not None:
            self.support_asp = m.get('SupportASP')

        if m.get('SystemDiskCategory') is not None:
            self.system_disk_category = m.get('SystemDiskCategory')

        if m.get('SystemDiskId') is not None:
            self.system_disk_id = m.get('SystemDiskId')

        if m.get('SystemDiskPerformanceLevel') is not None:
            self.system_disk_performance_level = m.get('SystemDiskPerformanceLevel')

        if m.get('SystemDiskSize') is not None:
            self.system_disk_size = m.get('SystemDiskSize')

        if m.get('TimerGroupId') is not None:
            self.timer_group_id = m.get('TimerGroupId')

        if m.get('Users') is not None:
            self.users = m.get('Users')

        if m.get('VirtualKubeletIp') is not None:
            self.virtual_kubelet_ip = m.get('VirtualKubeletIp')

        if m.get('VirtualNodePoolId') is not None:
            self.virtual_node_pool_id = m.get('VirtualNodePoolId')

        if m.get('VkUpgradeNeeded') is not None:
            self.vk_upgrade_needed = m.get('VkUpgradeNeeded')

        if m.get('VkVersion') is not None:
            self.vk_version = m.get('VkVersion')

        if m.get('WuyingServerId') is not None:
            self.wuying_server_id = m.get('WuyingServerId')

        if m.get('WuyingServerName') is not None:
            self.wuying_server_name = m.get('WuyingServerName')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class ListWuyingServerResponseBodyWuyingServerListSessions(DaraModel):
    def __init__(
        self,
        resource_session_start_time: str = None,
        user_id: str = None,
    ):
        # The start time of the session in ISO 8601 format.
        self.resource_session_start_time = resource_session_start_time
        # The user ID.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_session_start_time is not None:
            result['ResourceSessionStartTime'] = self.resource_session_start_time

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceSessionStartTime') is not None:
            self.resource_session_start_time = m.get('ResourceSessionStartTime')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

class ListWuyingServerResponseBodyWuyingServerListServerModelInfo(DaraModel):
    def __init__(
        self,
        inference_engine: str = None,
        input_modalities: List[str] = None,
        max_model_len: int = None,
        max_num_seqs: int = None,
        model_access_method: str = None,
        model_id: str = None,
        model_name: str = None,
        model_service_inference_status: str = None,
        output_modalities: List[str] = None,
        run_config: Dict[str, Any] = None,
        served_model_name: str = None,
    ):
        # The default inference engine in the deployment configuration.
        self.inference_engine = inference_engine
        # The list of model input modalities.
        self.input_modalities = input_modalities
        # The maximum context length in the runtime configuration, measured in tokens.
        self.max_model_len = max_model_len
        # The maximum concurrency in the runtime configuration.
        self.max_num_seqs = max_num_seqs
        # The model access method. Valid values: Normal for standard access and Lan for LAN access.
        self.model_access_method = model_access_method
        # The ID of the real model associated with the workspace.
        self.model_id = model_id
        # The display name of the model.
        self.model_name = model_name
        # The model service inference status reported by the unique persistent session of the workspace. This field is omitted when no status is available.
        self.model_service_inference_status = model_service_inference_status
        # The list of model output modalities.
        self.output_modalities = output_modalities
        # The model runtime parameters saved during workspace creation. The key names and JSON value types are returned based on the purchased specifications.
        self.run_config = run_config
        # The custom model ID used when accessing the model service.
        self.served_model_name = served_model_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.inference_engine is not None:
            result['InferenceEngine'] = self.inference_engine

        if self.input_modalities is not None:
            result['InputModalities'] = self.input_modalities

        if self.max_model_len is not None:
            result['MaxModelLen'] = self.max_model_len

        if self.max_num_seqs is not None:
            result['MaxNumSeqs'] = self.max_num_seqs

        if self.model_access_method is not None:
            result['ModelAccessMethod'] = self.model_access_method

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_service_inference_status is not None:
            result['ModelServiceInferenceStatus'] = self.model_service_inference_status

        if self.output_modalities is not None:
            result['OutputModalities'] = self.output_modalities

        if self.run_config is not None:
            result['RunConfig'] = self.run_config

        if self.served_model_name is not None:
            result['ServedModelName'] = self.served_model_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InferenceEngine') is not None:
            self.inference_engine = m.get('InferenceEngine')

        if m.get('InputModalities') is not None:
            self.input_modalities = m.get('InputModalities')

        if m.get('MaxModelLen') is not None:
            self.max_model_len = m.get('MaxModelLen')

        if m.get('MaxNumSeqs') is not None:
            self.max_num_seqs = m.get('MaxNumSeqs')

        if m.get('ModelAccessMethod') is not None:
            self.model_access_method = m.get('ModelAccessMethod')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelServiceInferenceStatus') is not None:
            self.model_service_inference_status = m.get('ModelServiceInferenceStatus')

        if m.get('OutputModalities') is not None:
            self.output_modalities = m.get('OutputModalities')

        if m.get('RunConfig') is not None:
            self.run_config = m.get('RunConfig')

        if m.get('ServedModelName') is not None:
            self.served_model_name = m.get('ServedModelName')

        return self

class ListWuyingServerResponseBodyWuyingServerListServerInstanceTypeInfo(DaraModel):
    def __init__(
        self,
        cpu: str = None,
        gpu: str = None,
        gpu_memory: int = None,
        gpu_spec: str = None,
        memory: int = None,
        server_instance_type: str = None,
    ):
        # The number of vCPUs.
        self.cpu = cpu
        # The number of GPUs.
        self.gpu = gpu
        # The GPU memory size in MB.
        self.gpu_memory = gpu_memory
        # The GPU specifications.
        self.gpu_spec = gpu_spec
        # The memory size in MB.
        self.memory = memory
        # The workstation specification.
        self.server_instance_type = server_instance_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.gpu is not None:
            result['Gpu'] = self.gpu

        if self.gpu_memory is not None:
            result['GpuMemory'] = self.gpu_memory

        if self.gpu_spec is not None:
            result['GpuSpec'] = self.gpu_spec

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.server_instance_type is not None:
            result['ServerInstanceType'] = self.server_instance_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('Gpu') is not None:
            self.gpu = m.get('Gpu')

        if m.get('GpuMemory') is not None:
            self.gpu_memory = m.get('GpuMemory')

        if m.get('GpuSpec') is not None:
            self.gpu_spec = m.get('GpuSpec')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('ServerInstanceType') is not None:
            self.server_instance_type = m.get('ServerInstanceType')

        return self

class ListWuyingServerResponseBodyWuyingServerListPrivateIpSets(DaraModel):
    def __init__(
        self,
        primary: bool = None,
        private_ip_address: str = None,
    ):
        # Indicates whether the IP address is the primary private IP address. A value of true indicates the primary private IP address, and a value of false indicates a secondary private IP address.
        self.primary = primary
        # The private IP address.
        self.private_ip_address = private_ip_address

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.primary is not None:
            result['Primary'] = self.primary

        if self.private_ip_address is not None:
            result['PrivateIpAddress'] = self.private_ip_address

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Primary') is not None:
            self.primary = m.get('Primary')

        if m.get('PrivateIpAddress') is not None:
            self.private_ip_address = m.get('PrivateIpAddress')

        return self

class ListWuyingServerResponseBodyWuyingServerListInstanceInfoList(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        network_interface_id: str = None,
    ):
        # The instance ID.
        self.instance_id = instance_id
        # The ID of the elastic network interface (ENI).
        self.network_interface_id = network_interface_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.network_interface_id is not None:
            result['NetworkInterfaceId'] = self.network_interface_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NetworkInterfaceId') is not None:
            self.network_interface_id = m.get('NetworkInterfaceId')

        return self

class ListWuyingServerResponseBodyWuyingServerListDataDisk(DaraModel):
    def __init__(
        self,
        data_disk_category: str = None,
        data_disk_id: str = None,
        data_disk_no: str = None,
        data_disk_performance_level: str = None,
        data_disk_size: int = None,
    ):
        # The data cloud disk category.
        self.data_disk_category = data_disk_category
        # The data cloud disk ID.
        self.data_disk_id = data_disk_id
        # The data cloud disk sequence number.
        self.data_disk_no = data_disk_no
        # The data cloud disk performance level.
        self.data_disk_performance_level = data_disk_performance_level
        # The data cloud disk size in GB.
        self.data_disk_size = data_disk_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_disk_category is not None:
            result['DataDiskCategory'] = self.data_disk_category

        if self.data_disk_id is not None:
            result['DataDiskId'] = self.data_disk_id

        if self.data_disk_no is not None:
            result['DataDiskNo'] = self.data_disk_no

        if self.data_disk_performance_level is not None:
            result['DataDiskPerformanceLevel'] = self.data_disk_performance_level

        if self.data_disk_size is not None:
            result['DataDiskSize'] = self.data_disk_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataDiskCategory') is not None:
            self.data_disk_category = m.get('DataDiskCategory')

        if m.get('DataDiskId') is not None:
            self.data_disk_id = m.get('DataDiskId')

        if m.get('DataDiskNo') is not None:
            self.data_disk_no = m.get('DataDiskNo')

        if m.get('DataDiskPerformanceLevel') is not None:
            self.data_disk_performance_level = m.get('DataDiskPerformanceLevel')

        if m.get('DataDiskSize') is not None:
            self.data_disk_size = m.get('DataDiskSize')

        return self

