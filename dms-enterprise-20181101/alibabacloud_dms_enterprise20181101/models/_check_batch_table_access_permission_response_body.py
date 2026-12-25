# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class CheckBatchTableAccessPermissionResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.CheckBatchTableAccessPermissionResponseBodyData] = None,
        error_code: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The dataset.
        self.data = data
        # The error code.
        self.error_code = error_code
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - **true**: The request is successful.
        # - **false**: The request fails.
        self.success = success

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

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.CheckBatchTableAccessPermissionResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class CheckBatchTableAccessPermissionResponseBodyData(DaraModel):
    def __init__(
        self,
        error_message: str = None,
        success: str = None,
        table_name: str = None,
    ):
        # The error message returned when the call fails.
        self.error_message = error_message
        # Indicates whether the user has the permission. Valid values:
        # - **true**: The user has the permission.
        # - **false**: The user does not have the permission.
        self.success = success
        # The table name.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.success is not None:
            result['Success'] = self.success

        if self.table_name is not None:
            result['TableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        return self

