# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class QueryDataAnalysisGraphRequest(DaraModel):
    def __init__(
        self,
        datasource_id: str = None,
        datasource_name: str = None,
        datasource_type: str = None,
        direction: str = None,
        domain: str = None,
        domain_roots_only: bool = None,
        hops: int = None,
        key: str = None,
        label: str = None,
        limit: int = None,
        match_mode: str = None,
        max_edges: int = None,
        max_nodes: int = None,
        max_task_roots: int = None,
        operation: str = None,
        page: int = None,
        query: str = None,
        relation_type: str = None,
        scope: List[str] = None,
        size: int = None,
        skeleton: bool = None,
        source_key: str = None,
        target_key: str = None,
        task_roots: bool = None,
        usage_filter: bool = None,
        view: str = None,
        zone: str = None,
        zone_mode: str = None,
    ):
        # The data source ID. The value must be 1 to 256 characters in length. This parameter is required for full graph queries. For incremental operations, only the global and datasources operations support this parameter.
        self.datasource_id = datasource_id
        # The data source name filter. The value can be up to 500 characters in length. This parameter is used for the datasources operation.
        self.datasource_name = datasource_name
        # The data source type filter. The value can be up to 128 characters in length. This parameter is used for the datasources operation.
        self.datasource_type = datasource_type
        # The expansion direction. Valid values: in (inbound edge), out (outbound edge, default value), up (upward), and down (downward). This parameter is used for the expandLayer operation.
        self.direction = direction
        # The business domain name. The value can be up to 500 characters in length. This parameter is required for the domain operation.
        self.domain = domain
        # Specifies whether to return only the root nodes of the business domain. Valid values: true and false. The default value for full graph queries is false.
        self.domain_roots_only = domain_roots_only
        # The number of hops for subgraph expansion. Valid values: 1 to 3. Default value: 1. This parameter is used for the searchSubgraph operation.
        self.hops = hops
        # The node key. The value can be up to 2,000 characters in length. This parameter is required for the node, crossGraph, expandNode, and expandLayer operations.
        self.key = key
        # The node label filter. The value must be 1 to 128 characters in length. This parameter is used for the expandNode operation.
        self.label = label
        # The maximum number of entries to return. Valid values: 1 to 2000. The limit varies by operation: the maximum value for the search operation is 100 (default value: 100), the maximum value for the searchSubgraph operation is 200 (default value: 100), the maximum value for the crossGraph operation is 500 (default value: 500), and the default value for the expandNode and expandLayer operations is 500.
        self.limit = limit
        # The match mode. Valid values: exact (exact match, default value) and fuzzy (fuzzy match). This parameter is used for the searchSubgraph operation.
        self.match_mode = match_mode
        # The maximum number of edges to return. Valid values: 1 to 20000. The default value for full graph queries is 3000.
        self.max_edges = max_edges
        # The maximum number of nodes to return. Valid values: 1 to 50000. The default value for full graph queries is 800. For the domain operation, the maximum value is 2000, and the default value is 1000.
        self.max_nodes = max_nodes
        # The maximum number of task root nodes. Valid values: 0 to 200. Default value: 40.
        self.max_task_roots = max_task_roots
        # The type of the incremental graph operation. Valid values: global (global graph), domain (business domain graph), expandNode (expand node), expandLayer (expand by layer), search (search node), searchSubgraph (search subgraph), node (node details), crossGraph (cross-graph association), edge (edge details), schema (graph schema), domains (business domain list), and datasources (data source directory). If this parameter is not specified, the request is processed as a full graph query.
        self.operation = operation
        # The page number. Valid values: 1 to 10000. Default value: 1. This parameter is used for the datasources operation.
        self.page = page
        # The search keyword. The value can be up to 500 characters in length. This parameter is required for the search and searchSubgraph operations.
        self.query = query
        # The relationship type. The value can be up to 128 characters in length. It must start with a letter and can contain letters, digits, and underscores. This parameter is required for the edge operation.
        self.relation_type = relation_type
        # The search partition scope. Valid values: metadata (metadata), trace (trace), and knowledge (knowledge). You can specify up to three items. This parameter is used for the searchSubgraph operation. If this parameter is not specified, all partitions are used by default for the own view, and the metadata partition is used by default for the global view.
        self.scope = scope
        # The number of entries per page. Valid values: 1 to 1000. Default value: 100. This parameter is used for the datasources operation.
        self.size = size
        # Specifies whether to return only the skeleton graph. Valid values: true and false. The default value for full graph queries is false.
        self.skeleton = skeleton
        # The source node key of the edge. The value can be up to 2,000 characters in length. This parameter is required for the edge operation.
        self.source_key = source_key
        # The target node key of the edge. The value can be up to 2,000 characters in length. This parameter is required for the edge operation.
        self.target_key = target_key
        # Specifies whether to return the task root nodes. Valid values: true and false. The default value for full graph queries is true.
        self.task_roots = task_roots
        # Specifies whether to enable usage filtering. Valid values: true and false. This parameter is used for the global operation.
        self.usage_filter = usage_filter
        # The visible scope of the graph. Valid values: global (global view, default value) and own (graph visible only to the current account).
        self.view = view
        # The partition filter. Valid values: metadata (metadata), trace (trace), and knowledge (knowledge). This parameter is used for the expandNode operation.
        self.zone = zone
        # The partition mode. Valid values: all (all partitions, default value), metadata (metadata), trace (trace), and knowledge (knowledge). This parameter is used for full graph queries and the global operation.
        self.zone_mode = zone_mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.datasource_id is not None:
            result['datasourceId'] = self.datasource_id

        if self.datasource_name is not None:
            result['datasourceName'] = self.datasource_name

        if self.datasource_type is not None:
            result['datasourceType'] = self.datasource_type

        if self.direction is not None:
            result['direction'] = self.direction

        if self.domain is not None:
            result['domain'] = self.domain

        if self.domain_roots_only is not None:
            result['domainRootsOnly'] = self.domain_roots_only

        if self.hops is not None:
            result['hops'] = self.hops

        if self.key is not None:
            result['key'] = self.key

        if self.label is not None:
            result['label'] = self.label

        if self.limit is not None:
            result['limit'] = self.limit

        if self.match_mode is not None:
            result['matchMode'] = self.match_mode

        if self.max_edges is not None:
            result['maxEdges'] = self.max_edges

        if self.max_nodes is not None:
            result['maxNodes'] = self.max_nodes

        if self.max_task_roots is not None:
            result['maxTaskRoots'] = self.max_task_roots

        if self.operation is not None:
            result['operation'] = self.operation

        if self.page is not None:
            result['page'] = self.page

        if self.query is not None:
            result['query'] = self.query

        if self.relation_type is not None:
            result['relationType'] = self.relation_type

        if self.scope is not None:
            result['scope'] = self.scope

        if self.size is not None:
            result['size'] = self.size

        if self.skeleton is not None:
            result['skeleton'] = self.skeleton

        if self.source_key is not None:
            result['sourceKey'] = self.source_key

        if self.target_key is not None:
            result['targetKey'] = self.target_key

        if self.task_roots is not None:
            result['taskRoots'] = self.task_roots

        if self.usage_filter is not None:
            result['usageFilter'] = self.usage_filter

        if self.view is not None:
            result['view'] = self.view

        if self.zone is not None:
            result['zone'] = self.zone

        if self.zone_mode is not None:
            result['zoneMode'] = self.zone_mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('datasourceId') is not None:
            self.datasource_id = m.get('datasourceId')

        if m.get('datasourceName') is not None:
            self.datasource_name = m.get('datasourceName')

        if m.get('datasourceType') is not None:
            self.datasource_type = m.get('datasourceType')

        if m.get('direction') is not None:
            self.direction = m.get('direction')

        if m.get('domain') is not None:
            self.domain = m.get('domain')

        if m.get('domainRootsOnly') is not None:
            self.domain_roots_only = m.get('domainRootsOnly')

        if m.get('hops') is not None:
            self.hops = m.get('hops')

        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('matchMode') is not None:
            self.match_mode = m.get('matchMode')

        if m.get('maxEdges') is not None:
            self.max_edges = m.get('maxEdges')

        if m.get('maxNodes') is not None:
            self.max_nodes = m.get('maxNodes')

        if m.get('maxTaskRoots') is not None:
            self.max_task_roots = m.get('maxTaskRoots')

        if m.get('operation') is not None:
            self.operation = m.get('operation')

        if m.get('page') is not None:
            self.page = m.get('page')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('relationType') is not None:
            self.relation_type = m.get('relationType')

        if m.get('scope') is not None:
            self.scope = m.get('scope')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('skeleton') is not None:
            self.skeleton = m.get('skeleton')

        if m.get('sourceKey') is not None:
            self.source_key = m.get('sourceKey')

        if m.get('targetKey') is not None:
            self.target_key = m.get('targetKey')

        if m.get('taskRoots') is not None:
            self.task_roots = m.get('taskRoots')

        if m.get('usageFilter') is not None:
            self.usage_filter = m.get('usageFilter')

        if m.get('view') is not None:
            self.view = m.get('view')

        if m.get('zone') is not None:
            self.zone = m.get('zone')

        if m.get('zoneMode') is not None:
            self.zone_mode = m.get('zoneMode')

        return self

