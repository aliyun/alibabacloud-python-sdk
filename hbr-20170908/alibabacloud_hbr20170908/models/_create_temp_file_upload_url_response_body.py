# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateTempFileUploadUrlResponseBody(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        code: str = None,
        endpoint: str = None,
        expire_time: int = None,
        message: str = None,
        oss_access_key_id: str = None,
        policy: str = None,
        request_id: str = None,
        signature: str = None,
        success: bool = None,
        temp_file_key: str = None,
    ):
        # The name of the OSS bucket used to upload the file.
        self.bucket_name = bucket_name
        # The return code. A value of 200 indicates success.
        self.code = code
        # The OSS endpoint used to upload the file to OSS.
        self.endpoint = endpoint
        # The expiration time of the signature used to upload the file to OSS. The value is a UNIX timestamp in seconds.
        self.expire_time = expire_time
        # The return message. A value of successful is returned for a successful request, and the corresponding error message is returned for a failed request.
        self.message = message
        # The AccessKey ID used to upload the file to OSS.
        self.oss_access_key_id = oss_access_key_id
        # The policy used to upload the file to OSS.
        self.policy = policy
        # The request ID.
        self.request_id = request_id
        # The signature used to upload the file to OSS.
        self.signature = signature
        # Indicates whether the request is successful. Valid values:
        # 
        # - true: Successful.
        # - false: Failed.
        self.success = success
        # The key used to upload the file to OSS.
        self.temp_file_key = temp_file_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.code is not None:
            result['Code'] = self.code

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.message is not None:
            result['Message'] = self.message

        if self.oss_access_key_id is not None:
            result['OssAccessKeyId'] = self.oss_access_key_id

        if self.policy is not None:
            result['Policy'] = self.policy

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.signature is not None:
            result['Signature'] = self.signature

        if self.success is not None:
            result['Success'] = self.success

        if self.temp_file_key is not None:
            result['TempFileKey'] = self.temp_file_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('OssAccessKeyId') is not None:
            self.oss_access_key_id = m.get('OssAccessKeyId')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Signature') is not None:
            self.signature = m.get('Signature')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TempFileKey') is not None:
            self.temp_file_key = m.get('TempFileKey')

        return self

