# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class DescribeAvailableModelsResponseBody(DaraModel):
    def __init__(
        self,
        engine: str = None,
        engine_version: str = None,
        items: List[main_models.DescribeAvailableModelsResponseBodyItems] = None,
        model_type: str = None,
        request_id: str = None,
        tune_arch: str = None,
    ):
        # The database engine.
        self.engine = engine
        # The DPI engine version.
        self.engine_version = engine_version
        # The list of models.
        self.items = items
        # The model type corresponding to the request.
        self.model_type = model_type
        # The request ID.
        self.request_id = request_id
        # The model fine-tuning architecture.
        self.tune_arch = tune_arch

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.engine is not None:
            result['Engine'] = self.engine

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.tune_arch is not None:
            result['TuneArch'] = self.tune_arch

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeAvailableModelsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TuneArch') is not None:
            self.tune_arch = m.get('TuneArch')

        return self

class DescribeAvailableModelsResponseBodyItems(DaraModel):
    def __init__(
        self,
        base_model_name: str = None,
        command_preview: str = None,
        container_env: Dict[str, str] = None,
        custom_image_source: str = None,
        custom_model_name: str = None,
        custom_oss_bucket_name: str = None,
        custom_oss_bucket_path: str = None,
        dbinstance_class: str = None,
        default_model_input_range: str = None,
        direct_command: str = None,
        display_model_name: str = None,
        gmt_modified: str = None,
        gpu_required: List[main_models.DescribeAvailableModelsResponseBodyItemsGpuRequired] = None,
        image_import_status: str = None,
        image_name: str = None,
        inference_engine: str = None,
        minimum_cpu: int = None,
        minimum_memory: int = None,
        model_id: int = None,
        model_input_ranges: List[str] = None,
        model_name: str = None,
        model_params: Dict[str, str] = None,
        model_series: str = None,
        model_spec: str = None,
        model_type: str = None,
        oss_path: str = None,
        pfs_instance_id: str = None,
        pfs_path: str = None,
        public_weight_id: str = None,
        region_id: str = None,
        registration_version: str = None,
        source: str = None,
        supported_gpu_models: List[str] = None,
        tune_arch: str = None,
    ):
        # The registered foundation model.
        self.base_model_name = base_model_name
        # The preview of the full startup command for the default deployment configuration of the model. After selecting the specification and engine, use the corresponding CommandPreview in DescribeModelClassList.
        self.command_preview = command_preview
        # The container startup environment variables of the custom model registration.
        self.container_env = container_env
        # The source image address registered by the customer.
        self.custom_image_source = custom_image_source
        # The registration key of the custom model.
        self.custom_model_name = custom_model_name
        # The name of the source OSS bucket.
        self.custom_oss_bucket_name = custom_oss_bucket_name
        # The path in the source OSS bucket.
        self.custom_oss_bucket_path = custom_oss_bucket_path
        # The deployment specification of the custom model registration.
        self.dbinstance_class = dbinstance_class
        # The default input range code returned by the model catalog. Do not infer this value.
        self.default_model_input_range = default_model_input_range
        # The direct startup command of the custom model registration.
        self.direct_command = direct_command
        # The display name of the model.
        self.display_model_name = display_model_name
        # The last modification time of the registration.
        self.gmt_modified = gmt_modified
        # The supported GPU card types.
        self.gpu_required = gpu_required
        # The image import status. Valid values: Importing, Available, and Failed.
        self.image_import_status = image_import_status
        # The image address of the model service registered by the customer.
        self.image_name = image_name
        # The inference engine of the custom model registration.
        self.inference_engine = inference_engine
        # The minimum CPU.
        self.minimum_cpu = minimum_cpu
        # The minimum memory.
        self.minimum_memory = minimum_memory
        # The registration ID of the custom model.
        self.model_id = model_id
        # The full list of input range codes returned by the model catalog.
        self.model_input_ranges = model_input_ranges
        # The model name.
        self.model_name = model_name
        # The startup parameters of the custom model registration.
        self.model_params = model_params
        # The model series.
        self.model_series = model_series
        # The model billing specification, which may differ from the deployed model name.
        self.model_spec = model_spec
        # The model type.
        self.model_type = model_type
        # The OSS path of the custom model.
        self.oss_path = oss_path
        # The ID of the AI cache instance for the PFS source.
        self.pfs_instance_id = pfs_instance_id
        # The absolute weight directory for the PFS source.
        self.pfs_path = pfs_path
        # The model name in the public weight directory.
        self.public_weight_id = public_weight_id
        # The registered storage region.
        self.region_id = region_id
        # The registration version fingerprint of the model-level configuration. Pass this value as is to ExpectedRegistrationVersion when modifying the model-level configuration.
        self.registration_version = registration_version
        # The weight source. Valid values: oss, pfs, and public.
        self.source = source
        # The supported GPU models.
        self.supported_gpu_models = supported_gpu_models
        # The model fine-tuning architecture.
        self.tune_arch = tune_arch

    def validate(self):
        if self.gpu_required:
            for v1 in self.gpu_required:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.base_model_name is not None:
            result['BaseModelName'] = self.base_model_name

        if self.command_preview is not None:
            result['CommandPreview'] = self.command_preview

        if self.container_env is not None:
            result['ContainerEnv'] = self.container_env

        if self.custom_image_source is not None:
            result['CustomImageSource'] = self.custom_image_source

        if self.custom_model_name is not None:
            result['CustomModelName'] = self.custom_model_name

        if self.custom_oss_bucket_name is not None:
            result['CustomOssBucketName'] = self.custom_oss_bucket_name

        if self.custom_oss_bucket_path is not None:
            result['CustomOssBucketPath'] = self.custom_oss_bucket_path

        if self.dbinstance_class is not None:
            result['DBInstanceClass'] = self.dbinstance_class

        if self.default_model_input_range is not None:
            result['DefaultModelInputRange'] = self.default_model_input_range

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        result['GpuRequired'] = []
        if self.gpu_required is not None:
            for k1 in self.gpu_required:
                result['GpuRequired'].append(k1.to_map() if k1 else None)

        if self.image_import_status is not None:
            result['ImageImportStatus'] = self.image_import_status

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.inference_engine is not None:
            result['InferenceEngine'] = self.inference_engine

        if self.minimum_cpu is not None:
            result['MinimumCpu'] = self.minimum_cpu

        if self.minimum_memory is not None:
            result['MinimumMemory'] = self.minimum_memory

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_input_ranges is not None:
            result['ModelInputRanges'] = self.model_input_ranges

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_params is not None:
            result['ModelParams'] = self.model_params

        if self.model_series is not None:
            result['ModelSeries'] = self.model_series

        if self.model_spec is not None:
            result['ModelSpec'] = self.model_spec

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.oss_path is not None:
            result['OssPath'] = self.oss_path

        if self.pfs_instance_id is not None:
            result['PfsInstanceId'] = self.pfs_instance_id

        if self.pfs_path is not None:
            result['PfsPath'] = self.pfs_path

        if self.public_weight_id is not None:
            result['PublicWeightId'] = self.public_weight_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.registration_version is not None:
            result['RegistrationVersion'] = self.registration_version

        if self.source is not None:
            result['Source'] = self.source

        if self.supported_gpu_models is not None:
            result['SupportedGpuModels'] = self.supported_gpu_models

        if self.tune_arch is not None:
            result['TuneArch'] = self.tune_arch

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BaseModelName') is not None:
            self.base_model_name = m.get('BaseModelName')

        if m.get('CommandPreview') is not None:
            self.command_preview = m.get('CommandPreview')

        if m.get('ContainerEnv') is not None:
            self.container_env = m.get('ContainerEnv')

        if m.get('CustomImageSource') is not None:
            self.custom_image_source = m.get('CustomImageSource')

        if m.get('CustomModelName') is not None:
            self.custom_model_name = m.get('CustomModelName')

        if m.get('CustomOssBucketName') is not None:
            self.custom_oss_bucket_name = m.get('CustomOssBucketName')

        if m.get('CustomOssBucketPath') is not None:
            self.custom_oss_bucket_path = m.get('CustomOssBucketPath')

        if m.get('DBInstanceClass') is not None:
            self.dbinstance_class = m.get('DBInstanceClass')

        if m.get('DefaultModelInputRange') is not None:
            self.default_model_input_range = m.get('DefaultModelInputRange')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        self.gpu_required = []
        if m.get('GpuRequired') is not None:
            for k1 in m.get('GpuRequired'):
                temp_model = main_models.DescribeAvailableModelsResponseBodyItemsGpuRequired()
                self.gpu_required.append(temp_model.from_map(k1))

        if m.get('ImageImportStatus') is not None:
            self.image_import_status = m.get('ImageImportStatus')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('InferenceEngine') is not None:
            self.inference_engine = m.get('InferenceEngine')

        if m.get('MinimumCpu') is not None:
            self.minimum_cpu = m.get('MinimumCpu')

        if m.get('MinimumMemory') is not None:
            self.minimum_memory = m.get('MinimumMemory')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelInputRanges') is not None:
            self.model_input_ranges = m.get('ModelInputRanges')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelParams') is not None:
            self.model_params = m.get('ModelParams')

        if m.get('ModelSeries') is not None:
            self.model_series = m.get('ModelSeries')

        if m.get('ModelSpec') is not None:
            self.model_spec = m.get('ModelSpec')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('OssPath') is not None:
            self.oss_path = m.get('OssPath')

        if m.get('PfsInstanceId') is not None:
            self.pfs_instance_id = m.get('PfsInstanceId')

        if m.get('PfsPath') is not None:
            self.pfs_path = m.get('PfsPath')

        if m.get('PublicWeightId') is not None:
            self.public_weight_id = m.get('PublicWeightId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RegistrationVersion') is not None:
            self.registration_version = m.get('RegistrationVersion')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SupportedGpuModels') is not None:
            self.supported_gpu_models = m.get('SupportedGpuModels')

        if m.get('TuneArch') is not None:
            self.tune_arch = m.get('TuneArch')

        return self

class DescribeAvailableModelsResponseBodyItemsGpuRequired(DaraModel):
    def __init__(
        self,
        gpu_min_count: str = None,
        gpu_model: str = None,
    ):
        # The minimum number of GPU cards.
        self.gpu_min_count = gpu_min_count
        # The GPU card type.
        self.gpu_model = gpu_model

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gpu_min_count is not None:
            result['GpuMinCount'] = self.gpu_min_count

        if self.gpu_model is not None:
            result['GpuModel'] = self.gpu_model

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GpuMinCount') is not None:
            self.gpu_min_count = m.get('GpuMinCount')

        if m.get('GpuModel') is not None:
            self.gpu_model = m.get('GpuModel')

        return self

