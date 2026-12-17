# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendMessageWithTemplateRequest(DaraModel):
    def __init__(
        self,
        channel_id: str = None,
        from_: str = None,
        sms_up_extend_code: str = None,
        template_code: str = None,
        template_param: str = None,
        to: str = None,
        validity_period: int = None,
    ):
        # The channel ID.
        self.channel_id = channel_id
        # The sender identifier. Specify the name of the text message signature. You can log on to the [Short Message Service console](https://sms-intl.console.aliyun.com/overview), choose **Send to Chinese Mainland** > **Signatures**, and view the signature name in the signature list.
        # 
        # This parameter is required.
        self.from_ = from_
        # The extension code for upstream text messages.
        self.sms_up_extend_code = sms_up_extend_code
        # The code of the text message template. You can log on to the [Short Message Service console](https://sms-intl.console.aliyun.com/overview), choose **Send to Chinese Mainland** > **Message Templates**, and view the template code in the template list.
        # 
        # This parameter is required.
        self.template_code = template_code
        # The actual values of the variables in the text message template. This parameter is required if the template contains variables.
        self.template_param = template_param
        # The phone number of the recipient. Format: country code + phone number. Example: 861503871\*\*\*\*.
        # 
        # For more information about country codes, see [Dialing codes](https://www.alibabacloud.com/help/zh/short-message-service/latest/dialing-codes).
        # 
        # This parameter is required.
        self.to = to
        # The validity period of the text message.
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

        if self.sms_up_extend_code is not None:
            result['SmsUpExtendCode'] = self.sms_up_extend_code

        if self.template_code is not None:
            result['TemplateCode'] = self.template_code

        if self.template_param is not None:
            result['TemplateParam'] = self.template_param

        if self.to is not None:
            result['To'] = self.to

        if self.validity_period is not None:
            result['ValidityPeriod'] = self.validity_period

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelId') is not None:
            self.channel_id = m.get('ChannelId')

        if m.get('From') is not None:
            self.from_ = m.get('From')

        if m.get('SmsUpExtendCode') is not None:
            self.sms_up_extend_code = m.get('SmsUpExtendCode')

        if m.get('TemplateCode') is not None:
            self.template_code = m.get('TemplateCode')

        if m.get('TemplateParam') is not None:
            self.template_param = m.get('TemplateParam')

        if m.get('To') is not None:
            self.to = m.get('To')

        if m.get('ValidityPeriod') is not None:
            self.validity_period = m.get('ValidityPeriod')

        return self

