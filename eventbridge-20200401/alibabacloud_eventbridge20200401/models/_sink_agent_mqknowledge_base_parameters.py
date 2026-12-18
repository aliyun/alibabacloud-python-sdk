# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SinkAgentMQKnowledgeBaseParameters(DaraModel):
    def __init__(
        self,
        catalog: str = None,
        knowledge_base_id: str = None,
        knowledge_base_name: str = None,
        namespace: str = None,
        role_name: str = None,
    ):
        # The AgentMQ data catalog to which the destination knowledge base belongs.
        # 
        # This parameter is required.
        self.catalog = catalog
        # The knowledge base ID returned by AgentMQ, which must correspond to the specified catalog, namespace, and knowledge base name.
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # The name of the AgentMQ knowledge base in the specified namespace.
        # 
        # This parameter is required.
        self.knowledge_base_name = knowledge_base_name
        # The namespace to which the destination knowledge base belongs.
        # 
        # This parameter is required.
        self.namespace = namespace
        # The name of the RAM role that authorizes EventBridge to write to the destination knowledge base.
        # 
        # This parameter is required.
        self.role_name = role_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog is not None:
            result['Catalog'] = self.catalog

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.knowledge_base_name is not None:
            result['KnowledgeBaseName'] = self.knowledge_base_name

        if self.namespace is not None:
            result['Namespace'] = self.namespace

        if self.role_name is not None:
            result['RoleName'] = self.role_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Catalog') is not None:
            self.catalog = m.get('Catalog')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('KnowledgeBaseName') is not None:
            self.knowledge_base_name = m.get('KnowledgeBaseName')

        if m.get('Namespace') is not None:
            self.namespace = m.get('Namespace')

        if m.get('RoleName') is not None:
            self.role_name = m.get('RoleName')

        return self

