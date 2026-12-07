# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_user20210308 import models as main_models
from darabonba.model import DaraModel

class DescribeUsersBasicInfoByWyIdResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        users_basic_info: List[main_models.DescribeUsersBasicInfoByWyIdResponseBodyUsersBasicInfo] = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The list of basic user information.
        self.users_basic_info = users_basic_info

    def validate(self):
        if self.users_basic_info:
            for v1 in self.users_basic_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['UsersBasicInfo'] = []
        if self.users_basic_info is not None:
            for k1 in self.users_basic_info:
                result['UsersBasicInfo'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.users_basic_info = []
        if m.get('UsersBasicInfo') is not None:
            for k1 in m.get('UsersBasicInfo'):
                temp_model = main_models.DescribeUsersBasicInfoByWyIdResponseBodyUsersBasicInfo()
                self.users_basic_info.append(temp_model.from_map(k1))

        return self

class DescribeUsersBasicInfoByWyIdResponseBodyUsersBasicInfo(DaraModel):
    def __init__(
        self,
        account_type: str = None,
        ali_uid: int = None,
        domain_name: str = None,
        end_user_id: str = None,
        wy_id: str = None,
    ):
        # The account type of the user.
        self.account_type = account_type
        # The Alibaba Cloud account ID to which the account belongs.
        self.ali_uid = ali_uid
        # The domain name.
        self.domain_name = domain_name
        # The username of the Wuying account.
        self.end_user_id = end_user_id
        # The globally unique ID of the Wuying account.
        self.wy_id = wy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_type is not None:
            result['AccountType'] = self.account_type

        if self.ali_uid is not None:
            result['AliUid'] = self.ali_uid

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.wy_id is not None:
            result['WyId'] = self.wy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccountType') is not None:
            self.account_type = m.get('AccountType')

        if m.get('AliUid') is not None:
            self.ali_uid = m.get('AliUid')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('WyId') is not None:
            self.wy_id = m.get('WyId')

        return self

