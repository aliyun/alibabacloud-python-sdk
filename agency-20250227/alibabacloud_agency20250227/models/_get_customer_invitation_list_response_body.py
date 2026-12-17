# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class GetCustomerInvitationListResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: List[main_models.GetCustomerInvitationListResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the RAM permission denial.
        self.access_denied_detail = access_denied_detail
        # The result code.
        self.code = code
        # The list of invitation records.
        self.data = data
        # The HTTP status code. This parameter is returned when permission verification fails.
        self.http_status_code = http_status_code
        # The result message.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request is successful.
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
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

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
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.GetCustomerInvitationListResponseBodyData()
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

class GetCustomerInvitationListResponseBodyData(DaraModel):
    def __init__(
        self,
        cancellation_time: int = None,
        cancelled_by: str = None,
        customer_rebate_type: int = None,
        invitation_email: str = None,
        invitation_id: int = None,
        invitation_status: int = None,
        nickname: str = None,
        record_id: int = None,
    ):
        # The time when the invitation was canceled. The value is a UNIX timestamp in milliseconds.
        self.cancellation_time = cancellation_time
        # The user who canceled the invitation. The value can be the logon name of the Alibaba Cloud account or the name of a RAM user.
        self.cancelled_by = cancelled_by
        # The transaction mode. Valid values:
        # - 1: Domestic agency.
        # - 2: Domestic payment on behalf.
        self.customer_rebate_type = customer_rebate_type
        # The invitation email address.
        self.invitation_email = invitation_email
        # The ID of the invitation record.
        self.invitation_id = invitation_id
        # The invitation status. Valid values:
        # - 0: Pending registration.
        # - 2: Registered.
        # - 5: Canceled.
        # - 9: Associated.
        self.invitation_status = invitation_status
        # The nickname.
        self.nickname = nickname
        # The ID of the registration record.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cancellation_time is not None:
            result['CancellationTime'] = self.cancellation_time

        if self.cancelled_by is not None:
            result['CancelledBy'] = self.cancelled_by

        if self.customer_rebate_type is not None:
            result['CustomerRebateType'] = self.customer_rebate_type

        if self.invitation_email is not None:
            result['InvitationEmail'] = self.invitation_email

        if self.invitation_id is not None:
            result['InvitationId'] = self.invitation_id

        if self.invitation_status is not None:
            result['InvitationStatus'] = self.invitation_status

        if self.nickname is not None:
            result['Nickname'] = self.nickname

        if self.record_id is not None:
            result['RecordId'] = self.record_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CancellationTime') is not None:
            self.cancellation_time = m.get('CancellationTime')

        if m.get('CancelledBy') is not None:
            self.cancelled_by = m.get('CancelledBy')

        if m.get('CustomerRebateType') is not None:
            self.customer_rebate_type = m.get('CustomerRebateType')

        if m.get('InvitationEmail') is not None:
            self.invitation_email = m.get('InvitationEmail')

        if m.get('InvitationId') is not None:
            self.invitation_id = m.get('InvitationId')

        if m.get('InvitationStatus') is not None:
            self.invitation_status = m.get('InvitationStatus')

        if m.get('Nickname') is not None:
            self.nickname = m.get('Nickname')

        if m.get('RecordId') is not None:
            self.record_id = m.get('RecordId')

        return self

