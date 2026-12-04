# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class PageQueryProjectUserInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.PageQueryProjectUserInfoResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The project members and pagination information returned based on the filter conditions.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code returned for an error response. The example indicates a parameter validation failure.
        self.http_code = http_code
        # The ID of the request. You can use the request ID to query logs and troubleshoot issues.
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
            temp_model = main_models.PageQueryProjectUserInfoResponseBodyData()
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

class PageQueryProjectUserInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        project_user_info_list: List[main_models.PageQueryProjectUserInfoResponseBodyDataProjectUserInfoList] = None,
        total_count: int = None,
    ):
        # The page number of the current query.
        self.page_number = page_number
        # The number of entries per page requested.
        self.page_size = page_size
        # The list of members on the current page.
        self.project_user_info_list = project_user_info_list
        # The total number of members that meet the filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.project_user_info_list:
            for v1 in self.project_user_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        result['projectUserInfoList'] = []
        if self.project_user_info_list is not None:
            for k1 in self.project_user_info_list:
                result['projectUserInfoList'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        self.project_user_info_list = []
        if m.get('projectUserInfoList') is not None:
            for k1 in m.get('projectUserInfoList'):
                temp_model = main_models.PageQueryProjectUserInfoResponseBodyDataProjectUserInfoList()
                self.project_user_info_list.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class PageQueryProjectUserInfoResponseBodyDataProjectUserInfoList(DaraModel):
    def __init__(
        self,
        account_type: str = None,
        display_name: str = None,
        id: str = None,
        name: str = None,
        security_level: int = None,
    ):
        # The account type. sub indicates a RAM user, customer indicates an Alibaba Cloud account, and AssumedRoleUser indicates a temporary role identity.
        self.account_type = account_type
        # The display name in the user profile. This field may not be returned if the profile is unavailable.
        self.display_name = display_name
        # The user ID of the project member.
        self.id = id
        # The name of the user in the project.
        self.name = name
        # The project security level returned in the current list. If not set, 0 is returned.
        self.security_level = security_level

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_type is not None:
            result['accountType'] = self.account_type

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.security_level is not None:
            result['securityLevel'] = self.security_level

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accountType') is not None:
            self.account_type = m.get('accountType')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('securityLevel') is not None:
            self.security_level = m.get('securityLevel')

        return self

