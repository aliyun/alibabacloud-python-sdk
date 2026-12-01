# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCustomTemplatesRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        order_by: str = None,
        page_number: int = None,
        page_size: int = None,
        subtype: str = None,
        template_id: str = None,
        type: str = None,
    ):
        # The template name.
        self.name = name
        # The sort order. Valid values:
        # - CreateTimeDesc: Sorts by creation time in descending order.
        # - CreateTimeAsc: Sorts by creation time in ascending order.
        self.order_by = order_by
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The template subtype ID. Valid values:
        # - Subtypes for transcode templates:
        #     - 1: Normal transcode template (Normal).
        #     - 2: Audio transcode template (AudioTranscode).
        #     - 3: Remux (Remux).
        #     - 4: Narrowband HD 1.0 (NarrowBandV1).
        #     - 5: Narrowband HD 2.0 (NarrowBandV2).
        # - Subtypes for snapshot templates:
        #     - 1: Normal snapshot or static snapshot (Normal).
        #     - 2: Sprite snapshot (Sprite).
        #     - 3: WebVTT snapshot (WebVtt).
        # - Subtypes for AI content moderation templates:
        #     - 1: Video moderation (Video).
        #     - 2: Audio moderation (Audio).
        #     - 3: Image moderation (Image).
        # - Subtypes for AI intelligent erasure templates:
        #     - 1: Logo erasure (VideoDelogo).
        #     - 2: Subtitle erasure (VideoDetext).
        self.subtype = subtype
        # The template ID.
        self.template_id = template_id
        # The templatetype. Separate multiple values with commas. Valid values:
        # - 1: Transcode template.
        # - 2: Snapshot template.
        # - 3: Animated image template.
        # - 4: Image watermark template.
        # - 5: Text watermark template.
        # - 6: Subtitle template.
        # - 7: AI content moderation.
        # - 8: AI intelligent cover.
        # - 9: AI intelligent erasure.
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

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.subtype is not None:
            result['Subtype'] = self.subtype

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Subtype') is not None:
            self.subtype = m.get('Subtype')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

