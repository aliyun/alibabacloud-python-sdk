# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SmsConversionRequest(DaraModel):
    def __init__(
        self,
        conversion_time: int = None,
        delivered: bool = None,
        message_id: str = None,
        to: str = None,
    ):
        # The timestamp when the message was delivered to the recipient. The value must be a UNIX timestamp in milliseconds.
        # 
        # - If you do not specify this parameter, the current timestamp is used by default.
        # 
        # - If you specify this parameter, the timestamp must be later than the time when the message was sent and earlier than the current timestamp.
        self.conversion_time = conversion_time
        # Specifies whether the user replied to the message you sent. Set this parameter to true if the user replied to the message. Otherwise, set this parameter to false.
        # 
        # This parameter is required.
        self.delivered = delivered
        # The message ID.
        self.message_id = message_id
        # The phone number of the recipient. The number must be in the format of country code + phone number. For more information about country codes, see [Country codes](https://help.aliyun.com/document_detail/158400.html).
        self.to = to

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversion_time is not None:
            result['ConversionTime'] = self.conversion_time

        if self.delivered is not None:
            result['Delivered'] = self.delivered

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.to is not None:
            result['To'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConversionTime') is not None:
            self.conversion_time = m.get('ConversionTime')

        if m.get('Delivered') is not None:
            self.delivered = m.get('Delivered')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('To') is not None:
            self.to = m.get('To')

        return self

