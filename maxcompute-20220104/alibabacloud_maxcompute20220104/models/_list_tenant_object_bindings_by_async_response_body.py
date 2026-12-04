# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListTenantObjectBindingsByAsyncResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListTenantObjectBindingsByAsyncResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The binding query results and pagination information.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code.
        self.http_code = http_code
        # The request ID, which can be used to locate server-side call logs.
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
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListTenantObjectBindingsByAsyncResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListTenantObjectBindingsByAsyncResponseBodyData(DaraModel):
    def __init__(
        self,
        marker: str = None,
        max_item: int = None,
        values: List[main_models.ListTenantObjectBindingsByAsyncResponseBodyDataValues] = None,
    ):
        # The pagination cursor for the next page. This field is empty when no subsequent records exist.
        self.marker = marker
        # The actual number of bindings returned on the current page.
        self.max_item = max_item
        # The list of bindings on the current page.
        self.values = values

    def validate(self):
        if self.values:
            for v1 in self.values:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.marker is not None:
            result['marker'] = self.marker

        if self.max_item is not None:
            result['maxItem'] = self.max_item

        result['values'] = []
        if self.values is not None:
            for k1 in self.values:
                result['values'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('marker') is not None:
            self.marker = m.get('marker')

        if m.get('maxItem') is not None:
            self.max_item = m.get('maxItem')

        self.values = []
        if m.get('values') is not None:
            for k1 in m.get('values'):
                temp_model = main_models.ListTenantObjectBindingsByAsyncResponseBodyDataValues()
                self.values.append(temp_model.from_map(k1))

        return self

class ListTenantObjectBindingsByAsyncResponseBodyDataValues(DaraModel):
    def __init__(
        self,
        name: str = None,
        project: str = None,
        security_properties: main_models.ListTenantObjectBindingsByAsyncResponseBodyDataValuesSecurityProperties = None,
        status: str = None,
        type: str = None,
    ):
        # The name of the tenant resource bound to the project.
        self.name = name
        # The name of the MaxCompute project bound to the resource.
        self.project = project
        # The security configurations of the bound project. This field may be returned when querying projects bound to a resource.
        self.security_properties = security_properties
        # The current status of the bound project. A value of AVAILABLE indicates that the project is available.
        self.status = status
        # The type of the returned object. The specific meaning depends on the query dimension. When projects are queried by resource, the project type is returned.
        self.type = type

    def validate(self):
        if self.security_properties:
            self.security_properties.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['name'] = self.name

        if self.project is not None:
            result['project'] = self.project

        if self.security_properties is not None:
            result['securityProperties'] = self.security_properties.to_map()

        if self.status is not None:
            result['status'] = self.status

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('securityProperties') is not None:
            temp_model = main_models.ListTenantObjectBindingsByAsyncResponseBodyDataValuesSecurityProperties()
            self.security_properties = temp_model.from_map(m.get('securityProperties'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListTenantObjectBindingsByAsyncResponseBodyDataValuesSecurityProperties(DaraModel):
    def __init__(
        self,
        enable_download_privilege: bool = None,
        enable_ramresource_access_control: bool = None,
        enable_tenant_resource_access_control: bool = None,
        label_security: bool = None,
        object_creator_has_access_permission: bool = None,
        object_creator_has_grant_permission: bool = None,
        project_protection: main_models.ListTenantObjectBindingsByAsyncResponseBodyDataValuesSecurityPropertiesProjectProtection = None,
        using_acl: bool = None,
        using_policy: bool = None,
    ):
        # Indicates whether download permission control is enabled.
        self.enable_download_privilege = enable_download_privilege
        # Indicates whether RAM resource-level access control is enabled.
        self.enable_ramresource_access_control = enable_ramresource_access_control
        # Indicates whether tenant resource access control is enabled.
        self.enable_tenant_resource_access_control = enable_tenant_resource_access_control
        # Indicates whether label-based access control is enabled.
        self.label_security = label_security
        # Indicates whether the object creator has access permissions for the objects they create.
        self.object_creator_has_access_permission = object_creator_has_access_permission
        # Indicates whether the object creator has grant permissions for the objects they create.
        self.object_creator_has_grant_permission = object_creator_has_grant_permission
        # The project protection configurations and exception policies.
        self.project_protection = project_protection
        # Indicates whether ACL authorization is enabled. A value of true indicates that it is enabled, and a value of false indicates that it is disabled.
        self.using_acl = using_acl
        # Indicates whether policy authorization is enabled. A value of true indicates that it is enabled, and a value of false indicates that it is disabled.
        self.using_policy = using_policy

    def validate(self):
        if self.project_protection:
            self.project_protection.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_download_privilege is not None:
            result['enableDownloadPrivilege'] = self.enable_download_privilege

        if self.enable_ramresource_access_control is not None:
            result['enableRAMResourceAccessControl'] = self.enable_ramresource_access_control

        if self.enable_tenant_resource_access_control is not None:
            result['enableTenantResourceAccessControl'] = self.enable_tenant_resource_access_control

        if self.label_security is not None:
            result['labelSecurity'] = self.label_security

        if self.object_creator_has_access_permission is not None:
            result['objectCreatorHasAccessPermission'] = self.object_creator_has_access_permission

        if self.object_creator_has_grant_permission is not None:
            result['objectCreatorHasGrantPermission'] = self.object_creator_has_grant_permission

        if self.project_protection is not None:
            result['projectProtection'] = self.project_protection.to_map()

        if self.using_acl is not None:
            result['usingAcl'] = self.using_acl

        if self.using_policy is not None:
            result['usingPolicy'] = self.using_policy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enableDownloadPrivilege') is not None:
            self.enable_download_privilege = m.get('enableDownloadPrivilege')

        if m.get('enableRAMResourceAccessControl') is not None:
            self.enable_ramresource_access_control = m.get('enableRAMResourceAccessControl')

        if m.get('enableTenantResourceAccessControl') is not None:
            self.enable_tenant_resource_access_control = m.get('enableTenantResourceAccessControl')

        if m.get('labelSecurity') is not None:
            self.label_security = m.get('labelSecurity')

        if m.get('objectCreatorHasAccessPermission') is not None:
            self.object_creator_has_access_permission = m.get('objectCreatorHasAccessPermission')

        if m.get('objectCreatorHasGrantPermission') is not None:
            self.object_creator_has_grant_permission = m.get('objectCreatorHasGrantPermission')

        if m.get('projectProtection') is not None:
            temp_model = main_models.ListTenantObjectBindingsByAsyncResponseBodyDataValuesSecurityPropertiesProjectProtection()
            self.project_protection = temp_model.from_map(m.get('projectProtection'))

        if m.get('usingAcl') is not None:
            self.using_acl = m.get('usingAcl')

        if m.get('usingPolicy') is not None:
            self.using_policy = m.get('usingPolicy')

        return self

class ListTenantObjectBindingsByAsyncResponseBodyDataValuesSecurityPropertiesProjectProtection(DaraModel):
    def __init__(
        self,
        exception_policy: str = None,
        protected: bool = None,
    ):
        # The exception policy for project protection, represented as a JSON string.
        self.exception_policy = exception_policy
        # Indicates whether project protection is enabled.
        self.protected = protected

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.exception_policy is not None:
            result['exceptionPolicy'] = self.exception_policy

        if self.protected is not None:
            result['protected'] = self.protected

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('exceptionPolicy') is not None:
            self.exception_policy = m.get('exceptionPolicy')

        if m.get('protected') is not None:
            self.protected = m.get('protected')

        return self

