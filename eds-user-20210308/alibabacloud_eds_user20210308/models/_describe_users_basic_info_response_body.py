# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_user20210308 import models as main_models
from darabonba.model import DaraModel

class DescribeUsersBasicInfoResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        users: List[main_models.DescribeUsersBasicInfoResponseBodyUsers] = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The list of basic user information.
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
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Users'] = []
        if self.users is not None:
            for k1 in self.users:
                result['Users'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.users = []
        if m.get('Users') is not None:
            for k1 in m.get('Users'):
                temp_model = main_models.DescribeUsersBasicInfoResponseBodyUsers()
                self.users.append(temp_model.from_map(k1))

        return self

class DescribeUsersBasicInfoResponseBodyUsers(DaraModel):
    def __init__(
        self,
        email: str = None,
        end_user_id: str = None,
        nick_name: str = None,
        phone: str = None,
        status: int = None,
        wy_id: str = None,
    ):
        # The email address of the user.
        self.email = email
        # The username.
        self.end_user_id = end_user_id
        # The nickname of the user.
        self.nick_name = nick_name
        # The mobile phone number of the user.
        self.phone = phone
        # The status of the user.
        self.status = status
        # The globally unique ID of the account in Wuying.
        self.wy_id = wy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.email is not None:
            result['Email'] = self.email

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.nick_name is not None:
            result['NickName'] = self.nick_name

        if self.phone is not None:
            result['Phone'] = self.phone

        if self.status is not None:
            result['Status'] = self.status

        if self.wy_id is not None:
            result['WyId'] = self.wy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('NickName') is not None:
            self.nick_name = m.get('NickName')

        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('WyId') is not None:
            self.wy_id = m.get('WyId')

        return self

