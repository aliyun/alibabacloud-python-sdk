# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateKnowledgeBaseShrinkRequest(DaraModel):
    def __init__(
        self,
        administrators: str = None,
        description: str = None,
        inherit_space_strategy: bool = None,
        knowledge_base_id: str = None,
        name: str = None,
        region_id: str = None,
        search_mode: str = None,
        sharding_strategy_config_shrink: str = None,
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
        self.sharding_strategy_config_shrink = sharding_strategy_config_shrink
        # Specifies whether to enable source deletion synchronization.
        self.source_delete_sync_enabled = source_delete_sync_enabled
        # Specifies whether to enable staging review. After this feature is enabled, newly uploaded and synchronized documents can be retrieved only after they are reviewed and published. An administrator is required. Requires PolarRAG 1.0.15 or later.
        self.staging_enabled = staging_enabled

    def validate(self):
        pass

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

        if self.sharding_strategy_config_shrink is not None:
            result['ShardingStrategyConfig'] = self.sharding_strategy_config_shrink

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
            self.sharding_strategy_config_shrink = m.get('ShardingStrategyConfig')

        if m.get('SourceDeleteSyncEnabled') is not None:
            self.source_delete_sync_enabled = m.get('SourceDeleteSyncEnabled')

        if m.get('StagingEnabled') is not None:
            self.staging_enabled = m.get('StagingEnabled')

        return self

