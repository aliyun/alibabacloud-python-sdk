# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class ListWorkspaceUsersResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListWorkspaceUsersResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: str = None,
    ):
        # Indicates whether the call is successful.
        self.data = data
        # The maximum number of entries to return per request. You can use this parameter with NextToken to implement pagination.
        self.max_results = max_results
        # The next token. This parameter is currently not used.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of records.
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListWorkspaceUsersResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListWorkspaceUsersResponseBodyData(DaraModel):
    def __init__(
        self,
        dms_user_id: int = None,
        login_name: str = None,
        nick_name: str = None,
    ):
        # dms user id
        self.dms_user_id = dms_user_id
        # The logon name of the user.
        self.login_name = login_name
        # The nickname of the user.
        self.nick_name = nick_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dms_user_id is not None:
            result['DmsUserId'] = self.dms_user_id

        if self.login_name is not None:
            result['LoginName'] = self.login_name

        if self.nick_name is not None:
            result['NickName'] = self.nick_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DmsUserId') is not None:
            self.dms_user_id = m.get('DmsUserId')

        if m.get('LoginName') is not None:
            self.login_name = m.get('LoginName')

        if m.get('NickName') is not None:
            self.nick_name = m.get('NickName')

        return self

