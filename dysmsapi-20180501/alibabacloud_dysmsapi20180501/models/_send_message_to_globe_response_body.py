# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dysmsapi20180501 import models as main_models
from darabonba.model import DaraModel

class SendMessageToGlobeResponseBody(DaraModel):
    def __init__(
        self,
        from_: str = None,
        message_id: str = None,
        number_detail: main_models.SendMessageToGlobeResponseBodyNumberDetail = None,
        request_id: str = None,
        response_code: str = None,
        response_description: str = None,
        segments: str = None,
        to: str = None,
    ):
        # The sender ID. The value is the sender ID that you specified in the request.
        self.from_ = from_
        # The message ID.
        self.message_id = message_id
        # The details of the phone number.
        self.number_detail = number_detail
        # The request ID.
        self.request_id = request_id
        # The submit status code of the text message.
        self.response_code = response_code
        # The description of the submit status code.
        self.response_description = response_description
        # The number of billed message segments.
        self.segments = segments
        # The recipient phone number.
        self.to = to

    def validate(self):
        if self.number_detail:
            self.number_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['From'] = self.from_

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.number_detail is not None:
            result['NumberDetail'] = self.number_detail.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.response_code is not None:
            result['ResponseCode'] = self.response_code

        if self.response_description is not None:
            result['ResponseDescription'] = self.response_description

        if self.segments is not None:
            result['Segments'] = self.segments

        if self.to is not None:
            result['To'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('NumberDetail') is not None:
            temp_model = main_models.SendMessageToGlobeResponseBodyNumberDetail()
            self.number_detail = temp_model.from_map(m.get('NumberDetail'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResponseCode') is not None:
            self.response_code = m.get('ResponseCode')

        if m.get('ResponseDescription') is not None:
            self.response_description = m.get('ResponseDescription')

        if m.get('Segments') is not None:
            self.segments = m.get('Segments')

        if m.get('To') is not None:
            self.to = m.get('To')

        return self

class SendMessageToGlobeResponseBodyNumberDetail(DaraModel):
    def __init__(
        self,
        carrier: str = None,
        country: str = None,
        region: str = None,
    ):
        # The carrier network to which the phone number belongs.
        self.carrier = carrier
        # The country to which the phone number belongs.
        self.country = country
        # The region to which the phone number belongs.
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

