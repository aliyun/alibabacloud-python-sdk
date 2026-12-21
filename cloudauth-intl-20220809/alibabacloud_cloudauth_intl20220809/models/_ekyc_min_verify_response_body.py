# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cloudauth_intl20220809 import models as main_models
from darabonba.model import DaraModel

class EkycMinVerifyResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        result: main_models.EkycMinVerifyResponseBodyResult = None,
    ):
        # The response code.
        self.code = code
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The response result.
        self.result = result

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
            temp_model = main_models.EkycMinVerifyResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        return self

class EkycMinVerifyResponseBodyResult(DaraModel):
    def __init__(
        self,
        ext_face_info: str = None,
        ext_id_info: str = None,
        ext_source_info: str = None,
        passed: str = None,
        sub_code: str = None,
        transaction_id: str = None,
    ):
        # The face verification results in JSON string format.
        self.ext_face_info = ext_face_info
        # The ID document OCR and anti-spoofing results in JSON string format.
        self.ext_id_info = ext_id_info
        # The verification details of the authoritative data source in JSON string format. This parameter is returned only when Authorize is set to T and the corresponding data source is actually called.
        self.ext_source_info = ext_source_info
        # Indicates whether the authentication is passed. Valid values:
        # - Y: Passed.
        # - N: Not passed.
        self.passed = passed
        # The description of the authentication result. For more information, see the description of Result.SubCode authentication result subcodes.
        self.sub_code = sub_code
        # The unique identifier of the authentication request.
        self.transaction_id = transaction_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ext_face_info is not None:
            result['ExtFaceInfo'] = self.ext_face_info

        if self.ext_id_info is not None:
            result['ExtIdInfo'] = self.ext_id_info

        if self.ext_source_info is not None:
            result['ExtSourceInfo'] = self.ext_source_info

        if self.passed is not None:
            result['Passed'] = self.passed

        if self.sub_code is not None:
            result['SubCode'] = self.sub_code

        if self.transaction_id is not None:
            result['TransactionId'] = self.transaction_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExtFaceInfo') is not None:
            self.ext_face_info = m.get('ExtFaceInfo')

        if m.get('ExtIdInfo') is not None:
            self.ext_id_info = m.get('ExtIdInfo')

        if m.get('ExtSourceInfo') is not None:
            self.ext_source_info = m.get('ExtSourceInfo')

        if m.get('Passed') is not None:
            self.passed = m.get('Passed')

        if m.get('SubCode') is not None:
            self.sub_code = m.get('SubCode')

        if m.get('TransactionId') is not None:
            self.transaction_id = m.get('TransactionId')

        return self

