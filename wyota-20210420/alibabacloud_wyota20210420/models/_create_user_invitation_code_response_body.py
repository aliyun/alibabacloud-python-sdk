# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_wyota20210420 import models as main_models
from darabonba.model import DaraModel

class CreateUserInvitationCodeResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.CreateUserInvitationCodeResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business error code. This field may be empty upon success. Upon failure, a value such as PARAM_ERROR indicates that the parameter value is invalid.
        self.code = code
        # The array of created management invitation code records. Each user corresponds to one record. An array is returned even for single-user creation.
        self.data = data
        # The HTTP status code of the backend business response. A value of 200 indicates success. A value of 400 indicates parameter or business validation failure. A value of 500 indicates a system error.
        self.http_status_code = http_status_code
        # The business error message. This field may be empty upon success. Upon failure, it describes the cause of the error.
        self.message = message
        # The request ID, used to locate call logs and troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the business processing is successful. A value of true indicates success. A value of false indicates failure.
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
                temp_model = main_models.CreateUserInvitationCodeResponseBodyData()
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

class CreateUserInvitationCodeResponseBodyData(DaraModel):
    def __init__(
        self,
        ad_domain: str = None,
        bind_time: str = None,
        end_user_id: str = None,
        expire_time: str = None,
        expired: bool = None,
        gmt_create: str = None,
        invitation_code: str = None,
        platform: str = None,
        status: str = None,
        terminal_group_id: str = None,
        terminal_group_name: str = None,
        user_name: str = None,
        user_type: str = None,
        uuid: str = None,
        validity_minutes: int = None,
    ):
        # The enterprise AD domain name. This field is empty for convenience accounts.
        self.ad_domain = ad_domain
        # The binding time when the terminal uses the code to complete management, in ISO 8601 format, UTC time zone, accurate to milliseconds. This field is empty for newly created codes because no terminal is bound yet.
        self.bind_time = bind_time
        # The user logon identifier (EndUserId) corresponding to the management code.
        self.end_user_id = end_user_id
        # The expiration time of the management code calculated by the server, in ISO 8601 format, UTC time zone, accurate to milliseconds. This field is empty when the code is permanently valid. To check whether the code has expired, use the Expired field.
        self.expire_time = expire_time
        # Indicates whether the code has expired as calculated by the server. A value of true indicates that the validity period has expired. A value of false indicates that the code has not expired or is permanently valid. This field is independent of the usage status in the Status field.
        self.expired = expired
        # The creation time of the management code, generated by the server.
        self.gmt_create = gmt_create
        # The generated eight-digit terminal management invitation code. It is processed as a string and leading zeros are preserved.
        self.invitation_code = invitation_code
        # The client type of the bound terminal. This field is empty for newly created codes because no terminal is bound yet.
        self.platform = platform
        # The usage status of the management code. Valid values: ACTIVE (unused) and USED (used). The creation response returns ACTIVE. Expiration does not change the usage status. Use the Expired field to check for expiration.
        self.status = status
        # The ID of the terminal group specified by the management code.
        self.terminal_group_id = terminal_group_id
        # The display name of the terminal group. This creation operation does not populate this display field, and it may be empty in the creation response.
        self.terminal_group_name = terminal_group_name
        # The display name of the user. This creation operation does not populate this display field, and it may be empty in the creation response.
        self.user_name = user_name
        # The account type. Valid values: SIMPLE (convenience account) and AD (enterprise AD domain account).
        self.user_type = user_type
        # The UUID of the terminal that uses the code to complete management. This field is empty for newly created codes because no terminal is bound yet.
        self.uuid = uuid
        # The validity period of the management code, in minutes. The value is the same as the request value. A value of -1 indicates that the code is permanently valid.
        self.validity_minutes = validity_minutes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ad_domain is not None:
            result['AdDomain'] = self.ad_domain

        if self.bind_time is not None:
            result['BindTime'] = self.bind_time

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.expired is not None:
            result['Expired'] = self.expired

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.invitation_code is not None:
            result['InvitationCode'] = self.invitation_code

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.status is not None:
            result['Status'] = self.status

        if self.terminal_group_id is not None:
            result['TerminalGroupId'] = self.terminal_group_id

        if self.terminal_group_name is not None:
            result['TerminalGroupName'] = self.terminal_group_name

        if self.user_name is not None:
            result['UserName'] = self.user_name

        if self.user_type is not None:
            result['UserType'] = self.user_type

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.validity_minutes is not None:
            result['ValidityMinutes'] = self.validity_minutes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdDomain') is not None:
            self.ad_domain = m.get('AdDomain')

        if m.get('BindTime') is not None:
            self.bind_time = m.get('BindTime')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('Expired') is not None:
            self.expired = m.get('Expired')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('InvitationCode') is not None:
            self.invitation_code = m.get('InvitationCode')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TerminalGroupId') is not None:
            self.terminal_group_id = m.get('TerminalGroupId')

        if m.get('TerminalGroupName') is not None:
            self.terminal_group_name = m.get('TerminalGroupName')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        if m.get('UserType') is not None:
            self.user_type = m.get('UserType')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('ValidityMinutes') is not None:
            self.validity_minutes = m.get('ValidityMinutes')

        return self

