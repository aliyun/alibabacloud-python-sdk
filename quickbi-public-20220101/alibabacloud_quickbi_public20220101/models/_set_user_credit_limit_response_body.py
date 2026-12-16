# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_quickbi_public20220101 import models as main_models
from darabonba.model import DaraModel

class SetUserCreditLimitResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        result: main_models.SetUserCreditLimitResponseBodyResult = None,
        success: bool = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The response result.
        self.result = result
        # Indicates whether the request is successful. Valid values:
        # - true: The request is successful.
        # - false: The request fails.
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Result') is not None:
            temp_model = main_models.SetUserCreditLimitResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class SetUserCreditLimitResponseBodyResult(DaraModel):
    def __init__(
        self,
        failed_list: List[main_models.SetUserCreditLimitResponseBodyResultFailedList] = None,
        success_count: int = None,
    ):
        # The list of details for members whose settings failed. An empty array is returned if all settings succeed or the group is empty.
        self.failed_list = failed_list
        # The number of members for whom the individual limit was successfully set. Returns 0 for a valid empty user group.
        self.success_count = success_count

    def validate(self):
        if self.failed_list:
            for v1 in self.failed_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['FailedList'] = []
        if self.failed_list is not None:
            for k1 in self.failed_list:
                result['FailedList'].append(k1.to_map() if k1 else None)

        if self.success_count is not None:
            result['SuccessCount'] = self.success_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.failed_list = []
        if m.get('FailedList') is not None:
            for k1 in m.get('FailedList'):
                temp_model = main_models.SetUserCreditLimitResponseBodyResultFailedList()
                self.failed_list.append(temp_model.from_map(k1))

        if m.get('SuccessCount') is not None:
            self.success_count = m.get('SuccessCount')

        return self

class SetUserCreditLimitResponseBodyResultFailedList(DaraModel):
    def __init__(
        self,
        fail_reason: str = None,
        nick: str = None,
        user_id: str = None,
    ):
        # The reason for the failure. Examples: the user is not in the organization or has expired, or a system exception occurred. Retry the operation.
        self.fail_reason = fail_reason
        # The nickname of the failed user. This value is null if the user record is not found.
        self.nick = nick
        # The Quick BI user ID of the failed user.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fail_reason is not None:
            result['FailReason'] = self.fail_reason

        if self.nick is not None:
            result['Nick'] = self.nick

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FailReason') is not None:
            self.fail_reason = m.get('FailReason')

        if m.get('Nick') is not None:
            self.nick = m.get('Nick')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

