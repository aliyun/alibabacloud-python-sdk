# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateContextDatabaseSyncJobShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        custom_metadata_mapping_shrink: str = None,
        enabled: bool = None,
        filters_shrink: str = None,
        job_config_shrink: str = None,
        job_id: str = None,
        name: str = None,
        target_knowledge_base_id: str = None,
        target_knowledge_base_name: str = None,
        workspace_id: str = None,
    ):
        # The idempotence token.
        self.client_token = client_token
        # The task-level custom metadata mapping, which is an optional JSON object. The key is the metadata field name of the written document, and the value is {"from": "<source field>"}, which indicates that the metadata field takes the corresponding attribute of the source document. Constants or arrays are not supported. Currently supported source fields: source.title (title), source.origin (source platform), source.sourceCreatedAt (source creation time), and source.sourceUpdatedAt (source update time). The actual available fields are subject to the source plugin. A maximum of 32 keys are allowed, and the key length cannot exceed 64 characters. System reserved keys (source_type, content_hash, snapshot_id, toc_path, and source_url) cannot be used. The custom mapping takes effect after it is merged with the default source mapping. For the same key, the custom mapping prevails. You can view the final effective complete mapping through the MetadataMapping returned by the query API operation. If it is invalid, InvalidParameter is returned.
        self.custom_metadata_mapping_shrink = custom_metadata_mapping_shrink
        # Specifies whether the task is enabled.
        self.enabled = enabled
        # The filter conditions.
        self.filters_shrink = filters_shrink
        # The task configuration, which is an optional JSON object. Currently, only the nodeSync (source directory node synchronization) field is supported. The structure is {"nodeSync": {"structureMode": ..., "structureConflict": ..., "sourceDeletion": ...}}. All three sub-fields are optional and take default values when omitted. structureMode: the directory structure mode. flat (default) does not retain the source directory hierarchy, and documents are directly written to the destination knowledge base. source-tree creates a folder hierarchy in the destination knowledge base according to the source directory structure and attaches documents, which requires source plugin support. structureConflict: the structure conflict policy on the destination side, which takes effect only under source-tree. preserve-user (default) retains the node names or locations modified by users on the destination side and does not overwrite them with source values. source-wins overwrites the names and locations on the destination side based on the source. sourceDeletion: the source deletion policy. keep (default) retains the content on the destination side after the source node is deleted. delete-confirmed synchronously deletes the corresponding content on the destination side after confirming that the source node is deleted, which requires source plugin support. If the structure is invalid, contains fields other than nodeSync, the value is not within the valid range, or the source plugin does not support the selected mode, InvalidParameter is returned.
        self.job_config_shrink = job_config_shrink
        # The task ID, which is a system-generated UUID.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The name.
        self.name = name
        # The target knowledge base ID.
        self.target_knowledge_base_id = target_knowledge_base_id
        # The target knowledge base name.
        self.target_knowledge_base_name = target_knowledge_base_name
        # The workspace ID.
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.custom_metadata_mapping_shrink is not None:
            result['CustomMetadataMapping'] = self.custom_metadata_mapping_shrink

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.filters_shrink is not None:
            result['Filters'] = self.filters_shrink

        if self.job_config_shrink is not None:
            result['JobConfig'] = self.job_config_shrink

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.name is not None:
            result['Name'] = self.name

        if self.target_knowledge_base_id is not None:
            result['TargetKnowledgeBaseId'] = self.target_knowledge_base_id

        if self.target_knowledge_base_name is not None:
            result['TargetKnowledgeBaseName'] = self.target_knowledge_base_name

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CustomMetadataMapping') is not None:
            self.custom_metadata_mapping_shrink = m.get('CustomMetadataMapping')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Filters') is not None:
            self.filters_shrink = m.get('Filters')

        if m.get('JobConfig') is not None:
            self.job_config_shrink = m.get('JobConfig')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('TargetKnowledgeBaseId') is not None:
            self.target_knowledge_base_id = m.get('TargetKnowledgeBaseId')

        if m.get('TargetKnowledgeBaseName') is not None:
            self.target_knowledge_base_name = m.get('TargetKnowledgeBaseName')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

