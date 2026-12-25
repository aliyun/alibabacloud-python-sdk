# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class VacancyDetectionSyncRequest(DaraModel):
    def __init__(
        self,
        image: str = None,
        type: str = None,
    ):
        # The image to be detected. Only HTTPS image URLs that are publicly accessible are supported.
        # 
        # This parameter is required.
        self.image = image
        # The image input type.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image is not None:
            result['Image'] = self.image

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

