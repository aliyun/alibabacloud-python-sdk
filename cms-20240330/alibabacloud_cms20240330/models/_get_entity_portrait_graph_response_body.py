# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetEntityPortraitGraphResponseBody(DaraModel):
    def __init__(
        self,
        edges: List[main_models.GetEntityPortraitGraphResponseBodyEdges] = None,
        limit: int = None,
        nodes: List[main_models.GetEntityPortraitGraphResponseBodyNodes] = None,
        total: int = None,
        workspace: str = None,
    ):
        # The edges between facts. These edges connect only the nodes returned in the current request.
        self.edges = edges
        # The actual maximum number of nodes returned in the current request.
        self.limit = limit
        # The fact nodes.
        self.nodes = nodes
        # The total number of facts that match the filter conditions.
        self.total = total
        # The workspace.
        self.workspace = workspace

    def validate(self):
        if self.edges:
            for v1 in self.edges:
                 if v1:
                    v1.validate()
        if self.nodes:
            for v1 in self.nodes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['edges'] = []
        if self.edges is not None:
            for k1 in self.edges:
                result['edges'].append(k1.to_map() if k1 else None)

        if self.limit is not None:
            result['limit'] = self.limit

        result['nodes'] = []
        if self.nodes is not None:
            for k1 in self.nodes:
                result['nodes'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['total'] = self.total

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.edges = []
        if m.get('edges') is not None:
            for k1 in m.get('edges'):
                temp_model = main_models.GetEntityPortraitGraphResponseBodyEdges()
                self.edges.append(temp_model.from_map(k1))

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        self.nodes = []
        if m.get('nodes') is not None:
            for k1 in m.get('nodes'):
                temp_model = main_models.GetEntityPortraitGraphResponseBodyNodes()
                self.nodes.append(temp_model.from_map(k1))

        if m.get('total') is not None:
            self.total = m.get('total')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class GetEntityPortraitGraphResponseBodyNodes(DaraModel):
    def __init__(
        self,
        context: str = None,
        created_at: str = None,
        entities: str = None,
        event_date: str = None,
        fact_type: str = None,
        id: str = None,
        label: str = None,
        mentioned_at: str = None,
        occurred_end: str = None,
        occurred_start: str = None,
        tags: List[str] = None,
        text: str = None,
    ):
        # The context.
        self.context = context
        # The time when the fact was written in the ISO 8601 UTC format (YYYY-MM-DDTHH:mm:ssZ). This value is null if the write time is not available.
        self.created_at = created_at
        # The entities.
        self.entities = entities
        # The event date of the fact in the YYYY-MM-DD HH:mm format. This value is null if the event date is not available.
        self.event_date = event_date
        # The fact type. This value is null if the node does not have a type.
        self.fact_type = fact_type
        # The node ID.
        self.id = id
        # The node label.
        self.label = label
        # The time when the fact was mentioned. This value is null if the mention time is not available.
        self.mentioned_at = mentioned_at
        # The time when the fact occurrence ended. This value is null if the end time is not available.
        self.occurred_end = occurred_end
        # The time when the fact occurred. This value is null if the occurrence time is not available.
        self.occurred_start = occurred_start
        # The tags.
        self.tags = tags
        # The fact text.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context is not None:
            result['context'] = self.context

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.entities is not None:
            result['entities'] = self.entities

        if self.event_date is not None:
            result['eventDate'] = self.event_date

        if self.fact_type is not None:
            result['factType'] = self.fact_type

        if self.id is not None:
            result['id'] = self.id

        if self.label is not None:
            result['label'] = self.label

        if self.mentioned_at is not None:
            result['mentionedAt'] = self.mentioned_at

        if self.occurred_end is not None:
            result['occurredEnd'] = self.occurred_end

        if self.occurred_start is not None:
            result['occurredStart'] = self.occurred_start

        if self.tags is not None:
            result['tags'] = self.tags

        if self.text is not None:
            result['text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('context') is not None:
            self.context = m.get('context')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('entities') is not None:
            self.entities = m.get('entities')

        if m.get('eventDate') is not None:
            self.event_date = m.get('eventDate')

        if m.get('factType') is not None:
            self.fact_type = m.get('factType')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('mentionedAt') is not None:
            self.mentioned_at = m.get('mentionedAt')

        if m.get('occurredEnd') is not None:
            self.occurred_end = m.get('occurredEnd')

        if m.get('occurredStart') is not None:
            self.occurred_start = m.get('occurredStart')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('text') is not None:
            self.text = m.get('text')

        return self

class GetEntityPortraitGraphResponseBodyEdges(DaraModel):
    def __init__(
        self,
        entity_name: str = None,
        id: str = None,
        link_type: str = None,
        source: str = None,
        target: str = None,
        weight: float = None,
    ):
        # The name of the entity on the relationship.
        self.entity_name = entity_name
        # The edge ID.
        self.id = id
        # The relationship type.
        self.link_type = link_type
        # The source node.
        self.source = source
        # The target node.
        self.target = target
        # The relationship weight.
        self.weight = weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.entity_name is not None:
            result['entityName'] = self.entity_name

        if self.id is not None:
            result['id'] = self.id

        if self.link_type is not None:
            result['linkType'] = self.link_type

        if self.source is not None:
            result['source'] = self.source

        if self.target is not None:
            result['target'] = self.target

        if self.weight is not None:
            result['weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('entityName') is not None:
            self.entity_name = m.get('entityName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('linkType') is not None:
            self.link_type = m.get('linkType')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('target') is not None:
            self.target = m.get('target')

        if m.get('weight') is not None:
            self.weight = m.get('weight')

        return self

