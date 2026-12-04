# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_captcha20230305 import models as main_models
from darabonba.model import DaraModel

class VerifyIntelligentCaptchaResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        result: main_models.VerifyIntelligentCaptchaResponseBodyResult = None,
        success: bool = None,
    ):
        # The response code.
        self.code = code
        # The response message. The value is success if the request is successful.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # The returned result.
        self.result = result
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Result') is not None:
            temp_model = main_models.VerifyIntelligentCaptchaResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class VerifyIntelligentCaptchaResponseBodyResult(DaraModel):
    def __init__(
        self,
        certify_id: str = None,
        verify_code: str = None,
        verify_result: bool = None,
    ):
        # The certification ID.
        self.certify_id = certify_id
        # The result code of the CAPTCHA verification.
        self.verify_code = verify_code
        # The verification result. Valid values:
        # 
        # - true: The verification is successful.
        # 
        # - false: The verification fails.
        self.verify_result = verify_result

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certify_id is not None:
            result['CertifyId'] = self.certify_id

        if self.verify_code is not None:
            result['VerifyCode'] = self.verify_code

        if self.verify_result is not None:
            result['VerifyResult'] = self.verify_result

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertifyId') is not None:
            self.certify_id = m.get('CertifyId')

        if m.get('VerifyCode') is not None:
            self.verify_code = m.get('VerifyCode')

        if m.get('VerifyResult') is not None:
            self.verify_result = m.get('VerifyResult')

        return self

