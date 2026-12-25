# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImageRemovalProRequest(DaraModel):
    def __init__(
        self,
        async_: bool = None,
        image_url: str = None,
        mode: str = None,
        prompt: str = None,
    ):
        # This parameter is only available for the synchronous API. Specifies whether to invoke the API asynchronously. If this parameter is not specified or is set to false, a synchronous call is made. If this parameter is set to true, an asynchronous call is made.
        self.async_ = async_
        # The URL of the original image. The image must be in JPG, JPEG, PNG, BMP, or WEBP format.   
        # - Synchronous mode: The resolution ranges from 256×256 to 3000×3000 pixels, and the file size is up to 10 MB.   
        # - Asynchronous mode: The resolution is 256×256 pixels or larger, the long side is up to 1920 pixels, the short side is up to 1080 pixels, and the file size is up to 5 MB.
        # 
        # This parameter is required.
        self.image_url = image_url
        # Valid values: lite and plus. Default value: lite. In lite mode, elements in the image are directly removed without user specification. The Prompt parameter is only used in plus mode, where users can specify the image content to protect.
        self.mode = mode
        # In plus mode, this parameter specifies the image content to protect. Example: "Protect the size ruler and size codes, and protect all non-brand logo text on the product."
        self.prompt = prompt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.async_ is not None:
            result['Async'] = self.async_

        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Async') is not None:
            self.async_ = m.get('Async')

        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        return self

