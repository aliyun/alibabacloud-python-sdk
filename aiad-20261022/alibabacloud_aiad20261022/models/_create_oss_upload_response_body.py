# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateOssUploadResponseBody(DaraModel):
    def __init__(
        self,
        access_key_id: str = None,
        access_key_secret: str = None,
        bucket: str = None,
        endpoint: str = None,
        expiration: str = None,
        object_key: str = None,
        preview_url: str = None,
        region: str = None,
        request_id: str = None,
        security_token: str = None,
        success: bool = None,
        upload_record_id: str = None,
    ):
        # The temporary AccessKey ID for this upload.
        self.access_key_id = access_key_id
        # The temporary AccessKey secret for this upload.
        self.access_key_secret = access_key_secret
        # The destination bucket for this upload.
        self.bucket = bucket
        # The destination OSS endpoint for this upload.
        self.endpoint = endpoint
        # The expiration time of the temporary upload credential.
        self.expiration = expiration
        # The destination object key for this upload.
        self.object_key = object_key
        # The temporary URL for preview. This value may be empty.
        self.preview_url = preview_url
        # The region associated with the temporary credentials. This value may be empty.
        self.region = region
        # The ID of the request.
        # 
        # This parameter is required.
        self.request_id = request_id
        # The security token that is used together with the temporary access key.
        self.security_token = security_token
        # Indicates whether the request was successful. The value is true if the request is successful.
        # 
        # This parameter is required.
        self.success = success
        # The ID of the upload record. You can use this ID to confirm the upload or reference the file.
        self.upload_record_id = upload_record_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_key_id is not None:
            result['AccessKeyId'] = self.access_key_id

        if self.access_key_secret is not None:
            result['AccessKeySecret'] = self.access_key_secret

        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.expiration is not None:
            result['Expiration'] = self.expiration

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.preview_url is not None:
            result['PreviewUrl'] = self.preview_url

        if self.region is not None:
            result['Region'] = self.region

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.success is not None:
            result['Success'] = self.success

        if self.upload_record_id is not None:
            result['UploadRecordId'] = self.upload_record_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessKeyId') is not None:
            self.access_key_id = m.get('AccessKeyId')

        if m.get('AccessKeySecret') is not None:
            self.access_key_secret = m.get('AccessKeySecret')

        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Expiration') is not None:
            self.expiration = m.get('Expiration')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('PreviewUrl') is not None:
            self.preview_url = m.get('PreviewUrl')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('UploadRecordId') is not None:
            self.upload_record_id = m.get('UploadRecordId')

        return self

