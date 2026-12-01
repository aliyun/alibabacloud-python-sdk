# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateCustomTemplateRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        subtype: int = None,
        template_config: str = None,
        type: int = None,
    ):
        # The name of the template.
        # 
        # This parameter is required.
        self.name = name
        # The subtype of the template.
        # 
        # Subtypes of transcoding templates:
        # - 1: normal transcoding template (Normal)
        # - 2: audio transcoding template (AudioTranscode)
        # - 3: remuxing (Remux)
        # - 4: Narrow Band HD 1.0 (NarrowBandV1)
        # - 5: Narrow Band HD 2.0 (NarrowBandV2)
        # 
        # Subtypes of snapshot templates:
        # - 1: normal snapshot or static snapshot (Normal)
        # - 2: sprite snapshot (Sprite)
        # - 3: WebVTT snapshot (WebVtt)
        # 
        # Subtypes of AI-based content moderation templates:
        # - 1: video moderation (Video) 
        # - 2: audio moderation (Audio)
        # - 3: image moderation (Image)
        # 
        # Subtypes of AI-based smart erasure templates:
        # - 1: icon erasure (VideoDelogo)
        # - 2: subtitle erasure (VideoDetext)
        self.subtype = subtype
        # The template configuration. For detailed metric description, see [Template parameters](https://help.aliyun.com/document_detail/448291.html).
        # 
        # This parameter is required.
        self.template_config = template_config
        # The templatetype. Valid values:
        # - 1: transcoding template
        # - 2: snapshot template
        # - 3: animated image template
        # - 4: image watermark template
        # - 5: text watermark template
        # - 6: subtitle template
        # - 7: AI-based content moderation
        # - 8: AI-based smart thumbnail
        # - 9: AI-based smart erasure
        # - 10: AI-based DNA template
        # - 11: AI-based label template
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
        if self.name is not None:
            result['Name'] = self.name

        if self.subtype is not None:
            result['Subtype'] = self.subtype

        if self.template_config is not None:
            result['TemplateConfig'] = self.template_config

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Subtype') is not None:
            self.subtype = m.get('Subtype')

        if m.get('TemplateConfig') is not None:
            self.template_config = m.get('TemplateConfig')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

