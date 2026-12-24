# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_wyota20210420 import models as main_models
from darabonba.model import DaraModel

class ListUserInvitationCodesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        current_page: int = None,
        data: List[main_models.ListUserInvitationCodesResponseBodyData] = None,
        http_status_code: int = None,
        is_vip: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The business error code. This field can be empty if the query is successful.
        self.code = code
        # The current page number. Pages start from 1.
        self.current_page = current_page
        # The matched invitation code records on the current page, returned in descending order of record ID.
        self.data = data
        # The HTTP status code of the request.
        self.http_status_code = http_status_code
        # A reserved field in the paginated response. This value is not set in this operation. Use Status, Expired, and Uuid to determine the invitation code status.
        self.is_vip = is_vip
        # The business error message. This field can be empty if the query is successful.
        self.message = message
        # The unique identifier of the request, which can be used to locate call logs.
        self.request_id = request_id
        # Indicates whether the query is successful. true indicates success. false indicates failure.
        self.success = success
        # The total number of records that meet the filter conditions.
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
        if self.code is not None:
            result['Code'] = self.code

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.is_vip is not None:
            result['IsVip'] = self.is_vip

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListUserInvitationCodesResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('IsVip') is not None:
            self.is_vip = m.get('IsVip')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListUserInvitationCodesResponseBodyData(DaraModel):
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
        # The time when the binding of the code is completed, including the time zone offset. This field is empty if the binding is not completed.
        self.bind_time = bind_time
        # The user logon name corresponding to the code.
        self.end_user_id = end_user_id
        # The expiration time of the invitation code, including the time zone offset. This field is empty if the code is permanently valid.
        self.expire_time = expire_time
        # The expiration flag determined by the server. true indicates that the code has expired. false indicates that the code has not expired or is permanently valid. To determine the binding result, you must also read Status.
        self.expired = expired
        # The creation time of the invitation code, including the time zone offset.
        self.gmt_create = gmt_create
        # The user-specific eight-digit management invitation code, which may contain leading zeros.
        self.invitation_code = invitation_code
        # The client platform of the terminal. This field can be empty if platform information is not obtained.
        self.platform = platform
        # The usage status of the invitation code. USED indicates that the binding is completed. ACTIVE indicates that the binding is not completed. If the status is ACTIVE and Uuid has a value, it indicates that the device has occupied the code.
        self.status = status
        # The ID of the terminal group corresponding to the code.
        self.terminal_group_id = terminal_group_id
        # The name of the terminal group. This field can be empty if group information is not obtained.
        self.terminal_group_name = terminal_group_name
        # The display name of the user. If the user has a different nickname, both the logon name and the nickname are returned. This field can be empty if user details are not obtained.
        self.user_name = user_name
        # The account type. Valid values: SIMPLE (convenience account) and AD (enterprise AD domain account).
        self.user_type = user_type
        # The UUID of the terminal that occupies or has redeemed the code. An empty value indicates that no device currently occupies the code. If a value is present, check Status to determine whether the binding is completed.
        self.uuid = uuid
        # The validity period of the invitation code, in minutes. A value of -1 indicates that the code is permanently valid.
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

