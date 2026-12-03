# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class GetAuthTokenResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        token_info: main_models.GetAuthTokenResponseBodyTokenInfo = None,
    ):
        # The status code.
        # 
        # - A value of OK indicates that the request is successful.
        # 
        # - For other error codes, see [Server API response codes](https://help.aliyun.com/document_detail/85198.html).
        self.code = code
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The struct.
        self.token_info = token_info

    def validate(self):
        if self.token_info:
            self.token_info.validate()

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

        if self.token_info is not None:
            result['TokenInfo'] = self.token_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TokenInfo') is not None:
            temp_model = main_models.GetAuthTokenResponseBodyTokenInfo()
            self.token_info = temp_model.from_map(m.get('TokenInfo'))

        return self

class GetAuthTokenResponseBodyTokenInfo(DaraModel):
    def __init__(
        self,
        access_token: str = None,
        jwt_token: str = None,
    ):
        # The business authentication token.
        # 
        # > The AccessToken is valid for 10 minutes and can be reused within the validity period.
        self.access_token = access_token
        # The API authentication token.
        # 
        # > The JwtToken is valid for 1 hour and can be reused within the validity period.
        self.jwt_token = jwt_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_token is not None:
            result['AccessToken'] = self.access_token

        if self.jwt_token is not None:
            result['JwtToken'] = self.jwt_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessToken') is not None:
            self.access_token = m.get('AccessToken')

        if m.get('JwtToken') is not None:
            self.jwt_token = m.get('JwtToken')

        return self

