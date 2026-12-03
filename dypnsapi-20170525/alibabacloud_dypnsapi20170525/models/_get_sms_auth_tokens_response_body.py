# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class GetSmsAuthTokensResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetSmsAuthTokensResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The request status code.
        # 
        # - A value of OK indicates that the request is successful.
        # 
        # - For other error codes, see [Server API response codes](https://help.aliyun.com/document_detail/85198.html).
        self.code = code
        # The struct.
        self.data = data
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetSmsAuthTokensResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetSmsAuthTokensResponseBodyData(DaraModel):
    def __init__(
        self,
        biz_token: str = None,
        expire_time: int = None,
        sts_access_key_id: str = None,
        sts_access_key_secret: str = None,
        sts_token: str = None,
    ):
        # The business token.
        self.biz_token = biz_token
        # The expiration time. The value is a timestamp.
        self.expire_time = expire_time
        # The access key ID.
        self.sts_access_key_id = sts_access_key_id
        # The access key secret.
        self.sts_access_key_secret = sts_access_key_secret
        # The security token.
        self.sts_token = sts_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_token is not None:
            result['BizToken'] = self.biz_token

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.sts_access_key_id is not None:
            result['StsAccessKeyId'] = self.sts_access_key_id

        if self.sts_access_key_secret is not None:
            result['StsAccessKeySecret'] = self.sts_access_key_secret

        if self.sts_token is not None:
            result['StsToken'] = self.sts_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizToken') is not None:
            self.biz_token = m.get('BizToken')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('StsAccessKeyId') is not None:
            self.sts_access_key_id = m.get('StsAccessKeyId')

        if m.get('StsAccessKeySecret') is not None:
            self.sts_access_key_secret = m.get('StsAccessKeySecret')

        if m.get('StsToken') is not None:
            self.sts_token = m.get('StsToken')

        return self

