# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dysmsapi20180501 import models as main_models
from darabonba.model import DaraModel

class QueryMessageResponseBody(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_description: str = None,
        message: str = None,
        message_id: str = None,
        number_detail: main_models.QueryMessageResponseBodyNumberDetail = None,
        receive_date: str = None,
        request_id: str = None,
        response_code: str = None,
        response_description: str = None,
        send_date: str = None,
        status: str = None,
        to: str = None,
    ):
        # The delivery status code of the SMS message.
        self.error_code = error_code
        # The description of the SMS delivery status code.
        self.error_description = error_description
        # The content of the SMS message.
        self.message = message
        # The message ID.
        self.message_id = message_id
        # The number details.
        self.number_detail = number_detail
        # The time when the carrier receipt is received for the sent SMS message.
        self.receive_date = receive_date
        # The request ID.
        self.request_id = request_id
        # The submission status of the SMS message.
        self.response_code = response_code
        # The detailed description of the SMS submission status.
        self.response_description = response_description
        # The time when the SMS message is forwarded to the carrier.
        self.send_date = send_date
        # The delivery status of the SMS message. Valid values:
        # - 1: Delivered.
        # - 2: Delivery failed. 
        # - 3: Delivering.
        self.status = status
        # The recipient number.
        self.to = to

    def validate(self):
        if self.number_detail:
            self.number_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_description is not None:
            result['ErrorDescription'] = self.error_description

        if self.message is not None:
            result['Message'] = self.message

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.number_detail is not None:
            result['NumberDetail'] = self.number_detail.to_map()

        if self.receive_date is not None:
            result['ReceiveDate'] = self.receive_date

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.response_code is not None:
            result['ResponseCode'] = self.response_code

        if self.response_description is not None:
            result['ResponseDescription'] = self.response_description

        if self.send_date is not None:
            result['SendDate'] = self.send_date

        if self.status is not None:
            result['Status'] = self.status

        if self.to is not None:
            result['To'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorDescription') is not None:
            self.error_description = m.get('ErrorDescription')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('NumberDetail') is not None:
            temp_model = main_models.QueryMessageResponseBodyNumberDetail()
            self.number_detail = temp_model.from_map(m.get('NumberDetail'))

        if m.get('ReceiveDate') is not None:
            self.receive_date = m.get('ReceiveDate')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResponseCode') is not None:
            self.response_code = m.get('ResponseCode')

        if m.get('ResponseDescription') is not None:
            self.response_description = m.get('ResponseDescription')

        if m.get('SendDate') is not None:
            self.send_date = m.get('SendDate')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('To') is not None:
            self.to = m.get('To')

        return self



class QueryMessageResponseBodyNumberDetail(DaraModel):
    def __init__(
        self,
        carrier: str = None,
        country: str = None,
        region: str = None,
    ):
        # The carrier network to which the number belongs.
        self.carrier = carrier
        # The country to which the number belongs.
        self.country = country
        # The region to which the number belongs.
        self.region = region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.carrier is not None:
            result['Carrier'] = self.carrier

        if self.country is not None:
            result['Country'] = self.country

        if self.region is not None:
            result['Region'] = self.region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Carrier') is not None:
            self.carrier = m.get('Carrier')

        if m.get('Country') is not None:
            self.country = m.get('Country')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        return self

