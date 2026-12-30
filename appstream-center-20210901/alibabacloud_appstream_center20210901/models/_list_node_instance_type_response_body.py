# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_appstream_center20210901 import models as main_models
from darabonba.model import DaraModel

class ListNodeInstanceTypeResponseBody(DaraModel):
    def __init__(
        self,
        node_instance_type_models: List[main_models.ListNodeInstanceTypeResponseBodyNodeInstanceTypeModels] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of resource specifications.
        self.node_instance_type_models = node_instance_type_models
        # The page number of the current query results.
        self.page_number = page_number
        # The number of query results per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of query results.
        self.total_count = total_count

    def validate(self):
        if self.node_instance_type_models:
            for v1 in self.node_instance_type_models:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['NodeInstanceTypeModels'] = []
        if self.node_instance_type_models is not None:
            for k1 in self.node_instance_type_models:
                result['NodeInstanceTypeModels'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.node_instance_type_models = []
        if m.get('NodeInstanceTypeModels') is not None:
            for k1 in m.get('NodeInstanceTypeModels'):
                temp_model = main_models.ListNodeInstanceTypeResponseBodyNodeInstanceTypeModels()
                self.node_instance_type_models.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListNodeInstanceTypeResponseBodyNodeInstanceTypeModels(DaraModel):
    def __init__(
        self,
        cpu: str = None,
        ecs_gpu_memory: int = None,
        fixed_system_disk_size: int = None,
        gpu: str = None,
        gpu_memory: int = None,
        gpu_spec: str = None,
        max_capacity: int = None,
        memory: int = None,
        node_instance_type: str = None,
        node_instance_type_family: str = None,
        node_type_name: str = None,
        request_id: str = None,
        wuying_server_model_meta_info: main_models.ListNodeInstanceTypeResponseBodyNodeInstanceTypeModelsWuyingServerModelMetaInfo = None,
    ):
        # The number of vCPUs.
        self.cpu = cpu
        # The GPU memory capacity of a single full card, in MB. This parameter is empty when not configured.
        self.ecs_gpu_memory = ecs_gpu_memory
        # The fixed system cloud disk size of the instance type, in GiB. This parameter is not returned if the size is not limited.
        self.fixed_system_disk_size = fixed_system_disk_size
        # The number of GPUs.
        self.gpu = gpu
        # The size of the GPU memory, in MB.
        self.gpu_memory = gpu_memory
        # The GPU model for the optional model specification.
        self.gpu_spec = gpu_spec
        # The maximum number of concurrent sessions, which is the number of sessions that can be connected to a single resource at the same time. If too many sessions are connected at the same time, the user experience of the application may degrade. The valid values vary based on the resource specification. The valid values for each resource specification are as follows:
        # 
        # - appstreaming.general.2c4g: 1
        # - appstreaming.general.4c8g: 1 to 2
        # - appstreaming.general.8c16g: 1 to 4
        # - appstreaming.vgpu.8c16g.4g: 1 to 4
        # - appstreaming.vgpu.8c31g.16g: 1 to 4
        # - appstreaming.vgpu.14c93g.12g: 1 to 7
        # - appstreaming.vgpu.4c10g.2gt4: 1 to 2
        # - appstreaming.vgpu.4c16g.2ga10: 1 to 2
        # - appstreaming.vgpu.8c16g.4g: 1 to 4
        # - appstreaming.vgpu.8c31g.16g: 1 to 4
        # - appstreaming.vgpu.8c16g.4gt4: 1 to 4
        # - appstreaming.vgpu.8c32g.4ga10: 1 to 4
        # - appstreaming.vgpu.12c46g.11g28: 1 to 6
        # - appstreaming.vgpu.14c93g.12g: 1 to 7
        # - appstreaming.vgpu.16c32g.8g: 1 to 8
        # - appstreaming.vgpu.16c62g.8ga10: 1 to 8
        self.max_capacity = max_capacity
        # The memory size. Unit: MB.
        self.memory = memory
        # The ID of the resource specification type.
        self.node_instance_type = node_instance_type
        # The resource specification family.
        self.node_instance_type_family = node_instance_type_family
        # The name of the resource specification.
        self.node_type_name = node_type_name
        # The request ID.
        self.request_id = request_id
        # The deployment parameters of the selected model under the current specification. This parameter is returned when a model is selected.
        self.wuying_server_model_meta_info = wuying_server_model_meta_info

    def validate(self):
        if self.wuying_server_model_meta_info:
            self.wuying_server_model_meta_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.ecs_gpu_memory is not None:
            result['EcsGpuMemory'] = self.ecs_gpu_memory

        if self.fixed_system_disk_size is not None:
            result['FixedSystemDiskSize'] = self.fixed_system_disk_size

        if self.gpu is not None:
            result['Gpu'] = self.gpu

        if self.gpu_memory is not None:
            result['GpuMemory'] = self.gpu_memory

        if self.gpu_spec is not None:
            result['GpuSpec'] = self.gpu_spec

        if self.max_capacity is not None:
            result['MaxCapacity'] = self.max_capacity

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.node_instance_type is not None:
            result['NodeInstanceType'] = self.node_instance_type

        if self.node_instance_type_family is not None:
            result['NodeInstanceTypeFamily'] = self.node_instance_type_family

        if self.node_type_name is not None:
            result['NodeTypeName'] = self.node_type_name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.wuying_server_model_meta_info is not None:
            result['WuyingServerModelMetaInfo'] = self.wuying_server_model_meta_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('EcsGpuMemory') is not None:
            self.ecs_gpu_memory = m.get('EcsGpuMemory')

        if m.get('FixedSystemDiskSize') is not None:
            self.fixed_system_disk_size = m.get('FixedSystemDiskSize')

        if m.get('Gpu') is not None:
            self.gpu = m.get('Gpu')

        if m.get('GpuMemory') is not None:
            self.gpu_memory = m.get('GpuMemory')

        if m.get('GpuSpec') is not None:
            self.gpu_spec = m.get('GpuSpec')

        if m.get('MaxCapacity') is not None:
            self.max_capacity = m.get('MaxCapacity')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('NodeInstanceType') is not None:
            self.node_instance_type = m.get('NodeInstanceType')

        if m.get('NodeInstanceTypeFamily') is not None:
            self.node_instance_type_family = m.get('NodeInstanceTypeFamily')

        if m.get('NodeTypeName') is not None:
            self.node_type_name = m.get('NodeTypeName')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('WuyingServerModelMetaInfo') is not None:
            temp_model = main_models.ListNodeInstanceTypeResponseBodyNodeInstanceTypeModelsWuyingServerModelMetaInfo()
            self.wuying_server_model_meta_info = temp_model.from_map(m.get('WuyingServerModelMetaInfo'))

        return self

class ListNodeInstanceTypeResponseBodyNodeInstanceTypeModelsWuyingServerModelMetaInfo(DaraModel):
    def __init__(
        self,
        default_inference_engine: str = None,
        description: str = None,
        display_properties: Dict[str, Any] = None,
        first_token_latency_seconds: float = None,
        image_id: str = None,
        input_modalities: List[str] = None,
        machine_input_tokens_per_second: int = None,
        machine_output_tokens_per_second: int = None,
        max_model_len: int = None,
        max_model_len_max: int = None,
        max_model_len_min: int = None,
        max_num_seqs_max: int = None,
        max_num_seqs_min: int = None,
        model_id: str = None,
        model_name: str = None,
        output_modalities: List[str] = None,
        recommended: bool = None,
        recommended_max_num_seqs: int = None,
        run_config_defaults: Dict[str, Any] = None,
        run_config_options: Dict[str, List[Any]] = None,
    ):
        # The default inference engine of the model under the current specification. This parameter is empty when not configured.
        self.default_inference_engine = default_inference_engine
        # The model description returned in the requested language. This parameter falls back to zh-CN when the corresponding text is missing.
        self.description = description
        # The model display properties for the current specification, such as the output resolution and the reference duration for video generation.
        self.display_properties = display_properties
        # The reference first token latency, in seconds. This parameter is empty when not evaluated.
        self.first_token_latency_seconds = first_token_latency_seconds
        # The ID of the central image used by the model under the current specification.
        self.image_id = image_id
        # The list of input modalities.
        self.input_modalities = input_modalities
        # The reference input processing speed of the entire machine, in tokens/s. This parameter is empty when not configured.
        self.machine_input_tokens_per_second = machine_input_tokens_per_second
        # The reference output processing speed of the entire machine, in tokens/s. This parameter is empty when not configured.
        self.machine_output_tokens_per_second = machine_output_tokens_per_second
        # The default maximum context length, in tokens.
        self.max_model_len = max_model_len
        # The upper limit of the configurable maximum contextual length, in tokens, including the border.
        self.max_model_len_max = max_model_len_max
        # The lower limit of the configurable maximum contextual length, in tokens, including the border.
        self.max_model_len_min = max_model_len_min
        # The upper limit of the configurable maximum concurrency, inclusive.
        self.max_num_seqs_max = max_num_seqs_max
        # The lower limit of the configurable maximum concurrency, inclusive.
        self.max_num_seqs_min = max_num_seqs_min
        # The model ID.
        self.model_id = model_id
        # The display name of the model.
        self.model_name = model_name
        # The list of output modalities.
        self.output_modalities = output_modalities
        # Specifies whether the model is recommended to use the current specification. The default value is false when not configured.
        self.recommended = recommended
        # The recommended maximum concurrency.
        self.recommended_max_num_seqs = recommended_max_num_seqs
        # The model runtime parameters and their default values for the current specification.
        self.run_config_defaults = run_config_defaults
        # The list of available values for each runtime parameter. Only parameters configured with enumerations are returned, and the JSON value types of the options are preserved.
        self.run_config_options = run_config_options

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_inference_engine is not None:
            result['DefaultInferenceEngine'] = self.default_inference_engine

        if self.description is not None:
            result['Description'] = self.description

        if self.display_properties is not None:
            result['DisplayProperties'] = self.display_properties

        if self.first_token_latency_seconds is not None:
            result['FirstTokenLatencySeconds'] = self.first_token_latency_seconds

        if self.image_id is not None:
            result['ImageId'] = self.image_id

        if self.input_modalities is not None:
            result['InputModalities'] = self.input_modalities

        if self.machine_input_tokens_per_second is not None:
            result['MachineInputTokensPerSecond'] = self.machine_input_tokens_per_second

        if self.machine_output_tokens_per_second is not None:
            result['MachineOutputTokensPerSecond'] = self.machine_output_tokens_per_second

        if self.max_model_len is not None:
            result['MaxModelLen'] = self.max_model_len

        if self.max_model_len_max is not None:
            result['MaxModelLenMax'] = self.max_model_len_max

        if self.max_model_len_min is not None:
            result['MaxModelLenMin'] = self.max_model_len_min

        if self.max_num_seqs_max is not None:
            result['MaxNumSeqsMax'] = self.max_num_seqs_max

        if self.max_num_seqs_min is not None:
            result['MaxNumSeqsMin'] = self.max_num_seqs_min

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.output_modalities is not None:
            result['OutputModalities'] = self.output_modalities

        if self.recommended is not None:
            result['Recommended'] = self.recommended

        if self.recommended_max_num_seqs is not None:
            result['RecommendedMaxNumSeqs'] = self.recommended_max_num_seqs

        if self.run_config_defaults is not None:
            result['RunConfigDefaults'] = self.run_config_defaults

        if self.run_config_options is not None:
            result['RunConfigOptions'] = self.run_config_options

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultInferenceEngine') is not None:
            self.default_inference_engine = m.get('DefaultInferenceEngine')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayProperties') is not None:
            self.display_properties = m.get('DisplayProperties')

        if m.get('FirstTokenLatencySeconds') is not None:
            self.first_token_latency_seconds = m.get('FirstTokenLatencySeconds')

        if m.get('ImageId') is not None:
            self.image_id = m.get('ImageId')

        if m.get('InputModalities') is not None:
            self.input_modalities = m.get('InputModalities')

        if m.get('MachineInputTokensPerSecond') is not None:
            self.machine_input_tokens_per_second = m.get('MachineInputTokensPerSecond')

        if m.get('MachineOutputTokensPerSecond') is not None:
            self.machine_output_tokens_per_second = m.get('MachineOutputTokensPerSecond')

        if m.get('MaxModelLen') is not None:
            self.max_model_len = m.get('MaxModelLen')

        if m.get('MaxModelLenMax') is not None:
            self.max_model_len_max = m.get('MaxModelLenMax')

        if m.get('MaxModelLenMin') is not None:
            self.max_model_len_min = m.get('MaxModelLenMin')

        if m.get('MaxNumSeqsMax') is not None:
            self.max_num_seqs_max = m.get('MaxNumSeqsMax')

        if m.get('MaxNumSeqsMin') is not None:
            self.max_num_seqs_min = m.get('MaxNumSeqsMin')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('OutputModalities') is not None:
            self.output_modalities = m.get('OutputModalities')

        if m.get('Recommended') is not None:
            self.recommended = m.get('Recommended')

        if m.get('RecommendedMaxNumSeqs') is not None:
            self.recommended_max_num_seqs = m.get('RecommendedMaxNumSeqs')

        if m.get('RunConfigDefaults') is not None:
            self.run_config_defaults = m.get('RunConfigDefaults')

        if m.get('RunConfigOptions') is not None:
            self.run_config_options = m.get('RunConfigOptions')

        return self

