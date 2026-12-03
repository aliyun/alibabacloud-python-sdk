# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class SendSmsVerifyCodeResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        message: str = None,
        model: main_models.SendSmsVerifyCodeResponseBodyModel = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denial.
        self.access_denied_detail = access_denied_detail
        # The request status code. A value of OK indicates that the request is successful. For other error codes, refer to [List of return codes](https://www.alibabacloud.com/help/en/pnvs/developer-reference/api-return-code).
        self.code = code
        # The description of the status code.
        self.message = message
        # The request result data.
        self.model = model
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # 
        # - **true**: The request is successful.
        # 
        # - **false**: The request fails.
        self.success = success

    def validate(self):
        if self.model:
            self.model.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.model is not None:
            result['Model'] = self.model.to_map()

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

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Model') is not None:
            temp_model = main_models.SendSmsVerifyCodeResponseBodyModel()
            self.model = temp_model.from_map(m.get('Model'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class SendSmsVerifyCodeResponseBodyModel(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        out_id: str = None,
        request_id: str = None,
        verify_code: str = None,
    ):
        # The business ID.
        self.biz_id = biz_id
        # The external serial number.
        self.out_id = out_id
        # The request ID.
        self.request_id = request_id
        # The verification code.
        self.verify_code = verify_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.verify_code is not None:
            result['VerifyCode'] = self.verify_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('VerifyCode') is not None:
            self.verify_code = m.get('VerifyCode')

        return self

