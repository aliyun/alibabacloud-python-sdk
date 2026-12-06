# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeProfileEvidence(DaraModel):
    def __init__(
        self,
        excerpt: str = None,
        field: str = None,
        page_id: str = None,
        url: str = None,
    ):
        # The excerpt from the original text used to support brand analysis.
        self.excerpt = excerpt
        # The brand profile field corresponding to the evidence.
        self.field = field
        # The ID of the web page in the collection batch.
        self.page_id = page_id
        # The original web address.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.excerpt is not None:
            result['Excerpt'] = self.excerpt

        if self.field is not None:
            result['Field'] = self.field

        if self.page_id is not None:
            result['PageId'] = self.page_id

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Excerpt') is not None:
            self.excerpt = m.get('Excerpt')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('PageId') is not None:
            self.page_id = m.get('PageId')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

