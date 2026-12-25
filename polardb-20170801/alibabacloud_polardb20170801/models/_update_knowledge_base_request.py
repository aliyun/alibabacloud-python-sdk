# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class UpdateKnowledgeBaseRequest(DaraModel):
    def __init__(
        self,
        administrators: str = None,
        description: str = None,
        inherit_space_strategy: bool = None,
        knowledge_base_id: str = None,
        name: str = None,
        region_id: str = None,
        search_mode: str = None,
        sharding_strategy_config: main_models.UpdateKnowledgeBaseRequestShardingStrategyConfig = None,
        source_delete_sync_enabled: bool = None,
        staging_enabled: bool = None,
    ):
        # The JSON string array of PAS administrator account external IDs. The entire list is replaced when this parameter is provided, and the original list is retained when this parameter is omitted. An empty array [] clears explicit administrators without changing the owner of the personal knowledge base. Requires PolarRAG 1.0.13 or later.
        self.administrators = administrators
        # The description of the knowledge base.
        self.description = description
        # Specifies whether to inherit the space chunking strategy. Set this parameter to true to resume inheriting the space chunking strategy. In this case, you cannot specify ShardingStrategyConfig at the same time. If you explicitly set this parameter to false, you must specify ShardingStrategyConfig at the same time. Requires PolarRAG 1.0.16 or later.
        self.inherit_space_strategy = inherit_space_strategy
        # The ID of the knowledge base to update. You can obtain the ID from the response of the CreateKnowledgeBase operation.
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # The name of the knowledge base.
        self.name = name
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The search mode. Valid values:
        # * balanced: Balanced mode. This is the default value.
        # * precise: Precise mode.
        # * semantic: Semantic mode.
        # * knn: KNN mode.
        # * rrf: RRF fusion.
        self.search_mode = search_mode
        # The default chunking strategy configuration for the knowledge base. If this parameter and InheritSpaceStrategy are omitted, the existing chunking strategy is retained. Simple strategies and composite strategies that match by content type are supported. Requires PolarRAG 1.0.16 or later.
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

        if self.inherit_space_strategy is not None:
            result['InheritSpaceStrategy'] = self.inherit_space_strategy

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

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

        if m.get('InheritSpaceStrategy') is not None:
            self.inherit_space_strategy = m.get('InheritSpaceStrategy')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SearchMode') is not None:
            self.search_mode = m.get('SearchMode')

        if m.get('ShardingStrategyConfig') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestShardingStrategyConfig()
            self.sharding_strategy_config = temp_model.from_map(m.get('ShardingStrategyConfig'))

        if m.get('SourceDeleteSyncEnabled') is not None:
            self.source_delete_sync_enabled = m.get('SourceDeleteSyncEnabled')

        if m.get('StagingEnabled') is not None:
            self.staging_enabled = m.get('StagingEnabled')

        return self

class UpdateKnowledgeBaseRequestShardingStrategyConfig(DaraModel):
    def __init__(
        self,
        default_strategy: main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategy = None,
        rules: List[main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRules] = None,
    ):
        # Required when ShardingStrategyConfig is provided. This strategy is used when no rules are matched.
        self.default_strategy = default_strategy
        # The optional list of override rules. Currently, a maximum of one rule is supported. Each rule must specify both Match and Strategy.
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
            temp_model = main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategy()
            self.default_strategy = temp_model.from_map(m.get('DefaultStrategy'))

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRules()
                self.rules.append(temp_model.from_map(k1))

        return self

class UpdateKnowledgeBaseRequestShardingStrategyConfigRules(DaraModel):
    def __init__(
        self,
        match: main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRulesMatch = None,
        strategy: main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRulesStrategy = None,
    ):
        # Required when a rule is provided. Matches table content based on exact match of the content type.
        self.match = match
        # Required when a rule is provided. This strategy is used after a successful match.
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
            temp_model = main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRulesMatch()
            self.match = temp_model.from_map(m.get('Match'))

        if m.get('Strategy') is not None:
            temp_model = main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRulesStrategy()
            self.strategy = temp_model.from_map(m.get('Strategy'))

        return self

class UpdateKnowledgeBaseRequestShardingStrategyConfigRulesStrategy(DaraModel):
    def __init__(
        self,
        parameters: main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRulesStrategyParameters = None,
        type: str = None,
    ):
        # The chunking strategy parameters for the override rule. You can specify MaxTokens only when Type is set to hybrid. Valid values for MarkdownTables: auto, on, and off.
        self.parameters = parameters
        # Required when Strategy is provided. Valid values: hybrid and hierarchical.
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
            temp_model = main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigRulesStrategyParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class UpdateKnowledgeBaseRequestShardingStrategyConfigRulesStrategyParameters(DaraModel):
    def __init__(
        self,
        markdown_tables: str = None,
        max_tokens: int = None,
    ):
        # The Markdown table processing mode. Valid values: auto, on, and off.
        self.markdown_tables = markdown_tables
        # The maximum number of tokens per chunk for matched content. The value must be a positive integer.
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

class UpdateKnowledgeBaseRequestShardingStrategyConfigRulesMatch(DaraModel):
    def __init__(
        self,
        content_type: str = None,
    ):
        # Required when Match is provided. Currently, only table is supported.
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

class UpdateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategy(DaraModel):
    def __init__(
        self,
        parameters: main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategyParameters = None,
        type: str = None,
    ):
        # The default chunking strategy parameters. You can specify MaxTokens and MergePeers only when Type is set to hybrid.
        self.parameters = parameters
        # Required when DefaultStrategy is provided. Valid values: hybrid and hierarchical.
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
            temp_model = main_models.UpdateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategyParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class UpdateKnowledgeBaseRequestShardingStrategyConfigDefaultStrategyParameters(DaraModel):
    def __init__(
        self,
        max_tokens: int = None,
        merge_peers: bool = None,
    ):
        # The maximum number of tokens per chunk. The value must be a positive integer.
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

