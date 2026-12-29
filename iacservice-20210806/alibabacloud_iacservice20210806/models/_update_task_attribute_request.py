# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_iacservice20210806 import models as main_models
from darabonba.model import DaraModel

class UpdateTaskAttributeRequest(DaraModel):
    def __init__(
        self,
        auto_apply: bool = None,
        auto_destroy: bool = None,
        client_token: str = None,
        description: str = None,
        engine_type: str = None,
        group_info: main_models.UpdateTaskAttributeRequestGroupInfo = None,
        init_module_state: bool = None,
        module_version: str = None,
        name: str = None,
        protection_strategy: List[str] = None,
        ram_role: str = None,
        skip_property_validation: bool = None,
        skip_region_validation: bool = None,
        tags: List[main_models.UpdateTaskAttributeRequestTags] = None,
        terraform_provider_version: str = None,
        terraform_version: str = None,
        trigger_strategy: str = None,
    ):
        # Specifies whether to automatically execute the task. Default value: false.
        # - true: Automatically executes the task (terraform apply) after the preview (terraform plan) is completed, without requiring manual confirmation.
        # - false: Requires manual confirmation to start the execution (terraform apply) after the preview (terraform plan) is completed.
        self.auto_apply = auto_apply
        # Specifies whether to automatically destroy resources after creation. Default value: false.
        # - true: Automatically executes the destroy operation (terraform destroy) after the execution (terraform apply) is completed, without requiring manual confirmation.
        # - false: Performs no operation after the execution (terraform apply) is completed.
        self.auto_destroy = auto_destroy
        # The idempotency token. Format: [0-9a-zA-Z-]{1,64}. A UUID is recommended.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The description.
        self.description = description
        # The task execution engine. If this parameter is omitted, the original value is retained. The engine cannot be switched after the task is created.
        self.engine_type = engine_type
        # The project group information.
        self.group_info = group_info
        # Specifies whether to use a state file. Default value: false. This parameter applies when the template is sourced from resource export. Only one task can use the state file.
        self.init_module_state = init_module_state
        # The template version.
        self.module_version = module_version
        # The task name. The name must meet the following requirements:
        # 
        # - The name must be 2 to 128 characters in length.
        # - The name can contain uppercase and lowercase letters, digits, Chinese characters, hyphens (-), underscores (_), and periods (.). It cannot start or end with a hyphen, underscore, or period.
        # - The name must be unique among the tasks within the current account.
        self.name = name
        # The list of resource protection policies.
        self.protection_strategy = protection_strategy
        # The Resource Access Management (RAM) role. The system assumes this role to execute the template when a new job is triggered. This parameter is required when the job trigger method is not manual.
        self.ram_role = ram_role
        # Specifies whether to skip enumeration value validation. Default value: false.
        self.skip_property_validation = skip_property_validation
        # Specifies whether to skip region validation. A value of true indicates that region validation is skipped. A value of false indicates that region validation is not skipped.
        self.skip_region_validation = skip_region_validation
        # The list of tags for the task.
        self.tags = tags
        # The Terraform provider version. You can call the **ListTerraformProviderVersions** operation to query the list of supported versions.
        self.terraform_provider_version = terraform_provider_version
        # The Terraform version. You can call the **ListAvailableTerraformVersions** operation to query the list of supported versions. Default value: 1.5.7.
        self.terraform_version = terraform_version
        # The job trigger method. Valid values:
        # 
        # - Manual: Manual trigger. This is the default value.
        # - NewVersion: Triggered when a new version of the template is published.
        # - ParameterSetUpdated: Triggered when the parameter content of the parameter set or the association of the parameter set changes.
        # - Auto: Automatically triggered when a property of the node itself changes, such as creating a node, executing a version, or changing the job trigger policy to Auto.
        # 
        # The **ramRole** parameter is required when the trigger method is not manual.
        self.trigger_strategy = trigger_strategy

    def validate(self):
        if self.group_info:
            self.group_info.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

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

        if self.module_version is not None:
            result['moduleVersion'] = self.module_version

        if self.name is not None:
            result['name'] = self.name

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
            temp_model = main_models.UpdateTaskAttributeRequestGroupInfo()
            self.group_info = temp_model.from_map(m.get('groupInfo'))

        if m.get('initModuleState') is not None:
            self.init_module_state = m.get('initModuleState')

        if m.get('moduleVersion') is not None:
            self.module_version = m.get('moduleVersion')

        if m.get('name') is not None:
            self.name = m.get('name')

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
                temp_model = main_models.UpdateTaskAttributeRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('terraformProviderVersion') is not None:
            self.terraform_provider_version = m.get('terraformProviderVersion')

        if m.get('terraformVersion') is not None:
            self.terraform_version = m.get('terraformVersion')

        if m.get('triggerStrategy') is not None:
            self.trigger_strategy = m.get('triggerStrategy')

        return self

class UpdateTaskAttributeRequestTags(DaraModel):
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

class UpdateTaskAttributeRequestGroupInfo(DaraModel):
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

