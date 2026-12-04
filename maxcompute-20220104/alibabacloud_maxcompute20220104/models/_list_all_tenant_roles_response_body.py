# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListAllTenantRolesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAllTenantRolesResponseBodyData = None,
        request_id: str = None,
    ):
        # The list of tenant roles.
        self.data = data
        # The unique identifier of the API request. Provide this identifier when you troubleshoot API call issues.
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

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListAllTenantRolesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListAllTenantRolesResponseBodyData(DaraModel):
    def __init__(
        self,
        roles: List[main_models.ListAllTenantRolesResponseBodyDataRoles] = None,
    ):
        # The existing roles in the tenant.
        self.roles = roles

    def validate(self):
        if self.roles:
            for v1 in self.roles:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['roles'] = []
        if self.roles is not None:
            for k1 in self.roles:
                result['roles'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.roles = []
        if m.get('roles') is not None:
            for k1 in m.get('roles'):
                temp_model = main_models.ListAllTenantRolesResponseBodyDataRoles()
                self.roles.append(temp_model.from_map(k1))

        return self

class ListAllTenantRolesResponseBodyDataRoles(DaraModel):
    def __init__(
        self,
        acl: main_models.ListAllTenantRolesResponseBodyDataRolesAcl = None,
        name: str = None,
        policy: str = None,
        type: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.acl = acl
        # The name of the tenant role. You can query role names by calling ListAllTenantRoles.
        self.name = name
        # **[Deprecated]** Do not rely on this field. Query policies by calling GetTenantRolePolicy.
        self.policy = policy
        # The role type. A value of admin indicates an administrator role, and a value of resource indicates a resource role.
        self.type = type

    def validate(self):
        if self.acl:
            self.acl.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acl is not None:
            result['acl'] = self.acl.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.policy is not None:
            result['policy'] = self.policy

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('acl') is not None:
            temp_model = main_models.ListAllTenantRolesResponseBodyDataRolesAcl()
            self.acl = temp_model.from_map(m.get('acl'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('policy') is not None:
            self.policy = m.get('policy')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class ListAllTenantRolesResponseBodyDataRolesAcl(DaraModel):
    def __init__(
        self,
        function: List[main_models.ListAllTenantRolesResponseBodyDataRolesAclFunction] = None,
        instance: List[main_models.ListAllTenantRolesResponseBodyDataRolesAclInstance] = None,
        package: List[main_models.ListAllTenantRolesResponseBodyDataRolesAclPackage] = None,
        project: List[main_models.ListAllTenantRolesResponseBodyDataRolesAclProject] = None,
        resource: List[main_models.ListAllTenantRolesResponseBodyDataRolesAclResource] = None,
        table: List[main_models.ListAllTenantRolesResponseBodyDataRolesAclTable] = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.function = function
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.instance = instance
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.package = package
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.project = project
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.resource = resource
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.table = table

    def validate(self):
        if self.function:
            for v1 in self.function:
                 if v1:
                    v1.validate()
        if self.instance:
            for v1 in self.instance:
                 if v1:
                    v1.validate()
        if self.package:
            for v1 in self.package:
                 if v1:
                    v1.validate()
        if self.project:
            for v1 in self.project:
                 if v1:
                    v1.validate()
        if self.resource:
            for v1 in self.resource:
                 if v1:
                    v1.validate()
        if self.table:
            for v1 in self.table:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['function'] = []
        if self.function is not None:
            for k1 in self.function:
                result['function'].append(k1.to_map() if k1 else None)

        result['instance'] = []
        if self.instance is not None:
            for k1 in self.instance:
                result['instance'].append(k1.to_map() if k1 else None)

        result['package'] = []
        if self.package is not None:
            for k1 in self.package:
                result['package'].append(k1.to_map() if k1 else None)

        result['project'] = []
        if self.project is not None:
            for k1 in self.project:
                result['project'].append(k1.to_map() if k1 else None)

        result['resource'] = []
        if self.resource is not None:
            for k1 in self.resource:
                result['resource'].append(k1.to_map() if k1 else None)

        result['table'] = []
        if self.table is not None:
            for k1 in self.table:
                result['table'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.function = []
        if m.get('function') is not None:
            for k1 in m.get('function'):
                temp_model = main_models.ListAllTenantRolesResponseBodyDataRolesAclFunction()
                self.function.append(temp_model.from_map(k1))

        self.instance = []
        if m.get('instance') is not None:
            for k1 in m.get('instance'):
                temp_model = main_models.ListAllTenantRolesResponseBodyDataRolesAclInstance()
                self.instance.append(temp_model.from_map(k1))

        self.package = []
        if m.get('package') is not None:
            for k1 in m.get('package'):
                temp_model = main_models.ListAllTenantRolesResponseBodyDataRolesAclPackage()
                self.package.append(temp_model.from_map(k1))

        self.project = []
        if m.get('project') is not None:
            for k1 in m.get('project'):
                temp_model = main_models.ListAllTenantRolesResponseBodyDataRolesAclProject()
                self.project.append(temp_model.from_map(k1))

        self.resource = []
        if m.get('resource') is not None:
            for k1 in m.get('resource'):
                temp_model = main_models.ListAllTenantRolesResponseBodyDataRolesAclResource()
                self.resource.append(temp_model.from_map(k1))

        self.table = []
        if m.get('table') is not None:
            for k1 in m.get('table'):
                temp_model = main_models.ListAllTenantRolesResponseBodyDataRolesAclTable()
                self.table.append(temp_model.from_map(k1))

        return self

class ListAllTenantRolesResponseBodyDataRolesAclTable(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        name: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.actions = actions
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['actions'] = self.actions

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actions') is not None:
            self.actions = m.get('actions')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class ListAllTenantRolesResponseBodyDataRolesAclResource(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        name: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.actions = actions
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['actions'] = self.actions

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actions') is not None:
            self.actions = m.get('actions')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class ListAllTenantRolesResponseBodyDataRolesAclProject(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        name: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.actions = actions
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['actions'] = self.actions

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actions') is not None:
            self.actions = m.get('actions')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class ListAllTenantRolesResponseBodyDataRolesAclPackage(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        name: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.actions = actions
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['actions'] = self.actions

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actions') is not None:
            self.actions = m.get('actions')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class ListAllTenantRolesResponseBodyDataRolesAclInstance(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        name: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.actions = actions
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['actions'] = self.actions

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actions') is not None:
            self.actions = m.get('actions')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

class ListAllTenantRolesResponseBodyDataRolesAclFunction(DaraModel):
    def __init__(
        self,
        actions: List[str] = None,
        name: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.actions = actions
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actions is not None:
            result['actions'] = self.actions

        if self.name is not None:
            result['name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actions') is not None:
            self.actions = m.get('actions')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

