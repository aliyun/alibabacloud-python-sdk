# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitStoryboardMaterialGenerateRequest(DaraModel):
    def __init__(
        self,
        generate_type: str = None,
        material_ids: str = None,
        storyboard_id: str = None,
    ):
        # The generation type.
        self.generate_type = generate_type
        # The list of target material IDs in the form of a JSON array string. All specified IDs must exist in the materials[] array of the storyboard. Only materials whose sourceType is ai_generated and that have a description or prompt can be submitted. Materials of the asset type are rejected. The operation is idempotent per object: materials that are already being generated are not resubmitted.
        self.material_ids = material_ids
        # The storyboard ID.
        self.storyboard_id = storyboard_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.generate_type is not None:
            result['GenerateType'] = self.generate_type

        if self.material_ids is not None:
            result['MaterialIds'] = self.material_ids

        if self.storyboard_id is not None:
            result['StoryboardId'] = self.storyboard_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GenerateType') is not None:
            self.generate_type = m.get('GenerateType')

        if m.get('MaterialIds') is not None:
            self.material_ids = m.get('MaterialIds')

        if m.get('StoryboardId') is not None:
            self.storyboard_id = m.get('StoryboardId')

        return self

