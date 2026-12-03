# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dysmsapi20170525 import models as main_models
from darabonba.model import DaraModel

class GetSmsOcrOssInfoResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        message: str = None,
        model: main_models.GetSmsOcrOssInfoResponseBodyModel = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The access denial details. This field is returned only when the RAM authentication fails.
        self.access_denied_detail = access_denied_detail
        # The request status code.
        # 
        # - OK indicates that the request was successful.
        # 
        # - For other error codes, see [API error codes](https://www.alibabacloud.com/help/en/sms/developer-reference/api-error-codes).
        self.code = code
        # The description of the status code.
        self.message = message
        # The OSS configuration information.
        self.model = model
        # The request ID. Alibaba Cloud generates a unique identifier for each request. You can use the request ID to troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the API call was successful. Valid values:
        # 
        # - true: The call was successful.
        # 
        # - false: The call failed.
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
            temp_model = main_models.GetSmsOcrOssInfoResponseBodyModel()
            self.model = temp_model.from_map(m.get('Model'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetSmsOcrOssInfoResponseBodyModel(DaraModel):
    def __init__(
        self,
        access_key_id: str = None,
        bucket: str = None,
        expire_time: str = None,
        host: str = None,
        policy: str = None,
        signature: str = None,
        start_path: str = None,
    ):
        # The AccessKey ID used for signing.
        self.access_key_id = access_key_id
        # The bucket name.
        self.bucket = bucket
        # The expiration timestamp. Unit: seconds.
        self.expire_time = expire_time
        # The host address.
        self.host = host
        # The signature policy.
        self.policy = policy
        # The signature information calculated based on the AccessKey Secret and Policy. When you call an OSS API operation, OSS verifies this signature to confirm the validity of the request.
        self.signature = signature
        # The policy path.
        self.start_path = start_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_key_id is not None:
            result['AccessKeyId'] = self.access_key_id

        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.host is not None:
            result['Host'] = self.host

        if self.policy is not None:
            result['Policy'] = self.policy

        if self.signature is not None:
            result['Signature'] = self.signature

        if self.start_path is not None:
            result['StartPath'] = self.start_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessKeyId') is not None:
            self.access_key_id = m.get('AccessKeyId')

        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        if m.get('Signature') is not None:
            self.signature = m.get('Signature')

        if m.get('StartPath') is not None:
            self.start_path = m.get('StartPath')

        return self

