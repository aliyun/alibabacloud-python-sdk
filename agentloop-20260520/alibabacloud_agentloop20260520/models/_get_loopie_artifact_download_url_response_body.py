# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetLoopieArtifactDownloadUrlResponseBody(DaraModel):
    def __init__(
        self,
        expire: int = None,
        request_id: str = None,
        url: str = None,
    ):
        # The expiration time of the download URL. The value is a UNIX timestamp in seconds.
        self.expire = expire
        # The unique identifier of the request, which is used for troubleshooting.
        self.request_id = request_id
        # The signed temporary download URL. Use the URL within its validity period and keep it secure to prevent leakage.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expire is not None:
            result['expire'] = self.expire

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expire') is not None:
            self.expire = m.get('expire')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

