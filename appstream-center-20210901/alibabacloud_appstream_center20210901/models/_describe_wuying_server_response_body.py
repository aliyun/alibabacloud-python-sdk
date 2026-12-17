# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class DescribeWuyingServerResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeWuyingServerResponseBodyData = None,
        request_id: str = None,
    ):
        # The development host details.
        self.data = data
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DescribeWuyingServerResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeWuyingServerResponseBodyData(DaraModel):
    def __init__(
        self,
        bandwidth: int = None,
        biz_region_id: str = None,
        charge_type: str = None,
        create_time: str = None,
        eni_private_ip_address_quantity: int = None,
        expired_time: str = None,
        image_id: str = None,
        image_name: str = None,
        network_interface_ip: str = None,
        office_site_id: str = None,
        office_site_name: str = None,
        office_site_type: str = None,
        os_type: str = None,
        private_ip_sets: List[main_models.DescribeWuyingServerResponseBodyDataPrivateIpSets] = None,
        server_instance_type_info: main_models.DescribeWuyingServerResponseBodyDataServerInstanceTypeInfo = None,
        server_model_info: main_models.DescribeWuyingServerResponseBodyDataServerModelInfo = None,
        status: str = None,
        support_asp: bool = None,
        system_disk_category: str = None,
        system_disk_size: int = None,
        wuying_server_id: str = None,
        wuying_server_name: str = None,
    ):
        # The bandwidth. Unit: Mbit/s.
        self.bandwidth = bandwidth
        # The region ID.
        self.biz_region_id = biz_region_id
        # The billing method.
        self.charge_type = charge_type
        # The creation time, in the 12-hour US English date and time format.
        self.create_time = create_time
        # The maximum number of private IP addresses per elastic network interface (ENI), including the primary IP address.
        self.eni_private_ip_address_quantity = eni_private_ip_address_quantity
        # The expiration time, in the 12-hour US English date and time format.
        self.expired_time = expired_time
        # The image ID.
        self.image_id = image_id
        # The image name.
        self.image_name = image_name
        # The internal IP address.
        self.network_interface_ip = network_interface_ip
        # The workspace ID.
        self.office_site_id = office_site_id
        # The workspace name.
        self.office_site_name = office_site_name
        # The workspace type.
        self.office_site_type = office_site_type
        # The operating system type.
        self.os_type = os_type
        # The set of private IP addresses, including the primary and secondary IP addresses.
        self.private_ip_sets = private_ip_sets
        # The instance type information.
        self.server_instance_type_info = server_instance_type_info
        # The model workstation information. This parameter is returned when a real model ID is configured for the delivery group.
        self.server_model_info = server_model_info
        # The status of the development host.
        self.status = status
        # Whether ASP streaming connection is supported.
        self.support_asp = support_asp
        # The type of the system cloud disk.
        self.system_disk_category = system_disk_category
        # The size of the system cloud disk. Unit: GB.
        self.system_disk_size = system_disk_size
        # The ID of the development host.
        self.wuying_server_id = wuying_server_id
        # The name of the development host.
        self.wuying_server_name = wuying_server_name

    def validate(self):
        if self.private_ip_sets:
            for v1 in self.private_ip_sets:
                 if v1:
                    v1.validate()
        if self.server_instance_type_info:
            self.server_instance_type_info.validate()
        if self.server_model_info:
            self.server_model_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.biz_region_id is not None:
            result['BizRegionId'] = self.biz_region_id

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.eni_private_ip_address_quantity is not None:
            result['EniPrivateIpAddressQuantity'] = self.eni_private_ip_address_quantity

        if self.expired_time is not None:
            result['ExpiredTime'] = self.expired_time

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.image_name is not None:
            result['ImageName'] = self.image_name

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

        result['PrivateIpSets'] = []
        if self.private_ip_sets is not None:
            for k1 in self.private_ip_sets:
                result['PrivateIpSets'].append(k1.to_map() if k1 else None)

        if self.server_instance_type_info is not None:
            result['ServerInstanceTypeInfo'] = self.server_instance_type_info.to_map()

        if self.server_model_info is not None:
            result['ServerModelInfo'] = self.server_model_info.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.support_asp is not None:
            result['SupportASP'] = self.support_asp

        if self.system_disk_category is not None:
            result['SystemDiskCategory'] = self.system_disk_category

        if self.system_disk_size is not None:
            result['SystemDiskSize'] = self.system_disk_size

        if self.wuying_server_id is not None:
            result['WuyingServerId'] = self.wuying_server_id

        if self.wuying_server_name is not None:
            result['WuyingServerName'] = self.wuying_server_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('BizRegionId') is not None:
            self.biz_region_id = m.get('BizRegionId')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('EniPrivateIpAddressQuantity') is not None:
            self.eni_private_ip_address_quantity = m.get('EniPrivateIpAddressQuantity')

        if m.get('ExpiredTime') is not None:
            self.expired_time = m.get('ExpiredTime')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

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

        self.private_ip_sets = []
        if m.get('PrivateIpSets') is not None:
            for k1 in m.get('PrivateIpSets'):
                temp_model = main_models.DescribeWuyingServerResponseBodyDataPrivateIpSets()
                self.private_ip_sets.append(temp_model.from_map(k1))

        if m.get('ServerInstanceTypeInfo') is not None:
            temp_model = main_models.DescribeWuyingServerResponseBodyDataServerInstanceTypeInfo()
            self.server_instance_type_info = temp_model.from_map(m.get('ServerInstanceTypeInfo'))

        if m.get('ServerModelInfo') is not None:
            temp_model = main_models.DescribeWuyingServerResponseBodyDataServerModelInfo()
            self.server_model_info = temp_model.from_map(m.get('ServerModelInfo'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SupportASP') is not None:
            self.support_asp = m.get('SupportASP')

        if m.get('SystemDiskCategory') is not None:
            self.system_disk_category = m.get('SystemDiskCategory')

        if m.get('SystemDiskSize') is not None:
            self.system_disk_size = m.get('SystemDiskSize')

        if m.get('WuyingServerId') is not None:
            self.wuying_server_id = m.get('WuyingServerId')

        if m.get('WuyingServerName') is not None:
            self.wuying_server_name = m.get('WuyingServerName')

        return self

class DescribeWuyingServerResponseBodyDataServerModelInfo(DaraModel):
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
        # The list of input modalities for the model.
        self.input_modalities = input_modalities
        # The maximum context length in the runtime configuration. Unit: tokens.
        self.max_model_len = max_model_len
        # The maximum concurrency in the runtime configuration.
        self.max_num_seqs = max_num_seqs
        # The model access method. Valid values:
        # - Normal: Standard access.
        # - Lan: Local area network (LAN) access.
        self.model_access_method = model_access_method
        # The real model ID associated with the workstation.
        self.model_id = model_id
        # The display name of the model.
        self.model_name = model_name
        # The model service inference status reported by the unique persistent session of the workstation. This parameter is omitted when no status is available.
        self.model_service_inference_status = model_service_inference_status
        # The list of output modalities for the model.
        self.output_modalities = output_modalities
        # The model runtime parameters saved when the workstation is created. The key names and JSON value types are returned based on the purchased specifications.
        self.run_config = run_config
        # The custom model ID used when connecting to the model service.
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

class DescribeWuyingServerResponseBodyDataServerInstanceTypeInfo(DaraModel):
    def __init__(
        self,
        cpu: str = None,
        gpu: str = None,
        gpu_memory: int = None,
        gpu_spec: str = None,
        memory: int = None,
        server_instance_type: str = None,
    ):
        # The number of CPU cores.
        self.cpu = cpu
        # The number of GPUs, represented as a string.
        self.gpu = gpu
        # The GPU memory size in MB.
        self.gpu_memory = gpu_memory
        # The description of the GPU specifications.
        self.gpu_spec = gpu_spec
        # The memory size in MB.
        self.memory = memory
        # The instance type.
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

class DescribeWuyingServerResponseBodyDataPrivateIpSets(DaraModel):
    def __init__(
        self,
        primary: bool = None,
        private_ip_address: str = None,
    ):
        # Indicates whether the IP address is the primary private IP address. Valid values:
        # - true: The IP address is the primary private IP address.
        # - false: The IP address is a secondary private IP address.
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

