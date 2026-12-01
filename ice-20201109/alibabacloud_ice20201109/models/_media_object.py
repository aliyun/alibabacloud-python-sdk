# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MediaObject(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
    ):
        # The file media asset.
        # - If Type is OSS, Media is a URL and supports the OSS and HTTP protocols.     
        # - If Type is Media, Media is a media asset ID.
        self.media = media
        # The input type. Valid values:
        # - OSS: Alibaba Cloud OSS file 
        # - Media: Media asset
        # - ExternalURL: External URL, not currently publicly supported
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

