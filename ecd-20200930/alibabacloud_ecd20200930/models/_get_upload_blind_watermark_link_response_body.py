# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetUploadBlindWatermarkLinkResponseBody(DaraModel):
    def __init__(
        self,
        oss_signed_url: str = None,
        request_id: str = None,
    ):
        # The signed Object Storage Service (OSS) URL used to upload the file.
        self.oss_signed_url = oss_signed_url
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.oss_signed_url is not None:
            result['OssSignedUrl'] = self.oss_signed_url

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OssSignedUrl') is not None:
            self.oss_signed_url = m.get('OssSignedUrl')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

