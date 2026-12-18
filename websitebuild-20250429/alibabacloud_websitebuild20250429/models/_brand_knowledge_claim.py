# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeClaim(DaraModel):
    def __init__(
        self,
        claim: str = None,
        excerpt: str = None,
        source_id: str = None,
        source_title: str = None,
    ):
        # The claim in the material.
        self.claim = claim
        # The source text excerpt.
        self.excerpt = excerpt
        # The source material ID.
        self.source_id = source_id
        # The source material name.
        self.source_title = source_title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.claim is not None:
            result['Claim'] = self.claim

        if self.excerpt is not None:
            result['Excerpt'] = self.excerpt

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.source_title is not None:
            result['SourceTitle'] = self.source_title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Claim') is not None:
            self.claim = m.get('Claim')

        if m.get('Excerpt') is not None:
            self.excerpt = m.get('Excerpt')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('SourceTitle') is not None:
            self.source_title = m.get('SourceTitle')

        return self

