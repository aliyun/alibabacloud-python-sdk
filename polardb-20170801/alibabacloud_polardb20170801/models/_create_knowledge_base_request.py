# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class CreateKnowledgeBaseRequest(DaraModel):
    def __init__(
        self,
        administrators: str = None,
        description: str = None,
        embedding_dimension: int = None,
        embedding_model: str = None,
        index_mode: str = None,
        knowledge_base_type: str = None,
        knowledge_space_id: str = None,
        name: str = None,
        region_id: str = None,
        rerank_model: str = None,
        search_mode: str = None,
        sharding_strategy_config: main_models.CreateKnowledgeBaseRequestShardingStrategyConfig = None,
        source_delete_sync_enabled: bool = None,
        staging_enabled: bool = None,
    ):
        # The JSON string array of the external_id of PAS administrator accounts. A public knowledge base supports up to 100 administrators, and a personal knowledge base supports up to 1 administrator who becomes the owner. This parameter is required when staging is enabled. Requires PolarRAG 1.0.15 or later.
        self.administrators = administrators
        # The description of the knowledge base.
        self.description = description
        # The vector dimensions of the dedicated knowledge base. The value must be a dimension supported by the selected embedding model.
        self.embedding_dimension = embedding_dimension
        # The embedding model used by the dedicated knowledge base. If this parameter is omitted, the configuration of the knowledge space is inherited.
        self.embedding_model = embedding_model
        # The index mode. Valid values: shared and dedicated. The shared value indicates a shared index, and the dedicated value indicates a dedicated index. Default value: shared. A dedicated index requires PolarRAG 1.0.16 or later.
        self.index_mode = index_mode
        # The type of the knowledge base. Valid values: PERSONAL and PUBLIC.
        self.knowledge_base_type = knowledge_base_type
        # The unique identifier of the knowledge space.
        # 
        # This parameter is required.
        self.knowledge_space_id = knowledge_space_id
        # The name of the knowledge base.
        # 
        # This parameter is required.
        self.name = name
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The rerank model used by the dedicated knowledge base. If this parameter is omitted, the configuration of the knowledge space is used.
        self.rerank_model = rerank_model
        # The search mode. Valid values:
        # * balanced: Uses the balanced mode. This is the default value.
        # * precise: Uses the precise mode.
        # * semantic: Uses the semantic mode.
        # * knn: Uses the KNN mode.
        # * rrf: Uses the RRF fusion mode.
        self.search_mode = search_mode
        # The default chunking strategy configuration of the knowledge base. If this parameter is omitted, the strategy of the knowledge space is inherited. Simple strategies and composite strategies matched by content type are supported. Requires PolarRAG 1.0.16 or later.
        self.sharding_strategy_config = sharding_strategy_config
        # Specifies whether to enable source deletion synchronization.
        self.source_delete_sync_enabled = source_delete_sync_enabled
        # Specifies whether to enable staging review. After this feature is enabled, newly uploaded and synchronized documents can be retrieved only after they are reviewed and published. An administrator is required. Requires PolarRAG 1.0.15 or later.
        self.staging_enabled = staging_enabled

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

        if self.description is not None:
            result['Description'] = self.description

        if self.embedding_dimension is not None:
            result['EmbeddingDimension'] = self.embedding_dimension

        if self.embedding_model is not None:
            result['EmbeddingModel'] = self.embedding_model

        if self.index_mode is not None:
            result['IndexMode'] = self.index_mode

        if self.knowledge_base_type is not None:
            result['KnowledgeBaseType'] = self.knowledge_base_type

        if self.knowledge_space_id is not None:
            result['KnowledgeSpaceId'] = self.knowledge_space_id

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.rerank_model is not None:
            result['RerankModel'] = self.rerank_model

        if self.search_mode is not None:
            result['SearchMode'] = self.search_mode

        if self.sharding_strategy_config is not None:
            result['ShardingStrategyConfig'] = self.sharding_strategy_config.to_map()

        if self.source_delete_sync_enabled is not None:
            result['SourceDeleteSyncEnabled'] = self.source_delete_sync_enabled

        if self.staging_enabled is not None:
            result['StagingEnabled'] = self.staging_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Administrators') is not None:
            self.administrators = m.get('Administrators')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EmbeddingDimension') is not None:
            self.embedding_dimension = m.get('EmbeddingDimension')

        if m.get('EmbeddingModel') is not None:
            self.embedding_model = m.get('EmbeddingModel')

        if m.get('IndexMode') is not None:
            self.index_mode = m.get('IndexMode')

        if m.get('KnowledgeBaseType') is not None:
            self.knowledge_base_type = m.get('KnowledgeBaseType')

        if m.get('KnowledgeSpaceId') is not None:
            self.knowledge_space_id = m.get('KnowledgeSpaceId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RerankModel') is not None:
            self.rerank_model = m.get('RerankModel')

        if m.get('SearchMode') is not None:
            self.search_mode = m.get('SearchMode')

        if m.get('ShardingStrategyConfig') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestShardingStrategyConfig()
            self.sharding_strategy_config = temp_model.from_map(m.get('ShardingStrategyConfig'))

        if m.get('SourceDeleteSyncEnabled') is not None:
            self.source_delete_sync_enabled = m.get('SourceDeleteSyncEnabled')

        if m.get('StagingEnabled') is not None:
            self.staging_enabled = m.get('StagingEnabled')

        return self

class CreateKnowledgeBaseRequestShardingStrategyConfig(DaraModel):
    def __init__(
        self,
        default_strategy: main_models.CreateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategy = None,
        rules: List[main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRules] = None,
    ):
        # This parameter is required when ShardingStrategyConfig is passed. This strategy is used when no rules are hit.
        self.default_strategy = default_strategy
        # The list of optional override rules. Currently, up to one rule is supported. Each rule must specify both Match and Strategy.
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
            temp_model = main_models.CreateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategy()
            self.default_strategy = temp_model.from_map(m.get('DefaultStrategy'))

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRules()
                self.rules.append(temp_model.from_map(k1))

        return self

class CreateKnowledgeBaseRequestShardingStrategyConfigRules(DaraModel):
    def __init__(
        self,
        match: main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRulesMatch = None,
        strategy: main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRulesStrategy = None,
    ):
        # This parameter is required when a rule is passed. Matches table content by content type equivalence.
        self.match = match
        # This parameter is required when a rule is passed. This strategy is used after a successful match.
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
            temp_model = main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRulesMatch()
            self.match = temp_model.from_map(m.get('Match'))

        if m.get('Strategy') is not None:
            temp_model = main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRulesStrategy()
            self.strategy = temp_model.from_map(m.get('Strategy'))

        return self

class CreateKnowledgeBaseRequestShardingStrategyConfigRulesStrategy(DaraModel):
    def __init__(
        self,
        parameters: main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRulesStrategyParameters = None,
        type: str = None,
    ):
        # The chunking strategy parameters of the override rule. MaxTokens can be specified only when Type is set to hybrid. MarkdownTables supports auto, on, or off.
        self.parameters = parameters
        # This parameter is required when Strategy is passed. Valid values: hybrid and hierarchical.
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
            temp_model = main_models.CreateKnowledgeBaseRequestShardingStrategyConfigRulesStrategyParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class CreateKnowledgeBaseRequestShardingStrategyConfigRulesStrategyParameters(DaraModel):
    def __init__(
        self,
        markdown_tables: str = None,
        max_tokens: int = None,
    ):
        # The Markdown table processing mode. Valid values: auto, on, and off.
        self.markdown_tables = markdown_tables
        # The maximum number of tokens in a single chunk of the matched content. The value must be a positive integer.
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

class CreateKnowledgeBaseRequestShardingStrategyConfigRulesMatch(DaraModel):
    def __init__(
        self,
        content_type: str = None,
    ):
        # This parameter is required when Match is passed. Currently, only table is supported.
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

class CreateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategy(DaraModel):
    def __init__(
        self,
        parameters: main_models.CreateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategyParameters = None,
        type: str = None,
    ):
        # The parameters of the default chunking strategy. MaxTokens and MergePeers can be specified only when Type is set to hybrid.
        self.parameters = parameters
        # This parameter is required when DefaultStrategy is passed. Valid values: hybrid and hierarchical.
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
            temp_model = main_models.CreateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategyParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class CreateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategyParameters(DaraModel):
    def __init__(
        self,
        max_tokens: int = None,
        merge_peers: bool = None,
    ):
        # The maximum number of tokens in a single chunk. The value must be a positive integer.
        self.max_tokens = max_tokens
        # Specifies whether to merge adjacent small chunks under the same heading.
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

