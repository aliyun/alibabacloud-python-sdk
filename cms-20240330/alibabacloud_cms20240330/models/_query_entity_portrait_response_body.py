# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class QueryEntityPortraitResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.QueryEntityPortraitResponseBodyItems] = None,
        raw_chunks: Dict[str, Any] = None,
        source_facts: Dict[str, Any] = None,
        workspace: str = None,
    ):
        # The evidence.
        self.items = items
        # The raw evidence chunks. This field is empty if needRawEvidence is set to false.
        self.raw_chunks = raw_chunks
        # The source facts corresponding to the evidence.
        self.source_facts = source_facts
        # The workspace.
        self.workspace = workspace

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.raw_chunks is not None:
            result['rawChunks'] = self.raw_chunks

        if self.source_facts is not None:
            result['sourceFacts'] = self.source_facts

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.QueryEntityPortraitResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('rawChunks') is not None:
            self.raw_chunks = m.get('rawChunks')

        if m.get('sourceFacts') is not None:
            self.source_facts = m.get('sourceFacts')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class QueryEntityPortraitResponseBodyItems(DaraModel):
    def __init__(
        self,
        entities: List[str] = None,
        fact_type: str = None,
        id: str = None,
        tags: List[str] = None,
        text: str = None,
        timestamp: str = None,
    ):
        # The related entities.
        self.entities = entities
        # The fact type. This value is null if the evidence has no type.
        self.fact_type = fact_type
        # The evidence ID.
        self.id = id
        # The tags.
        self.tags = tags
        # The evidence text.
        self.text = text
        # The fact time in ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ). This value is null if the evidence has no time.
        self.timestamp = timestamp

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entities is not None:
            result['entities'] = self.entities

        if self.fact_type is not None:
            result['factType'] = self.fact_type

        if self.id is not None:
            result['id'] = self.id

        if self.tags is not None:
            result['tags'] = self.tags

        if self.text is not None:
            result['text'] = self.text

        if self.timestamp is not None:
            result['timestamp'] = self.timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entities') is not None:
            self.entities = m.get('entities')

        if m.get('factType') is not None:
            self.fact_type = m.get('factType')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('text') is not None:
            self.text = m.get('text')

        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')

        return self

