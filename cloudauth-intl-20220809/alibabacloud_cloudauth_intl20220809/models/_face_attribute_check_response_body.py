# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cloudauth_intl20220809 import models as main_models
from darabonba.model import DaraModel

class FaceAttributeCheckResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        result: main_models.FaceAttributeCheckResponseBodyResult = None,
    ):
        # The return code.
        self.code = code
        # The return message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The return result.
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
            temp_model = main_models.FaceAttributeCheckResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        return self

class FaceAttributeCheckResponseBodyResult(DaraModel):
    def __init__(
        self,
        face_attribute_info: str = None,
        passed: str = None,
        sub_code: str = None,
        transaction_id: str = None,
    ):
        # Detects the facial attributes of the primary face in the uploaded image. The primary face is the one closest to the camera, with the largest facial area, and clearly visible. The detection result is returned as a string for decision-making.
        # 
        # The returned fields are defined as follows:
        # 
        # **gender**: The gender of the primary person. A value of 1 indicates male, and 0 indicates female.
        # 
        # **glasses**: Indicates whether the primary person is wearing glasses. A value of 1 indicates that glasses are detected, and 0 indicates that no glasses are detected.
        # 
        # **hat**: Indicates whether the primary person is wearing a hat, including a headscarf or veil. A value of 1 indicates that a hat is detected, and 0 indicates that no hat is detected.
        # 
        # **mask**: Indicates whether the primary person is wearing a mask. A value of 1 indicates that a mask is detected, and 0 indicates that no mask is detected.
        # 
        # **tattoo**: Indicates whether the primary person has a visible tattoo. A value of 1 indicates that a tattoo is detected, and 0 indicates that no tattoo is detected.
        # 
        # **smoking**: Indicates whether the primary person is smoking. A value of 1 indicates that smoking is detected, and 0 indicates that no smoking is detected.
        # 
        # **others**: Indicates whether other people appear in the image besides the primary person. A value of 1 indicates that other people are detected, and 0 indicates that no other people are detected.
        # 
        # **env**: The environment where the primary person is located, such as an office, factory, hospital, or inside a vehicle. Valid values: office, hospital, factory, vehical, and other.
        # 
        # **expression**: Indicates whether the primary person has an exaggerated expression, which refers to a strong facial expression that significantly differs from a natural or calm state. A value of 1 indicates that an exaggerated expression is detected, and 0 indicates that no exaggerated expression is detected.
        # 
        # **age**: The actual age in years of the primary person.
        self.face_attribute_info = face_attribute_info
        # Indicates whether the authentication is passed. Valid values:
        # 
        # - Y: Passed.
        # - N: Not passed.
        self.passed = passed
        # The description of the authentication result.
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
        if self.face_attribute_info is not None:
            result['FaceAttributeInfo'] = self.face_attribute_info

        if self.passed is not None:
            result['Passed'] = self.passed

        if self.sub_code is not None:
            result['SubCode'] = self.sub_code

        if self.transaction_id is not None:
            result['TransactionId'] = self.transaction_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FaceAttributeInfo') is not None:
            self.face_attribute_info = m.get('FaceAttributeInfo')

        if m.get('Passed') is not None:
            self.passed = m.get('Passed')

        if m.get('SubCode') is not None:
            self.sub_code = m.get('SubCode')

        if m.get('TransactionId') is not None:
            self.transaction_id = m.get('TransactionId')

        return self

