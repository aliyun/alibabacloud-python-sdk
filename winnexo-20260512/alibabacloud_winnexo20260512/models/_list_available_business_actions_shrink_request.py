# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAvailableBusinessActionsShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        employee_refs_shrink: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        page: int = None,
        page_size: int = None,
        search: str = None,
        tenant_id: str = None,
    ):
        # The access token of the application to call.
        self.app_token = app_token
        # The list of digital employee references used to match business actions. Joint matching with multiple digital employees is supported.
        self.employee_refs_shrink = employee_refs_shrink
        # The user identifier code of the user on whose behalf the request is made.
        self.ops_user_code = ops_user_code
        # The user ID of the user on whose behalf the request is made.
        self.ops_user_id = ops_user_id
        # The page number for the query. Valid values: 1 to 2147483647. Default value: 1.
        self.page = page
        # The number of business actions to return per page. Valid values: 1 to 100. Default value: 20.
        self.page_size = page_size
        # The search keyword for business actions.
        self.search = search
        # The ID of the tenant to which the request belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.employee_refs_shrink is not None:
            result['employeeRefs'] = self.employee_refs_shrink

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.page is not None:
            result['page'] = self.page

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.search is not None:
            result['search'] = self.search

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('employeeRefs') is not None:
            self.employee_refs_shrink = m.get('employeeRefs')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('search') is not None:
            self.search = m.get('search')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

