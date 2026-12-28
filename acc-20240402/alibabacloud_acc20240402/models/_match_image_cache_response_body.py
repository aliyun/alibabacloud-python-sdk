# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MatchImageCacheResponseBody(DaraModel):
    def __init__(
        self,
        image: str = None,
        image_cache_id: str = None,
        request_id: str = None,
        size: int = None,
    ):
        # The name of the container image in the matched image cache.
        self.image = image
        # The ID of the matched image cache.
        self.image_cache_id = image_cache_id
        # The ID of the request.
        self.request_id = request_id
        # The size of the matched image cache. Unit: GiB.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image is not None:
            result['Image'] = self.image

        if self.image_cache_id is not None:
            result['ImageCacheId'] = self.image_cache_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('ImageCacheId') is not None:
            self.image_cache_id = m.get('ImageCacheId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

