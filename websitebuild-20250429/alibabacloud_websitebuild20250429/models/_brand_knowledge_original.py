# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeOriginal(DaraModel):
    def __init__(
        self,
        download_url: str = None,
        expires_at: int = None,
    ):
        # The temporary download URL used to access the original document.
        self.download_url = download_url
        # The expiration time of the temporary link, represented as a UNIX timestamp in milliseconds.
        self.expires_at = expires_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        return self

