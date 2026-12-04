# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class RegisterAppResourcePermissionsRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        items: List[main_models.RegisterAppResourcePermissionsRequestItems] = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        resource_tenant_id: str = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is executed as the user specified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The batch authorization item.
        # 
        # This parameter is required.
        self.items = items
        # The proxy user code, which is unique within the tenant. This parameter is used only when the application credential is configured as source_uid.
        self.ops_user_code = ops_user_code
        # The proxy user ID, which is the WINNEXO platform user ID. This parameter is used only when the application credential is configured as winnexo_uid.
        self.ops_user_id = ops_user_id
        # The batch authorization item.
        self.resource_tenant_id = resource_tenant_id
        # The ID of the tenant to which the resource belongs. If omitted, the current tenant of the caller is used.
        self.tenant_id = tenant_id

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
        if self.app_token is not None:
            result['appToken'] = self.app_token

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.resource_tenant_id is not None:
            result['resourceTenantId'] = self.resource_tenant_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.RegisterAppResourcePermissionsRequestItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('resourceTenantId') is not None:
            self.resource_tenant_id = m.get('resourceTenantId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

class RegisterAppResourcePermissionsRequestItems(DaraModel):
    def __init__(
        self,
        expire_at: str = None,
        grantees: List[main_models.RegisterAppResourcePermissionsRequestItemsGrantees] = None,
        permissions: List[str] = None,
        resource_key: str = None,
        resource_type: str = None,
    ):
        # The expiration time with time zone. If omitted, the permissions never expire.
        self.expire_at = expire_at
        # The authorized principals.
        # 
        # This parameter is required.
        self.grantees = grantees
        # The granted permissions.
        # 
        # This parameter is required.
        self.permissions = permissions
        # The dot-separated resource key with the application key as the first segment.
        # 
        # This parameter is required.
        self.resource_key = resource_key
        # The resource type. Set the value to APP_RESOURCE.
        # 
        # This parameter is required.
        self.resource_type = resource_type

    def validate(self):
        if self.grantees:
            for v1 in self.grantees:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expire_at is not None:
            result['expireAt'] = self.expire_at

        result['grantees'] = []
        if self.grantees is not None:
            for k1 in self.grantees:
                result['grantees'].append(k1.to_map() if k1 else None)

        if self.permissions is not None:
            result['permissions'] = self.permissions

        if self.resource_key is not None:
            result['resourceKey'] = self.resource_key

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expireAt') is not None:
            self.expire_at = m.get('expireAt')

        self.grantees = []
        if m.get('grantees') is not None:
            for k1 in m.get('grantees'):
                temp_model = main_models.RegisterAppResourcePermissionsRequestItemsGrantees()
                self.grantees.append(temp_model.from_map(k1))

        if m.get('permissions') is not None:
            self.permissions = m.get('permissions')

        if m.get('resourceKey') is not None:
            self.resource_key = m.get('resourceKey')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        return self

class RegisterAppResourcePermissionsRequestItemsGrantees(DaraModel):
    def __init__(
        self,
        grantee_id: str = None,
        grantee_tenant_id: str = None,
        grantee_type: str = None,
    ):
        # The principal ID. This parameter is omitted for ALL_USERS.
        self.grantee_id = grantee_id
        # The tenant to which the cross-tenant user belongs.
        self.grantee_tenant_id = grantee_tenant_id
        # The principal type.
        # 
        # This parameter is required.
        self.grantee_type = grantee_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.grantee_id is not None:
            result['granteeId'] = self.grantee_id

        if self.grantee_tenant_id is not None:
            result['granteeTenantId'] = self.grantee_tenant_id

        if self.grantee_type is not None:
            result['granteeType'] = self.grantee_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('granteeId') is not None:
            self.grantee_id = m.get('granteeId')

        if m.get('granteeTenantId') is not None:
            self.grantee_tenant_id = m.get('granteeTenantId')

        if m.get('granteeType') is not None:
            self.grantee_type = m.get('granteeType')

        return self

