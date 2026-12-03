# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class VerifySmsCodeRequest(DaraModel):
    def __init__(
        self,
        phone_number: str = None,
        sms_code: str = None,
        sms_token: str = None,
    ):
        # The mobile phone number. This parameter is returned when the SMS verification code is obtained.
        # 
        # This parameter is required.
        self.phone_number = phone_number
        # The verification code.
        # 
        # This parameter is required.
        self.sms_code = sms_code
        # The SMS token.
        # When you successfully call the operation for sending verification codes in the SMS verification code SDK, the end user receives an SMS verification code, and the SDK returns an SmsToken for SMS verification code validation. For Android clients, call the sendVerifyCode operation to send the verification code. For iOS clients, call the sendVerifyCodeWithTimeout operation to send the verification code. For more information, see [Integration overview](https://help.aliyun.com/document_detail/400434.html).
        # 
        # This parameter is required.
        self.sms_token = sms_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.phone_number is not None:
            result['PhoneNumber'] = self.phone_number

        if self.sms_code is not None:
            result['SmsCode'] = self.sms_code

        if self.sms_token is not None:
            result['SmsToken'] = self.sms_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PhoneNumber') is not None:
            self.phone_number = m.get('PhoneNumber')

        if m.get('SmsCode') is not None:
            self.sms_code = m.get('SmsCode')

        if m.get('SmsToken') is not None:
            self.sms_token = m.get('SmsToken')

        return self

