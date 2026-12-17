# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendMessageToGlobeRequest(DaraModel):
    def __init__(
        self,
        channel_id: str = None,
        from_: str = None,
        message: str = None,
        task_id: str = None,
        to: str = None,
        type: str = None,
        validity_period: int = None,
    ):
        # The channel ID.
        self.channel_id = channel_id
        # The sender ID. Sender IDs are supported and can contain only digits and letters. A sender ID that contains letters can be up to 11 characters in length, and a sender ID that contains only digits can be up to 15 characters in length.
        self.from_ = from_
        # The content of the text message.
        # 
        # This parameter is required.
        self.message = message
        # The task ID. The ID can be up to 255 characters in length. You can obtain the task ID from the TaskId field in the text message receipt.
        self.task_id = task_id
        # The recipient phone number. Format: `Country code+Phone number`. Example: 8521245567\*\*\*\*.
        # 
        # For more information about country codes, see [Dialing codes](https://www.alibabacloud.com/help/zh/short-message-service/latest/dialing-codes).
        # 
        # > The SendMessageToGlobe operation does not support sending text messages to the Chinese mainland.
        # 
        # This parameter is required.
        self.to = to
        # The message type. Valid values:
        # - OTP: verification code message.
        # - NOTIFY: notification message.
        # - MKT: promotional message.
        self.type = type
        # The validity period of the text message. Unit: seconds.
        self.validity_period = validity_period

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel_id is not None:
            result['ChannelId'] = self.channel_id

        if self.from_ is not None:
            result['From'] = self.from_

        if self.message is not None:
            result['Message'] = self.message

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.to is not None:
            result['To'] = self.to

        if self.type is not None:
            result['Type'] = self.type

        if self.validity_period is not None:
            result['ValidityPeriod'] = self.validity_period

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelId') is not None:
            self.channel_id = m.get('ChannelId')

        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('To') is not None:
            self.to = m.get('To')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('ValidityPeriod') is not None:
            self.validity_period = m.get('ValidityPeriod')

        return self

