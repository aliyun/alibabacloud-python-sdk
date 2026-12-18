# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class BrandKnowledgeConflict(DaraModel):
    def __init__(
        self,
        a: main_models.BrandKnowledgeClaim = None,
        b: main_models.BrandKnowledgeClaim = None,
        topic: str = None,
    ):
        # The statement in the first material.
        self.a = a
        # The statement in the second material.
        self.b = b
        # The conflicting item.
        self.topic = topic

    def validate(self):
        if self.a:
            self.a.validate()
        if self.b:
            self.b.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.a is not None:
            result['A'] = self.a.to_map()

        if self.b is not None:
            result['B'] = self.b.to_map()

        if self.topic is not None:
            result['Topic'] = self.topic

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('A') is not None:
            temp_model = main_models.BrandKnowledgeClaim()
            self.a = temp_model.from_map(m.get('A'))

        if m.get('B') is not None:
            temp_model = main_models.BrandKnowledgeClaim()
            self.b = temp_model.from_map(m.get('B'))

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        return self

