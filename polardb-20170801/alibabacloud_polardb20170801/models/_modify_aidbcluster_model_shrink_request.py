# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyAIDBClusterModelShrinkRequest(DaraModel):
    def __init__(
        self,
        custom_oss_bucket_name: str = None,
        custom_oss_bucket_path: str = None,
        dbcluster_id: str = None,
        direct_command: str = None,
        display_model_name: str = None,
        dry_run: bool = None,
        environment_variables_shrink: str = None,
        expected_registration_version: str = None,
        model_name: str = None,
        region_id: str = None,
        registry_password: str = None,
        registry_username: str = None,
        remove_environment_variables_shrink: str = None,
        reset_instance_override: bool = None,
        restart_mode: str = None,
        scope: str = None,
        user_image: str = None,
        worker_batch_size: int = None,
    ):
        # The name of the OSS bucket for unregistered models. This parameter must be submitted together with the bucket path.
        self.custom_oss_bucket_name = custom_oss_bucket_name
        # The path in the OSS bucket for unregistered models. This parameter must be submitted together with the bucket name.
        self.custom_oss_bucket_path = custom_oss_bucket_path
        # The PolarDB AI 3.0 logical instance ID. Usage notes: This operation is supported only for clusters with RayCluster-pod-based workers. MaaS clusters in the Bailian resource pool do not support this operation. Call the DescribeAIDBClusterAttribute operation to verify cluster compatibility.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The complete startup command, which replaces the current command.
        self.direct_command = direct_command
        # The new display name. If you do not specify this parameter, the existing display name is retained.
        self.display_model_name = display_model_name
        # Specifies whether to only preview the changes.
        self.dry_run = dry_run
        # The environment variables to set incrementally. An empty string indicates that the value is set to null.
        self.environment_variables_shrink = environment_variables_shrink
        # The registration version token required for model-level changes.
        self.expected_registration_version = expected_registration_version
        # The target model name. Select a value from the ModelName parameter returned by the DescribeAvailableModels operation.
        self.model_name = model_name
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The password or temporary token for the custom image registry. The value is not returned in the response.
        self.registry_password = registry_password
        # The username for the custom image registry. This parameter must be submitted together with the password.
        self.registry_username = registry_username
        # The names of the environment variables to explicitly remove.
        self.remove_environment_variables_shrink = remove_environment_variables_shrink
        # Clears the instance overrides and reverts to the model configuration.
        self.reset_instance_override = reset_instance_override
        # The worker restart mode. Valid values: inPlace and recreate.
        self.restart_mode = restart_mode
        # The configuration scope. Valid values: model and instance. Default value: instance.
        self.scope = scope
        # The full reference of the custom source image. This parameter is available only for dedicated deployments.
        self.user_image = user_image
        # The maximum number of workers restarted per batch in a single MSD. Valid values: 1 to 30. This parameter takes effect only when RestartMode is set to inPlace.
        self.worker_batch_size = worker_batch_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_oss_bucket_name is not None:
            result['CustomOssBucketName'] = self.custom_oss_bucket_name

        if self.custom_oss_bucket_path is not None:
            result['CustomOssBucketPath'] = self.custom_oss_bucket_path

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.environment_variables_shrink is not None:
            result['EnvironmentVariables'] = self.environment_variables_shrink

        if self.expected_registration_version is not None:
            result['ExpectedRegistrationVersion'] = self.expected_registration_version

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.registry_password is not None:
            result['RegistryPassword'] = self.registry_password

        if self.registry_username is not None:
            result['RegistryUsername'] = self.registry_username

        if self.remove_environment_variables_shrink is not None:
            result['RemoveEnvironmentVariables'] = self.remove_environment_variables_shrink

        if self.reset_instance_override is not None:
            result['ResetInstanceOverride'] = self.reset_instance_override

        if self.restart_mode is not None:
            result['RestartMode'] = self.restart_mode

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.user_image is not None:
            result['UserImage'] = self.user_image

        if self.worker_batch_size is not None:
            result['WorkerBatchSize'] = self.worker_batch_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomOssBucketName') is not None:
            self.custom_oss_bucket_name = m.get('CustomOssBucketName')

        if m.get('CustomOssBucketPath') is not None:
            self.custom_oss_bucket_path = m.get('CustomOssBucketPath')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EnvironmentVariables') is not None:
            self.environment_variables_shrink = m.get('EnvironmentVariables')

        if m.get('ExpectedRegistrationVersion') is not None:
            self.expected_registration_version = m.get('ExpectedRegistrationVersion')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RegistryPassword') is not None:
            self.registry_password = m.get('RegistryPassword')

        if m.get('RegistryUsername') is not None:
            self.registry_username = m.get('RegistryUsername')

        if m.get('RemoveEnvironmentVariables') is not None:
            self.remove_environment_variables_shrink = m.get('RemoveEnvironmentVariables')

        if m.get('ResetInstanceOverride') is not None:
            self.reset_instance_override = m.get('ResetInstanceOverride')

        if m.get('RestartMode') is not None:
            self.restart_mode = m.get('RestartMode')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('UserImage') is not None:
            self.user_image = m.get('UserImage')

        if m.get('WorkerBatchSize') is not None:
            self.worker_batch_size = m.get('WorkerBatchSize')

        return self

