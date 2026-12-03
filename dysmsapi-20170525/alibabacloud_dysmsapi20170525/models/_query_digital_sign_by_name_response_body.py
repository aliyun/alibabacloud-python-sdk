# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class QueryDigitalSignByNameResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: Dict[str, Any] = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denial. This field is returned only when RAM authentication fails.
        self.access_denied_detail = access_denied_detail
        # The request status code. A value of OK indicates success, and other values indicate error codes.
        self.code = code
        # - gmtModified: The last modification time.
        # - creator: The ID of the creator.
        # - signName: The name of the SMS signature.
        # - qualificationId: The qualification ID, which is the ID of the qualification created by using the API operation or the console.
        # - signIndustry: The industry type. Valid values: 0: General (GENERAL). 1: E-commerce and retail (ECOMMERCE).
        # - signVersion: The signature version. The number is updated upon version iteration. The current value is 1.
        # - telecomRegisterStatus: The registration status with China Telecom. Valid values: 0: Registration failed. 3: Registration succeeded. -1: Registering. -2: Not registered.
        # - signCode: The code of the SMS signature.
        # - gmtCreate: The creation time.
        # - signId: The signature ID, which is the unique identifier of the signature in the system.
        # - mobileRegisterStatus: The registration status with China Mobile.
        # - SignSource: The source of the signature. Valid values: 0: The full name or abbreviation of an enterprise or institution. 2: The full name or abbreviation of an app. 5: The full name or abbreviation of a trademark. 7: E-commerce or flagship store (this type can only be created by using the API operation).
        # - mobileAvailableStatus: The availability on China Mobile. Valid values: 0: Unavailable. 1: Available. When creating a template or sending a digital SMS message, select an available signature whenever possible.
        # - unicomRegisterStatus: The registration status with China Unicom. Valid values: 0: Registration failed. 3: Registration succeeded. -1: Registering. -2: Not registered.
        # - unicomAvailableStatus: The availability on China Unicom. Valid values: 0: Unavailable. 1: Available. When creating a template or sending a digital SMS message, select an available signature whenever possible.
        # - telecomAvailableStatus: The availability on China Telecom. Valid values: 0: Unavailable. 1: Available. When creating a template or sending a digital SMS message, select an available signature whenever possible.
        self.data = data
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values: true: Successful. false: Failed.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data

        if self.message is not None:
            result['Message'] = self.message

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

        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

