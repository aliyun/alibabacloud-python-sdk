# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ImageRemovalProAsyncRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        image_url: str = None,
        mode: str = None,
        prompt: str = None,
    ):
        # The business order ID of the caller. It is recorded upon acceptance and returned as is when querying the asynchronous task result.
        self.biz_id = biz_id
        # The URL of the original image. The image must be in JPG, JPEG, PNG, BMP, or WEBP format. The resolution must be between 256×256 and 3000×3000 pixels, and the file size must be less than or equal to 10 MB.
        # 
        # This parameter is required.
        self.image_url = image_url
        # The erasure mode. Valid values: lite and plus. The lite value uses the original intelligent erasure pipeline, and the plus value uses Vidu 2.5. If this parameter is not passed, is null, or is an empty string, the default value is lite.
        self.mode = mode
        # The content in the image that needs to be protected. The maximum length is 200 characters. This parameter takes effect only in plus mode. You do not need to enter a complete erasure prompt. If this parameter is not passed, is null, or is an empty string, no user protection requirements are added.
        self.prompt = prompt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        return self

