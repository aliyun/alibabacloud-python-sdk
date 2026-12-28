# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MatchImageCacheRequest(DaraModel):
    def __init__(
        self,
        image: str = None,
        platform: str = None,
        region_id: str = None,
    ):
        # The name of the container image to be matched.
        # 
        # This parameter is required.
        self.image = image
        # The image platform used to match image caches. Default value: `linux/amd64`.
        self.platform = platform
        # The region ID of the image caches to be matched.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image is not None:
            result['Image'] = self.image

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

