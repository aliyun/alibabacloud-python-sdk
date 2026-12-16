# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RetrieveKnowledgePointsShrinkRequest(DaraModel):
    def __init__(
        self,
        focus_objects_shrink: str = None,
        knowledge_base_ids_shrink: str = None,
        knowledge_point_types_shrink: str = None,
        max_results: int = None,
        query: str = None,
    ):
        # The graph objects to focus the search on. You can specify up to 2 unique objects. The objects must be within the current authorized search scope and do not expand permissions.
        self.focus_objects_shrink = focus_objects_shrink
        # The list of knowledge base IDs to search. Specify 1 to 50 unique IDs. If omitted, the service discovers knowledge bases that the caller is authorized to access. If specified, the service checks access to each knowledge base. The entire request fails if the caller lacks access to any of them.
        self.knowledge_base_ids_shrink = knowledge_base_ids_shrink
        # The types of knowledge points to include in the search. Specify 1 to 3 distinct types: `GRAPH` (knowledge graph), `WIKI` (wiki page), or `KNOWLEDGE_CONTENT` (knowledge content). If omitted, no type filter is applied. If you specify `FocusObjects`, the list must include `GRAPH`. The service returns results for a selected type only if it finds relevant matches of that type.
        self.knowledge_point_types_shrink = knowledge_point_types_shrink
        # The maximum number of hits across all knowledge bases combined. Default value: 10. Valid values: 1 to 50. This is not a quota per knowledge base, nor is it a page size.
        self.max_results = max_results
        # The natural language question. After trimming leading and trailing whitespace, the question must be non-empty and contain no more than 256 Unicode code points.
        # 
        # This parameter is required.
        self.query = query

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.focus_objects_shrink is not None:
            result['FocusObjects'] = self.focus_objects_shrink

        if self.knowledge_base_ids_shrink is not None:
            result['KnowledgeBaseIds'] = self.knowledge_base_ids_shrink

        if self.knowledge_point_types_shrink is not None:
            result['KnowledgePointTypes'] = self.knowledge_point_types_shrink

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.query is not None:
            result['Query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FocusObjects') is not None:
            self.focus_objects_shrink = m.get('FocusObjects')

        if m.get('KnowledgeBaseIds') is not None:
            self.knowledge_base_ids_shrink = m.get('KnowledgeBaseIds')

        if m.get('KnowledgePointTypes') is not None:
            self.knowledge_point_types_shrink = m.get('KnowledgePointTypes')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        return self

