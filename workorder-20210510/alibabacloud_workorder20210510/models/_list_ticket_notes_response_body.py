# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_workorder20210510 import models as main_models
from darabonba.model import DaraModel

class ListTicketNotesResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: List[main_models.ListTicketNotesResponseBodyData] = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        self.data = data
        self.message = message
        self.request_id = request_id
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
        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListTicketNotesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListTicketNotesResponseBodyData(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        data_info: main_models.ListTicketNotesResponseBodyDataDataInfo = None,
        dialog_id: int = None,
        status: int = None,
        tip: str = None,
        type: int = None,
        user_info: main_models.ListTicketNotesResponseBodyDataUserInfo = None,
    ):
        self.create_time = create_time
        self.data_info = data_info
        self.dialog_id = dialog_id
        self.status = status
        self.tip = tip
        self.type = type
        self.user_info = user_info

    def validate(self):
        if self.data_info:
            self.data_info.validate()
        if self.user_info:
            self.user_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.data_info is not None:
            result['DataInfo'] = self.data_info.to_map()

        if self.dialog_id is not None:
            result['DialogId'] = self.dialog_id

        if self.status is not None:
            result['Status'] = self.status

        if self.tip is not None:
            result['Tip'] = self.tip

        if self.type is not None:
            result['Type'] = self.type

        if self.user_info is not None:
            result['UserInfo'] = self.user_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DataInfo') is not None:
            temp_model = main_models.ListTicketNotesResponseBodyDataDataInfo()
            self.data_info = temp_model.from_map(m.get('DataInfo'))

        if m.get('DialogId') is not None:
            self.dialog_id = m.get('DialogId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tip') is not None:
            self.tip = m.get('Tip')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UserInfo') is not None:
            temp_model = main_models.ListTicketNotesResponseBodyDataUserInfo()
            self.user_info = temp_model.from_map(m.get('UserInfo'))

        return self

class ListTicketNotesResponseBodyDataUserInfo(DaraModel):
    def __init__(
        self,
        role: int = None,
        user_name: str = None,
    ):
        self.role = role
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.role is not None:
            result['Role'] = self.role

        if self.user_name is not None:
            result['UserName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        return self

class ListTicketNotesResponseBodyDataDataInfo(DaraModel):
    def __init__(
        self,
        content: str = None,
        schema: str = None,
    ):
        self.content = content
        self.schema = schema

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.schema is not None:
            result['Schema'] = self.schema

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Schema') is not None:
            self.schema = m.get('Schema')

        return self

