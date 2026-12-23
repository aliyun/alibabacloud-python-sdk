# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImageModerationRequest(DaraModel):
    def __init__(
        self,
        service: str = None,
        service_parameters: str = None,
    ):
        # The detection types supported by Enhanced Image Moderation. Valid values:
        # - postImageCheckByVL: image moderation service integrating large and small models
        # - postImageCheckByVL_cb: image moderation service integrating large and small models (Global Edition)
        # - adCheckByVL: ad traffic diversion detection service based on large models
        # - baselineCheckByVL: general-purpose image moderation large model service
        # - aigcDetectorFull: AI-generated image detection with implicit identifiers
        # - aigcDetector_ultra: AI-generated image detection (Ultimate Edition)
        self.service = service
        # The parameter set for the content moderation object. The value is a JSON string.
        # - imageUrl: the URL of the object to be moderated. This parameter is required.
        # - dataId: the data ID of the object to be moderated. This parameter is optional.
        # - referer: the Referer request header, which is used in scenarios such as hotlink protection. This parameter is optional.
        self.service_parameters = service_parameters

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.service is not None:
            result['Service'] = self.service

        if self.service_parameters is not None:
            result['ServiceParameters'] = self.service_parameters

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Service') is not None:
            self.service = m.get('Service')

        if m.get('ServiceParameters') is not None:
            self.service_parameters = m.get('ServiceParameters')

        return self

