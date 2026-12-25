# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eiam20211201 import models as main_models
from darabonba.model import DaraModel

class UpdateCloudPermissionTemplateRequest(DaraModel):
    def __init__(
        self,
        allow_request: bool = None,
        applicable_scope: main_models.UpdateCloudPermissionTemplateRequestApplicableScope = None,
        approval_exempt_status: str = None,
        client_token: str = None,
        cloud_account_id: str = None,
        cloud_account_resources: List[main_models.UpdateCloudPermissionTemplateRequestCloudAccountResources] = None,
        cloud_permission_template_id: str = None,
        cloud_permission_template_name: str = None,
        description: str = None,
        instance_id: str = None,
        role_max_session_duration_seconds: int = None,
        sts_token_default_duration_seconds: int = None,
    ):
        # Specifies whether users are allowed to apply for the permission template.
        self.allow_request = allow_request
        # The applicable scope of the permission template, including the scope type and specified users, groups, or organizational units.
        self.applicable_scope = applicable_scope
        # Specifies whether to exempt the template from approval. Valid values: enabled and disabled. If this parameter is not specified, the original value is retained. Only templates created by administrators can be exempted from approval. Disabling this feature does not restrict the creator type. When you enable or maintain the approval exemption and replace policies, the target policies cannot contain confirmed high-risk policies.
        self.approval_exempt_status = approval_exempt_status
        # The client token that is used to ensure idempotence.
        self.client_token = client_token
        # The cloud account ID.
        # 
        # This parameter is required.
        self.cloud_account_id = cloud_account_id
        # The list of cloud account resources.
        self.cloud_account_resources = cloud_account_resources
        # The ID of the permission template.
        # 
        # This parameter is required.
        self.cloud_permission_template_id = cloud_permission_template_id
        # The name of the permission template. The name can be up to 128 characters in length.
        self.cloud_permission_template_name = cloud_permission_template_name
        # The description of the permission template. The description can be up to 128 characters in length.
        self.description = description
        # The ID of the IDaaS EIAM instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The maximum session duration of the role, in seconds. For human users, this is the upper limit for role SSO session duration and cloud role session duration. For machine users, this is the upper limit for Security Token Service (STS) role session duration. Valid values: 3600 to 43200. The value must be a multiple of 60. If this parameter is not specified, the original value is retained.
        self.role_max_session_duration_seconds = role_max_session_duration_seconds
        # The default validity period of STS tokens for machine users, in seconds. This parameter applies only to machine user templates and cannot be greater than the maximum role session duration. Valid values: 3600 to 43200. The value must be a multiple of 60. If this parameter is not specified, the original value is retained.
        self.sts_token_default_duration_seconds = sts_token_default_duration_seconds

    def validate(self):
        if self.applicable_scope:
            self.applicable_scope.validate()
        if self.cloud_account_resources:
            for v1 in self.cloud_account_resources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_request is not None:
            result['AllowRequest'] = self.allow_request

        if self.applicable_scope is not None:
            result['ApplicableScope'] = self.applicable_scope.to_map()

        if self.approval_exempt_status is not None:
            result['ApprovalExemptStatus'] = self.approval_exempt_status

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.cloud_account_id is not None:
            result['CloudAccountId'] = self.cloud_account_id

        result['CloudAccountResources'] = []
        if self.cloud_account_resources is not None:
            for k1 in self.cloud_account_resources:
                result['CloudAccountResources'].append(k1.to_map() if k1 else None)

        if self.cloud_permission_template_id is not None:
            result['CloudPermissionTemplateId'] = self.cloud_permission_template_id

        if self.cloud_permission_template_name is not None:
            result['CloudPermissionTemplateName'] = self.cloud_permission_template_name

        if self.description is not None:
            result['Description'] = self.description

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.role_max_session_duration_seconds is not None:
            result['RoleMaxSessionDurationSeconds'] = self.role_max_session_duration_seconds

        if self.sts_token_default_duration_seconds is not None:
            result['StsTokenDefaultDurationSeconds'] = self.sts_token_default_duration_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowRequest') is not None:
            self.allow_request = m.get('AllowRequest')

        if m.get('ApplicableScope') is not None:
            temp_model = main_models.UpdateCloudPermissionTemplateRequestApplicableScope()
            self.applicable_scope = temp_model.from_map(m.get('ApplicableScope'))

        if m.get('ApprovalExemptStatus') is not None:
            self.approval_exempt_status = m.get('ApprovalExemptStatus')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CloudAccountId') is not None:
            self.cloud_account_id = m.get('CloudAccountId')

        self.cloud_account_resources = []
        if m.get('CloudAccountResources') is not None:
            for k1 in m.get('CloudAccountResources'):
                temp_model = main_models.UpdateCloudPermissionTemplateRequestCloudAccountResources()
                self.cloud_account_resources.append(temp_model.from_map(k1))

        if m.get('CloudPermissionTemplateId') is not None:
            self.cloud_permission_template_id = m.get('CloudPermissionTemplateId')

        if m.get('CloudPermissionTemplateName') is not None:
            self.cloud_permission_template_name = m.get('CloudPermissionTemplateName')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RoleMaxSessionDurationSeconds') is not None:
            self.role_max_session_duration_seconds = m.get('RoleMaxSessionDurationSeconds')

        if m.get('StsTokenDefaultDurationSeconds') is not None:
            self.sts_token_default_duration_seconds = m.get('StsTokenDefaultDurationSeconds')

        return self

class UpdateCloudPermissionTemplateRequestCloudAccountResources(DaraModel):
    def __init__(
        self,
        cloud_account_resource_id: str = None,
    ):
        # The ID of the cloud account resource.
        self.cloud_account_resource_id = cloud_account_resource_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_account_resource_id is not None:
            result['CloudAccountResourceId'] = self.cloud_account_resource_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudAccountResourceId') is not None:
            self.cloud_account_resource_id = m.get('CloudAccountResourceId')

        return self

class UpdateCloudPermissionTemplateRequestApplicableScope(DaraModel):
    def __init__(
        self,
        group_ids: List[str] = None,
        organizational_unit_ids: List[str] = None,
        scope_type: str = None,
        user_ids: List[str] = None,
    ):
        # The list of group IDs.
        self.group_ids = group_ids
        # The list of organizational unit IDs.
        self.organizational_unit_ids = organizational_unit_ids
        # The type of the application scope. Valid values: global and custom.
        self.scope_type = scope_type
        # The list of user IDs.
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_ids is not None:
            result['GroupIds'] = self.group_ids

        if self.organizational_unit_ids is not None:
            result['OrganizationalUnitIds'] = self.organizational_unit_ids

        if self.scope_type is not None:
            result['ScopeType'] = self.scope_type

        if self.user_ids is not None:
            result['UserIds'] = self.user_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupIds') is not None:
            self.group_ids = m.get('GroupIds')

        if m.get('OrganizationalUnitIds') is not None:
            self.organizational_unit_ids = m.get('OrganizationalUnitIds')

        if m.get('ScopeType') is not None:
            self.scope_type = m.get('ScopeType')

        if m.get('UserIds') is not None:
            self.user_ids = m.get('UserIds')

        return self

