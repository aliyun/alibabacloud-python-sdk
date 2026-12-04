# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListTenantUsersResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListTenantUsersResponseBodyData = None,
        request_id: str = None,
    ):
        # The list of tenant users.
        self.data = data
        # The unique identifier of the API request. Provide this identifier when troubleshooting API call issues.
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
            temp_model = main_models.ListTenantUsersResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListTenantUsersResponseBodyData(DaraModel):
    def __init__(
        self,
        users: List[main_models.ListTenantUsersResponseBodyDataUsers] = None,
    ):
        # The users and roles in the tenant.
        self.users = users

    def validate(self):
        if self.users:
            for v1 in self.users:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['users'] = []
        if self.users is not None:
            for k1 in self.users:
                result['users'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.users = []
        if m.get('users') is not None:
            for k1 in m.get('users'):
                temp_model = main_models.ListTenantUsersResponseBodyDataUsers()
                self.users.append(temp_model.from_map(k1))

        return self

class ListTenantUsersResponseBodyDataUsers(DaraModel):
    def __init__(
        self,
        account_id: str = None,
        account_name: str = None,
        account_type: str = None,
        display_name: str = None,
        roles: List[str] = None,
        tenant_id: str = None,
    ):
        # The account ID of the user.
        self.account_id = account_id
        # The full account name used in MaxCompute.
        self.account_name = account_name
        # The account type, which is determined by the prefix before the first dollar sign in the account name.
        self.account_type = account_type
        # The display name of the user in the console.
        self.display_name = display_name
        # The list of tenant role names granted to the user.
        self.roles = roles
        # The MaxCompute tenant ID.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_id is not None:
            result['accountId'] = self.account_id

        if self.account_name is not None:
            result['accountName'] = self.account_name

        if self.account_type is not None:
            result['accountType'] = self.account_type

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.roles is not None:
            result['roles'] = self.roles

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accountId') is not None:
            self.account_id = m.get('accountId')

        if m.get('accountName') is not None:
            self.account_name = m.get('accountName')

        if m.get('accountType') is not None:
            self.account_type = m.get('accountType')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('roles') is not None:
            self.roles = m.get('roles')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

