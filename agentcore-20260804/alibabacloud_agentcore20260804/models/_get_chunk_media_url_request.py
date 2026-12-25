# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetChunkMediaUrlRequest(DaraModel):
    def __init__(
        self,
        media_token: str = None,
        media_variant: str = None,
    ):
        # The media access token. Pass the mediaToken returned during chunk retrieval or query exactly as it is. Pass only one non-empty value with a maximum length of 512 characters. The token is valid for 15 minutes. After it expires, retrieve or query the chunk again. Do not pass the chunkToken used for editing chunks.
        # 
        # This parameter is required.
        self.media_token = media_token
        # The media format to download. This parameter is optional. If specified, only one uppercase value is allowed.
        # 
        # - `IMAGE`: Applicable to image chunks. Returns an image by default.
        # - `CLIP`: Applicable to audio and video chunks. Returns an audio or video clip by default.
        # - `FRAME`: Applicable only to video chunks with representative frames. Returns a representative frame image, which may not correspond to the exact timestamp of the search hit.
        # 
        # If the specified media format does not match the chunk type, or if no representative frame is available for the video clip when `FRAME` is requested, the operation returns `404 Resource.NotFound`.
        self.media_variant = media_variant

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media_token is not None:
            result['mediaToken'] = self.media_token

        if self.media_variant is not None:
            result['mediaVariant'] = self.media_variant

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mediaToken') is not None:
            self.media_token = m.get('mediaToken')

        if m.get('mediaVariant') is not None:
            self.media_variant = m.get('mediaVariant')

        return self

