# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeGaps(DaraModel):
    def __init__(
        self,
        conflicts: List[main_models.BrandKnowledgeConflict] = None,
        missing: List[main_models.BrandKnowledgeMissing] = None,
    ):
        # The material conflicts.
        self.conflicts = conflicts
        # The missing materials.
        self.missing = missing

    def validate(self):
        if self.conflicts:
            for v1 in self.conflicts:
                 if v1:
                    v1.validate()
        if self.missing:
            for v1 in self.missing:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Conflicts'] = []
        if self.conflicts is not None:
            for k1 in self.conflicts:
                result['Conflicts'].append(k1.to_map() if k1 else None)

        result['Missing'] = []
        if self.missing is not None:
            for k1 in self.missing:
                result['Missing'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.conflicts = []
        if m.get('Conflicts') is not None:
            for k1 in m.get('Conflicts'):
                temp_model = main_models.BrandKnowledgeConflict()
                self.conflicts.append(temp_model.from_map(k1))

        self.missing = []
        if m.get('Missing') is not None:
            for k1 in m.get('Missing'):
                temp_model = main_models.BrandKnowledgeMissing()
                self.missing.append(temp_model.from_map(k1))

        return self

