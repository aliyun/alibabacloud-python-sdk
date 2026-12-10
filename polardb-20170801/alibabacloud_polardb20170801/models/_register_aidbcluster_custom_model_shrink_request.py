# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RegisterAIDBClusterCustomModelShrinkRequest(DaraModel):
    def __init__(
        self,
        base_model: str = None,
        container_env_shrink: str = None,
        custom_oss_bucket_name: str = None,
        custom_oss_bucket_path: str = None,
        dbinstance_class: str = None,
        direct_command: str = None,
        display_model_name: str = None,
        image_name: str = None,
        inference_engine: str = None,
        model_name: str = None,
        model_params_shrink: str = None,
        pfs_instance_id: str = None,
        pfs_path: str = None,
        public_weight_id: str = None,
        region_id: str = None,
        registry_password: str = None,
        registry_username: str = None,
        source: str = None,
    ):
        # The foundation model. Required for new registrations. If omitted during an update, the original value is retained.
        self.base_model = base_model
        # The container startup environment variables. Variable names cannot be empty or contain whitespace. Variable values can be empty strings.
        self.container_env_shrink = container_env_shrink
        # The name of the OSS bucket. Required only when Source is set to oss.
        self.custom_oss_bucket_name = custom_oss_bucket_name
        # The model path in the OSS bucket. Required only when Source is set to oss. The path must start with a forward slash (/).
        self.custom_oss_bucket_path = custom_oss_bucket_path
        # The GPU instance type used for model deployment. Required when configuring deployment parameters.
        self.dbinstance_class = dbinstance_class
        # The direct startup command for the model container.
        self.direct_command = direct_command
        # The display name in the candidate list and the initial name for client invocation.
        self.display_model_name = display_model_name
        # The full reference of the customer-owned inference image, in the format of registry/repository:tag.
        self.image_name = image_name
        # The inference engine. Required when configuring deployment parameters. Valid values: vllm and sglang.
        self.inference_engine = inference_engine
        # The custom model registration key and model directory name.
        # 
        # This parameter is required.
        self.model_name = model_name
        # The model startup parameters. Parameter keys must start with --.
        self.model_params_shrink = model_params_shrink
        # The ID of the AI cache instance for the PFS source.
        self.pfs_instance_id = pfs_instance_id
        # The absolute weight directory for the PFS source.
        self.pfs_path = pfs_path
        # The exact model name in the public weight directory.
        self.public_weight_id = public_weight_id
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The password or temporary token for the customer image repository. Required when ImageName is specified. Can be omitted for anonymous images, but must be provided in pairs with the username.
        self.registry_password = registry_password
        # The username for the customer image repository. Required when ImageName is specified. Can be omitted for anonymous images, but must be provided in pairs with the password.
        self.registry_username = registry_username
        # The source of the model weights. Valid values: oss, pfs, and public. If omitted, the default value is oss.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.base_model is not None:
            result['BaseModel'] = self.base_model

        if self.container_env_shrink is not None:
            result['ContainerEnv'] = self.container_env_shrink

        if self.custom_oss_bucket_name is not None:
            result['CustomOssBucketName'] = self.custom_oss_bucket_name

        if self.custom_oss_bucket_path is not None:
            result['CustomOssBucketPath'] = self.custom_oss_bucket_path

        if self.dbinstance_class is not None:
            result['DBInstanceClass'] = self.dbinstance_class

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.inference_engine is not None:
            result['InferenceEngine'] = self.inference_engine

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_params_shrink is not None:
            result['ModelParams'] = self.model_params_shrink

        if self.pfs_instance_id is not None:
            result['PfsInstanceId'] = self.pfs_instance_id

        if self.pfs_path is not None:
            result['PfsPath'] = self.pfs_path

        if self.public_weight_id is not None:
            result['PublicWeightId'] = self.public_weight_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.registry_password is not None:
            result['RegistryPassword'] = self.registry_password

        if self.registry_username is not None:
            result['RegistryUsername'] = self.registry_username

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BaseModel') is not None:
            self.base_model = m.get('BaseModel')

        if m.get('ContainerEnv') is not None:
            self.container_env_shrink = m.get('ContainerEnv')

        if m.get('CustomOssBucketName') is not None:
            self.custom_oss_bucket_name = m.get('CustomOssBucketName')

        if m.get('CustomOssBucketPath') is not None:
            self.custom_oss_bucket_path = m.get('CustomOssBucketPath')

        if m.get('DBInstanceClass') is not None:
            self.dbinstance_class = m.get('DBInstanceClass')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('InferenceEngine') is not None:
            self.inference_engine = m.get('InferenceEngine')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelParams') is not None:
            self.model_params_shrink = m.get('ModelParams')

        if m.get('PfsInstanceId') is not None:
            self.pfs_instance_id = m.get('PfsInstanceId')

        if m.get('PfsPath') is not None:
            self.pfs_path = m.get('PfsPath')

        if m.get('PublicWeightId') is not None:
            self.public_weight_id = m.get('PublicWeightId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RegistryPassword') is not None:
            self.registry_password = m.get('RegistryPassword')

        if m.get('RegistryUsername') is not None:
            self.registry_username = m.get('RegistryUsername')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

