# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeSource(DaraModel):
    def __init__(
        self,
        content: str = None,
        content_hash: str = None,
        document_id: str = None,
        source_url: str = None,
    ):
        self.content = content
        self.content_hash = content_hash
        self.document_id = document_id
        self.source_url = source_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.content_hash is not None:
            result['ContentHash'] = self.content_hash

        if self.document_id is not None:
            result['DocumentId'] = self.document_id

        if self.source_url is not None:
            result['SourceUrl'] = self.source_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('ContentHash') is not None:
            self.content_hash = m.get('ContentHash')

        if m.get('DocumentId') is not None:
            self.document_id = m.get('DocumentId')

        if m.get('SourceUrl') is not None:
            self.source_url = m.get('SourceUrl')

        return self

