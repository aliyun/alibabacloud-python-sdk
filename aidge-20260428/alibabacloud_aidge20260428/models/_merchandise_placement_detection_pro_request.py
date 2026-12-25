# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MerchandisePlacementDetectionProRequest(DaraModel):
    def __init__(
        self,
        image_url: str = None,
        rag_id: str = None,
        rule: str = None,
        top_k: int = None,
        type: str = None,
    ):
        # The HTTPS URL of the display image to be detected.
        # 
        # This parameter is required.
        self.image_url = image_url
        self.rag_id = rag_id
        # The detection rule. If this parameter is not empty, it takes precedence as the model prompt.
        self.rule = rule
        self.top_k = top_k
        # The product type. If the Rule parameter is empty, you must set this parameter to Genki Forest.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.image_url is not None:
            result['ImageUrl'] = self.image_url

        if self.rag_id is not None:
            result['RagId'] = self.rag_id

        if self.rule is not None:
            result['Rule'] = self.rule

        if self.top_k is not None:
            result['TopK'] = self.top_k

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ImageUrl') is not None:
            self.image_url = m.get('ImageUrl')

        if m.get('RagId') is not None:
            self.rag_id = m.get('RagId')

        if m.get('Rule') is not None:
            self.rule = m.get('Rule')

        if m.get('TopK') is not None:
            self.top_k = m.get('TopK')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

