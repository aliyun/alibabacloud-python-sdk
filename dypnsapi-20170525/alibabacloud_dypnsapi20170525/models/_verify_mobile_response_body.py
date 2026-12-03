# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class VerifyMobileResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        gate_verify_result_dto: main_models.VerifyMobileResponseBodyGateVerifyResultDTO = None,
        message: str = None,
        request_id: str = None,
    ):
        # The status code.
        # 
        # - A value of OK indicates that the request is successful.
        # 
        # - For other error codes, see [Server API return codes](https://help.aliyun.com/document_detail/85198.html).
        self.code = code
        # The struct.
        self.gate_verify_result_dto = gate_verify_result_dto
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.gate_verify_result_dto:
            self.gate_verify_result_dto.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.gate_verify_result_dto is not None:
            result['GateVerifyResultDTO'] = self.gate_verify_result_dto.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('GateVerifyResultDTO') is not None:
            temp_model = main_models.VerifyMobileResponseBodyGateVerifyResultDTO()
            self.gate_verify_result_dto = temp_model.from_map(m.get('GateVerifyResultDTO'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class VerifyMobileResponseBodyGateVerifyResultDTO(DaraModel):
    def __init__(
        self,
        verify_id: str = None,
        verify_result: str = None,
    ):
        # The serial number.
        self.verify_id = verify_id
        # The verification result. Valid values:
        # 
        # - **PASS**: Consistent.
        # 
        # - **REJECT**: Inconsistent.
        #  
        # - **UNKNOWN**: Unable to determine.
        self.verify_result = verify_result

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.verify_id is not None:
            result['VerifyId'] = self.verify_id

        if self.verify_result is not None:
            result['VerifyResult'] = self.verify_result

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VerifyId') is not None:
            self.verify_id = m.get('VerifyId')

        if m.get('VerifyResult') is not None:
            self.verify_result = m.get('VerifyResult')

        return self

