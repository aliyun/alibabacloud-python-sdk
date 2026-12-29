# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_iacservice20210806 import models as main_models
from darabonba.model import DaraModel

class CreateTaskRequest(DaraModel):
    def __init__(
        self,
        auto_apply: bool = None,
        auto_destroy: bool = None,
        client_token: str = None,
        description: str = None,
        engine_type: str = None,
        group_info: main_models.CreateTaskRequestGroupInfo = None,
        init_module_state: bool = None,
        module_id: str = None,
        module_version: str = None,
        name: str = None,
        parameter_set_ids: List[str] = None,
        protection_strategy: List[str] = None,
        ram_role: str = None,
        skip_property_validation: bool = None,
        skip_region_validation: bool = None,
        tags: List[main_models.CreateTaskRequestTags] = None,
        task_backend: main_models.CreateTaskRequestTaskBackend = None,
        terraform_provider_version: str = None,
        terraform_version: str = None,
        trigger_strategy: str = None,
    ):
        # Specifies whether to automatically execute the task. Default value: false.
        # - true: Automatically executes the task (terraform apply) after the preview (terraform plan) is completed, without requiring manual confirmation.
        # - false: Requires manual confirmation to start the execution (terraform apply) after the preview (terraform plan) is completed.
        self.auto_apply = auto_apply
        # Specifies whether to delete the resources after creation. Default value: false.
        # - true: Automatically executes the destroy operation (terraform destroy) after the execution (terraform apply) is completed, without requiring manual confirmation.
        # - false: Performs no operation after the execution (terraform apply) is completed.
        self.auto_destroy = auto_destroy
        # The idempotency token. Format: [0-9a-zA-Z-]{1,64}. Use a UUID.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The description of the task.
        self.description = description
        # The task execution engine. Valid values: Terraform and OpenTofu. Default value: Terraform.
        self.engine_type = engine_type
        # The project group information.
        self.group_info = group_info
        # Specifies whether to use a state file. Default value: false. This parameter applies to templates sourced from resource exports. Only one task can use the state file.
        self.init_module_state = init_module_state
        # The template ID.
        # 
        # This parameter is required.
        self.module_id = module_id
        # The template version.
        # 
        # This parameter is required.
        self.module_version = module_version
        # The task name. The name must meet the following requirements:
        # 
        # - The name must be 2 to 128 characters in length.
        # - The name can contain letters, digits, Chinese characters, hyphens (-), underscores (_), and periods (.). It cannot start or end with a hyphen, underscore, or period.
        # - The name must be unique among the task resources within the current account.
        # 
        # This parameter is required.
        self.name = name
        # The associated parameter sets.
        self.parameter_set_ids = parameter_set_ids
        # The list of resource protection policies.
        self.protection_strategy = protection_strategy
        # The RAM role. The system assumes this role to execute the template when a new job is triggered. This parameter is required when the job trigger method is not manual.
        self.ram_role = ram_role
        # Specifies whether to skip enum value validation. Default value: false.
        self.skip_property_validation = skip_property_validation
        # Specifies whether to skip region validation. Valid values:
        # - true: Skips the validation.
        # - false: Does not skip the validation.
        self.skip_region_validation = skip_region_validation
        # The list of tags for the task.
        self.tags = tags
        # The task backend configuration. After this parameter is configured, the runtime log information is saved to the specified Object Storage Service (OSS) bucket.
        self.task_backend = task_backend
        # The Terraform provider version. You can call the **ListTerraformProviderVersions** operation to query the supported versions.
        self.terraform_provider_version = terraform_provider_version
        # The Terraform version. You can call the **ListAvailableTerraformVersions** operation to query the supported versions. Default value: 1.5.7.
        self.terraform_version = terraform_version
        # The job trigger method. Valid values:
        # - Manual: Manual trigger. This is the default value.
        # - NewVersion: Triggered when a new version of the template is published.
        # - ParameterSetUpdated: Triggered when the parameter content of the parameter set or the association relationship of the parameter set changes.
        # - Auto: Automatically triggered when a property of the task itself changes, such as task creation, execution version, or job trigger policy (when changed from other values to Auto).
        # 
        # The **ramRole** parameter is required when the trigger method is not Manual.
        self.trigger_strategy = trigger_strategy

    def validate(self):
        if self.group_info:
            self.group_info.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.task_backend:
            self.task_backend.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_apply is not None:
            result['autoApply'] = self.auto_apply

        if self.auto_destroy is not None:
            result['autoDestroy'] = self.auto_destroy

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.description is not None:
            result['description'] = self.description

        if self.engine_type is not None:
            result['engineType'] = self.engine_type

        if self.group_info is not None:
            result['groupInfo'] = self.group_info.to_map()

        if self.init_module_state is not None:
            result['initModuleState'] = self.init_module_state

        if self.module_id is not None:
            result['moduleId'] = self.module_id

        if self.module_version is not None:
            result['moduleVersion'] = self.module_version

        if self.name is not None:
            result['name'] = self.name

        if self.parameter_set_ids is not None:
            result['parameterSetIds'] = self.parameter_set_ids

        if self.protection_strategy is not None:
            result['protectionStrategy'] = self.protection_strategy

        if self.ram_role is not None:
            result['ramRole'] = self.ram_role

        if self.skip_property_validation is not None:
            result['skipPropertyValidation'] = self.skip_property_validation

        if self.skip_region_validation is not None:
            result['skipRegionValidation'] = self.skip_region_validation

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.task_backend is not None:
            result['taskBackend'] = self.task_backend.to_map()

        if self.terraform_provider_version is not None:
            result['terraformProviderVersion'] = self.terraform_provider_version

        if self.terraform_version is not None:
            result['terraformVersion'] = self.terraform_version

        if self.trigger_strategy is not None:
            result['triggerStrategy'] = self.trigger_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('autoApply') is not None:
            self.auto_apply = m.get('autoApply')

        if m.get('autoDestroy') is not None:
            self.auto_destroy = m.get('autoDestroy')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('engineType') is not None:
            self.engine_type = m.get('engineType')

        if m.get('groupInfo') is not None:
            temp_model = main_models.CreateTaskRequestGroupInfo()
            self.group_info = temp_model.from_map(m.get('groupInfo'))

        if m.get('initModuleState') is not None:
            self.init_module_state = m.get('initModuleState')

        if m.get('moduleId') is not None:
            self.module_id = m.get('moduleId')

        if m.get('moduleVersion') is not None:
            self.module_version = m.get('moduleVersion')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('parameterSetIds') is not None:
            self.parameter_set_ids = m.get('parameterSetIds')

        if m.get('protectionStrategy') is not None:
            self.protection_strategy = m.get('protectionStrategy')

        if m.get('ramRole') is not None:
            self.ram_role = m.get('ramRole')

        if m.get('skipPropertyValidation') is not None:
            self.skip_property_validation = m.get('skipPropertyValidation')

        if m.get('skipRegionValidation') is not None:
            self.skip_region_validation = m.get('skipRegionValidation')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.CreateTaskRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('taskBackend') is not None:
            temp_model = main_models.CreateTaskRequestTaskBackend()
            self.task_backend = temp_model.from_map(m.get('taskBackend'))

        if m.get('terraformProviderVersion') is not None:
            self.terraform_provider_version = m.get('terraformProviderVersion')

        if m.get('terraformVersion') is not None:
            self.terraform_version = m.get('terraformVersion')

        if m.get('triggerStrategy') is not None:
            self.trigger_strategy = m.get('triggerStrategy')

        return self

class CreateTaskRequestTaskBackend(DaraModel):
    def __init__(
        self,
        bucket_endpoint: str = None,
        bucket_name: str = None,
        object_path: str = None,
    ):
        # The endpoint information.
        self.bucket_endpoint = bucket_endpoint
        # The bucket name.
        self.bucket_name = bucket_name
        # The object path.
        self.object_path = object_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_endpoint is not None:
            result['bucketEndpoint'] = self.bucket_endpoint

        if self.bucket_name is not None:
            result['bucketName'] = self.bucket_name

        if self.object_path is not None:
            result['objectPath'] = self.object_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bucketEndpoint') is not None:
            self.bucket_endpoint = m.get('bucketEndpoint')

        if m.get('bucketName') is not None:
            self.bucket_name = m.get('bucketName')

        if m.get('objectPath') is not None:
            self.object_path = m.get('objectPath')

        return self

class CreateTaskRequestTags(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The tag key of the task.
        self.tag_key = tag_key
        # The tag value of the task.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['tagKey'] = self.tag_key

        if self.tag_value is not None:
            result['tagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')

        if m.get('tagValue') is not None:
            self.tag_value = m.get('tagValue')

        return self

class CreateTaskRequestGroupInfo(DaraModel):
    def __init__(
        self,
        group_id: str = None,
        project_id: str = None,
    ):
        # The group ID.
        self.group_id = group_id
        # The project ID.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['groupId'] = self.group_id

        if self.project_id is not None:
            result['projectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('groupId') is not None:
            self.group_id = m.get('groupId')

        if m.get('projectId') is not None:
            self.project_id = m.get('projectId')

        return self

