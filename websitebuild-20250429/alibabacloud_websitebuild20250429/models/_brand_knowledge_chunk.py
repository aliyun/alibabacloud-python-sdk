# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeChunk(DaraModel):
    def __init__(
        self,
        chunk_id: str = None,
        content: str = None,
        hierarchical_title: str = None,
        page_number: int = None,
    ):
        # The knowledge base chunk ID.
        self.chunk_id = chunk_id
        # The extracted or parsed content.
        self.content = content
        # The hierarchical title of the chunk in the original document.
        self.hierarchical_title = hierarchical_title
        # The page number of the chunk in the source document.
        self.page_number = page_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chunk_id is not None:
            result['ChunkId'] = self.chunk_id

        if self.content is not None:
            result['Content'] = self.content

        if self.hierarchical_title is not None:
            result['HierarchicalTitle'] = self.hierarchical_title

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChunkId') is not None:
            self.chunk_id = m.get('ChunkId')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('HierarchicalTitle') is not None:
            self.hierarchical_title = m.get('HierarchicalTitle')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        return self

