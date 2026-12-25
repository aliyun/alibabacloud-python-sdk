# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ProductVideoGenerationShrinkRequest(DaraModel):
    def __init__(
        self,
        aspect_ratio: str = None,
        audio_mode: str = None,
        duration: int = None,
        model: str = None,
        product_images_shrink: str = None,
        product_title: str = None,
        resolution: str = None,
        script: str = None,
    ):
        self.aspect_ratio = aspect_ratio
        self.audio_mode = audio_mode
        self.duration = duration
        self.model = model
        # This parameter is required.
        self.product_images_shrink = product_images_shrink
        # This parameter is required.
        self.product_title = product_title
        self.resolution = resolution
        self.script = script

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aspect_ratio is not None:
            result['aspect_ratio'] = self.aspect_ratio

        if self.audio_mode is not None:
            result['audio_mode'] = self.audio_mode

        if self.duration is not None:
            result['duration'] = self.duration

        if self.model is not None:
            result['model'] = self.model

        if self.product_images_shrink is not None:
            result['product_images'] = self.product_images_shrink

        if self.product_title is not None:
            result['product_title'] = self.product_title

        if self.resolution is not None:
            result['resolution'] = self.resolution

        if self.script is not None:
            result['script'] = self.script

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aspect_ratio') is not None:
            self.aspect_ratio = m.get('aspect_ratio')

        if m.get('audio_mode') is not None:
            self.audio_mode = m.get('audio_mode')

        if m.get('duration') is not None:
            self.duration = m.get('duration')

        if m.get('model') is not None:
            self.model = m.get('model')

        if m.get('product_images') is not None:
            self.product_images_shrink = m.get('product_images')

        if m.get('product_title') is not None:
            self.product_title = m.get('product_title')

        if m.get('resolution') is not None:
            self.resolution = m.get('resolution')

        if m.get('script') is not None:
            self.script = m.get('script')

        return self

