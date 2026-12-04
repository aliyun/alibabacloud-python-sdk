# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetTenantUserResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetTenantUserResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The business data of the queried tenant user.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request, which can be used to troubleshoot issues.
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
            temp_model = main_models.GetTenantUserResponseBodyData()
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

class GetTenantUserResponseBodyData(DaraModel):
    def __init__(
        self,
        account_id: str = None,
        account_name: str = None,
        account_type: str = None,
        display_name: str = None,
        roles: List[str] = None,
        tenant_id: str = None,
    ):
        # The ID of the user account in the MaxCompute tenant.
        self.account_id = account_id
        # The account name of the tenant user.
        self.account_name = account_name
        # The account type of the tenant user. A value of sub indicates a RAM user.
        self.account_type = account_type
        # The display name of the tenant user.
        self.display_name = display_name
        # The list of role names associated with the tenant user.
        self.roles = roles
        # The ID of the MaxCompute tenant to which the user belongs.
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

