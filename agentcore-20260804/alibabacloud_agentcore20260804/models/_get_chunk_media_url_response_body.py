# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class GetChunkMediaUrlResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetChunkMediaUrlResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. Returns SUCCESS if the request is successful, or the corresponding error code if the request fails.
        self.code = code
        # The media download information returned when the request is successful, including the signed download URL, URL expiration time, and MIME type of the media file.
        self.data = data
        # The HTTP status code of the request. Returns 200 if the request is successful.
        self.http_status_code = http_status_code
        # The description of the request result. Returns success if the request is successful, or an error message if the request fails.
        self.message = message
        # The unique identifier of the request. Provide this ID when you troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the download URL is successfully obtained. A value of true indicates success, and a value of false indicates failure.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetChunkMediaUrlResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class GetChunkMediaUrlResponseBodyData(DaraModel):
    def __init__(
        self,
        content_type: str = None,
        expires_at: str = None,
        media_url: str = None,
    ):
        # The MIME type of the downloaded file. The value is image/png for images and representative video frames, audio/mp4 for audio clips, and video/mp4 for video clips.
        self.content_type = content_type
        # The expiration time of the download URL in RFC 3339 format. The trailing Z indicates the UTC time zone. The URL is valid for up to 15 minutes from the time it is signed. After the URL expires, call this operation again with a valid mediaToken.
        self.expires_at = expires_at
        # The temporary signed URL of the media file. Send an HTTPS GET request by using the full URL and retain all signature parameters. The bandwidth limit for each download connection is 1 MB/s. Do not publicly share or persistently store this URL.
        self.media_url = media_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.media_url is not None:
            result['mediaUrl'] = self.media_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('mediaUrl') is not None:
            self.media_url = m.get('mediaUrl')

        return self

