# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeMissing(DaraModel):
    def __init__(
        self,
        missing: str = None,
        suggest_material: str = None,
    ):
        # The content not covered in the materials.
        self.missing = missing
        # The suggested supplementary materials.
        self.suggest_material = suggest_material

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.missing is not None:
            result['Missing'] = self.missing

        if self.suggest_material is not None:
            result['SuggestMaterial'] = self.suggest_material

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Missing') is not None:
            self.missing = m.get('Missing')

        if m.get('SuggestMaterial') is not None:
            self.suggest_material = m.get('SuggestMaterial')

        return self

