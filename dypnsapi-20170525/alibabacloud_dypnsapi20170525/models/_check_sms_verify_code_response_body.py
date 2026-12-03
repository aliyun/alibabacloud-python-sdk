# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class CheckSmsVerifyCodeResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        message: str = None,
        model: main_models.CheckSmsVerifyCodeResponseBodyModel = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denial.
        self.access_denied_detail = access_denied_detail
        # The status code of the API request.
        # 
        # - A value of OK indicates that the request succeeded.
        # 
        # - For other error codes, see [Return codes](https://www.alibabacloud.com/help/en/pnvs/developer-reference/api-return-code).
        # <notice>A successful API request does not mean that the SMS verification code verification succeeded. The verification result is subject only to the return value of the `Model.VerifyResult` parameter.</notice>
        self.code = code
        # The description of the status code.
        self.message = message
        # The request result data.
        self.model = model
        # The request ID.
        self.request_id = request_id
        # Indicates whether the API call succeeded. Valid values:
        # 
        # - true: The API call succeeded.
        # 
        # - false: The API call failed.
        # <notice>A successful API call does not mean that the SMS verification code verification succeeded. The verification result is subject only to the return value of the `Model.VerifyResult` parameter.</notice>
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
            temp_model = main_models.CheckSmsVerifyCodeResponseBodyModel()
            self.model = temp_model.from_map(m.get('Model'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self



class CheckSmsVerifyCodeResponseBodyModel(DaraModel):
    def __init__(
        self,
        out_id: str = None,
        verify_result: str = None,
    ):
        # The external serial number.
        self.out_id = out_id
        # The SMS verification code verification result. Valid values:
        # 
        # - PASS: The SMS verification code verification succeeded.
        # 
        # - UNKNOWN: The SMS verification code verification failed.
        self.verify_result = verify_result

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.verify_result is not None:
            result['VerifyResult'] = self.verify_result

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('VerifyResult') is not None:
            self.verify_result = m.get('VerifyResult')

        return self

