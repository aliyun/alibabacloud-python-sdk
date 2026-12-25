# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class DescribeKnowledgeBaseAttributeResponseBody(DaraModel):
    def __init__(
        self,
        administrators: List[str] = None,
        binding_app_count: int = None,
        creation_time: str = None,
        description: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        index_mode: str = None,
        inherit_space_strategy: bool = None,
        knowledge_base_id: str = None,
        knowledge_base_type: str = None,
        knowledge_space_id: str = None,
        name: str = None,
        request_id: str = None,
        rerank_model: str = None,
        search_mode: str = None,
        shard_count: int = None,
        sharding_strategy_config: main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfig = None,
        source_delete_sync_enabled: bool = None,
        staging_enabled: bool = None,
        status: str = None,
        total_docs: int = None,
        total_size_bytes: int = None,
    ):
        # The list of administrator accounts.
        self.administrators = administrators
        # The number of associated AI applications.
        self.binding_app_count = binding_app_count
        # The creation time. The time is displayed in ISO 8601 format in UTC (YYYY-MM-DDTHH:mm:ssZ).
        self.creation_time = creation_time
        # The description of the knowledge base.
        self.description = description
        # The vector dimensions.
        self.embedding_dimension = embedding_dimension
        # The name of the embedding model.
        self.embedding_model = embedding_model
        # The index mode. Valid values: shared (shared index) and dedicated (dedicated index).
        self.index_mode = index_mode
        # Indicates whether the space chunking strategy is inherited.
        self.inherit_space_strategy = inherit_space_strategy
        # The unique identifier of the knowledge base.
        self.knowledge_base_id = knowledge_base_id
        # The type of the knowledge base. Valid values: PUBLIC and PERSONAL.
        self.knowledge_base_type = knowledge_base_type
        # The ID of the knowledge space.
        self.knowledge_space_id = knowledge_space_id
        # The name of the knowledge base.
        self.name = name
        # Id of the request
        self.request_id = request_id
        # The name of the reranking model.
        self.rerank_model = rerank_model
        # The search mode. Valid values:
        # * balanced (default)
        # * precise
        # * semantic
        # * knn
        # * rrf
        self.search_mode = search_mode
        # The number of shards.
        self.shard_count = shard_count
        # The default chunking strategy for the knowledge base. This parameter is empty when the space configuration is inherited.
        self.sharding_strategy_config = sharding_strategy_config
        # Specifies whether source deletion synchronization is enabled.
        self.source_delete_sync_enabled = source_delete_sync_enabled
        # Indicates whether staging audit is enabled.
        self.staging_enabled = staging_enabled
        # The status.
        self.status = status
        # The total number of documents.
        self.total_docs = total_docs
        # The total size in bytes.
        self.total_size_bytes = total_size_bytes

    def validate(self):
        if self.sharding_strategy_config:
            self.sharding_strategy_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.administrators is not None:
            result['Administrators'] = self.administrators

        if self.binding_app_count is not None:
            result['BindingAppCount'] = self.binding_app_count

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.description is not None:
            result['Description'] = self.description

        if self.embedding_dimension is not None:
            result['EmbeddingDimension'] = self.embedding_dimension

        if self.embedding_model is not None:
            result['EmbeddingModel'] = self.embedding_model

        if self.index_mode is not None:
            result['IndexMode'] = self.index_mode

        if self.inherit_space_strategy is not None:
            result['InheritSpaceStrategy'] = self.inherit_space_strategy

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.knowledge_base_type is not None:
            result['KnowledgeBaseType'] = self.knowledge_base_type

        if self.knowledge_space_id is not None:
            result['KnowledgeSpaceId'] = self.knowledge_space_id

        if self.name is not None:
            result['Name'] = self.name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.rerank_model is not None:
            result['RerankModel'] = self.rerank_model

        if self.search_mode is not None:
            result['SearchMode'] = self.search_mode

        if self.shard_count is not None:
            result['ShardCount'] = self.shard_count

        if self.sharding_strategy_config is not None:
            result['ShardingStrategyConfig'] = self.sharding_strategy_config.to_map()

        if self.source_delete_sync_enabled is not None:
            result['SourceDeleteSyncEnabled'] = self.source_delete_sync_enabled

        if self.staging_enabled is not None:
            result['StagingEnabled'] = self.staging_enabled

        if self.status is not None:
            result['Status'] = self.status

        if self.total_docs is not None:
            result['TotalDocs'] = self.total_docs

        if self.total_size_bytes is not None:
            result['TotalSizeBytes'] = self.total_size_bytes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Administrators') is not None:
            self.administrators = m.get('Administrators')

        if m.get('BindingAppCount') is not None:
            self.binding_app_count = m.get('BindingAppCount')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EmbeddingDimension') is not None:
            self.embedding_dimension = m.get('EmbeddingDimension')

        if m.get('EmbeddingModel') is not None:
            self.embedding_model = m.get('EmbeddingModel')

        if m.get('IndexMode') is not None:
            self.index_mode = m.get('IndexMode')

        if m.get('InheritSpaceStrategy') is not None:
            self.inherit_space_strategy = m.get('InheritSpaceStrategy')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('KnowledgeBaseType') is not None:
            self.knowledge_base_type = m.get('KnowledgeBaseType')

        if m.get('KnowledgeSpaceId') is not None:
            self.knowledge_space_id = m.get('KnowledgeSpaceId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RerankModel') is not None:
            self.rerank_model = m.get('RerankModel')

        if m.get('SearchMode') is not None:
            self.search_mode = m.get('SearchMode')

        if m.get('ShardCount') is not None:
            self.shard_count = m.get('ShardCount')

        if m.get('ShardingStrategyConfig') is not None:
            temp_model = main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfig()
            self.sharding_strategy_config = temp_model.from_map(m.get('ShardingStrategyConfig'))

        if m.get('SourceDeleteSyncEnabled') is not None:
            self.source_delete_sync_enabled = m.get('SourceDeleteSyncEnabled')

        if m.get('StagingEnabled') is not None:
            self.staging_enabled = m.get('StagingEnabled')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TotalDocs') is not None:
            self.total_docs = m.get('TotalDocs')

        if m.get('TotalSizeBytes') is not None:
            self.total_size_bytes = m.get('TotalSizeBytes')

        return self

class DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfig(DaraModel):
    def __init__(
        self,
        default_strategy: main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigDefaultStrategy = None,
        rules: List[main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRules] = None,
    ):
        # The default chunking strategy. This strategy is used when no rules are matched.
        self.default_strategy = default_strategy
        # The list of override rules matched in sequence.
        self.rules = rules

    def validate(self):
        if self.default_strategy:
            self.default_strategy.validate()
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_strategy is not None:
            result['DefaultStrategy'] = self.default_strategy.to_map()

        result['Rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['Rules'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultStrategy') is not None:
            temp_model = main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigDefaultStrategy()
            self.default_strategy = temp_model.from_map(m.get('DefaultStrategy'))

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRules()
                self.rules.append(temp_model.from_map(k1))

        return self

class DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRules(DaraModel):
    def __init__(
        self,
        match: main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesMatch = None,
        strategy: main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesStrategy = None,
    ):
        # The match conditions for the override rule.
        self.match = match
        # The chunking strategy used when a match is successful.
        self.strategy = strategy

    def validate(self):
        if self.match:
            self.match.validate()
        if self.strategy:
            self.strategy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.match is not None:
            result['Match'] = self.match.to_map()

        if self.strategy is not None:
            result['Strategy'] = self.strategy.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Match') is not None:
            temp_model = main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesMatch()
            self.match = temp_model.from_map(m.get('Match'))

        if m.get('Strategy') is not None:
            temp_model = main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesStrategy()
            self.strategy = temp_model.from_map(m.get('Strategy'))

        return self

class DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesStrategy(DaraModel):
    def __init__(
        self,
        parameters: main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesStrategyParameters = None,
        type: str = None,
    ):
        # The chunking strategy parameters used for the override rule.
        self.parameters = parameters
        # The type of the chunking strategy used after a rule is matched.
        self.type = type

    def validate(self):
        if self.parameters:
            self.parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.parameters is not None:
            result['Parameters'] = self.parameters.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Parameters') is not None:
            temp_model = main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesStrategyParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesStrategyParameters(DaraModel):
    def __init__(
        self,
        markdown_tables: str = None,
        max_tokens: int = None,
    ):
        # The Markdown table processing mode. Valid values: auto, on, and off.
        self.markdown_tables = markdown_tables
        # The maximum number of tokens in a single chunk for the matched content.
        self.max_tokens = max_tokens

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.markdown_tables is not None:
            result['MarkdownTables'] = self.markdown_tables

        if self.max_tokens is not None:
            result['MaxTokens'] = self.max_tokens

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MarkdownTables') is not None:
            self.markdown_tables = m.get('MarkdownTables')

        if m.get('MaxTokens') is not None:
            self.max_tokens = m.get('MaxTokens')

        return self

class DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigRulesMatch(DaraModel):
    def __init__(
        self,
        content_type: str = None,
    ):
        # The content type. Currently, only table is supported.
        self.content_type = content_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_type is not None:
            result['ContentType'] = self.content_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContentType') is not None:
            self.content_type = m.get('ContentType')

        return self

class DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigDefaultStrategy(DaraModel):
    def __init__(
        self,
        parameters: main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigDefaultStrategyParameters = None,
        type: str = None,
    ):
        # The parameters of the default chunking strategy.
        self.parameters = parameters
        # The type of the default chunking strategy. Valid values: hybrid and hierarchical.
        self.type = type

    def validate(self):
        if self.parameters:
            self.parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.parameters is not None:
            result['Parameters'] = self.parameters.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Parameters') is not None:
            temp_model = main_models.DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigDefaultStrategyParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribeKnowledgeBaseAttributeResponseBodyShardingStrategyConfigDefaultStrategyParameters(DaraModel):
    def __init__(
        self,
        max_tokens: int = None,
        merge_peers: bool = None,
    ):
        # The maximum number of tokens in a single chunk.
        self.max_tokens = max_tokens
        # Indicates whether to merge adjacent small chunks under the same heading.
        self.merge_peers = merge_peers

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_tokens is not None:
            result['MaxTokens'] = self.max_tokens

        if self.merge_peers is not None:
            result['MergePeers'] = self.merge_peers

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxTokens') is not None:
            self.max_tokens = m.get('MaxTokens')

        if m.get('MergePeers') is not None:
            self.merge_peers = m.get('MergePeers')

        return self

