# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_wyota20210420 import models as main_models
from darabonba.model import DaraModel

class ListBindAccountLessLoginUserResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.ListBindAccountLessLoginUserResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code that indicates the business processing result. You can use this code along with the error message for troubleshooting when a call fails.
        self.code = code
        # The list of users with password-free logon.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message returned when the call fails.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the call is successful. Valid values: true: Successful. false: Failed.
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

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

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
                temp_model = main_models.ListBindAccountLessLoginUserResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListBindAccountLessLoginUserResponseBodyData(DaraModel):
    def __init__(
        self,
        bind_count: int = None,
        clients: List[main_models.ListBindAccountLessLoginUserResponseBodyDataClients] = None,
        end_user_id: str = None,
        is_bind_device: bool = None,
        user_type: str = None,
    ):
        # The number of terminals with password-free logon.
        self.bind_count = bind_count
        # The list of terminals restricted for logon.
        self.clients = clients
        # The convenience account.
        self.end_user_id = end_user_id
        # Indicates whether the terminal is bound for password-free logon.
        self.is_bind_device = is_bind_device
        # The user type. Valid values: SIMPLE, AD.
        self.user_type = user_type

    def validate(self):
        if self.clients:
            for v1 in self.clients:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_count is not None:
            result['BindCount'] = self.bind_count

        result['Clients'] = []
        if self.clients is not None:
            for k1 in self.clients:
                result['Clients'].append(k1.to_map() if k1 else None)

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.is_bind_device is not None:
            result['IsBindDevice'] = self.is_bind_device

        if self.user_type is not None:
            result['UserType'] = self.user_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BindCount') is not None:
            self.bind_count = m.get('BindCount')

        self.clients = []
        if m.get('Clients') is not None:
            for k1 in m.get('Clients'):
                temp_model = main_models.ListBindAccountLessLoginUserResponseBodyDataClients()
                self.clients.append(temp_model.from_map(k1))

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('IsBindDevice') is not None:
            self.is_bind_device = m.get('IsBindDevice')

        if m.get('UserType') is not None:
            self.user_type = m.get('UserType')

        return self

class ListBindAccountLessLoginUserResponseBodyDataClients(DaraModel):
    def __init__(
        self,
        client_type: int = None,
        serial_number: str = None,
        uuid: str = None,
    ):
        # The terminal type. Valid values: 1: Zero client. 2: Soft client.
        self.client_type = client_type
        # The serial number.
        self.serial_number = serial_number
        # uuid
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_type is not None:
            result['ClientType'] = self.client_type

        if self.serial_number is not None:
            result['SerialNumber'] = self.serial_number

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientType') is not None:
            self.client_type = m.get('ClientType')

        if m.get('SerialNumber') is not None:
            self.serial_number = m.get('SerialNumber')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

