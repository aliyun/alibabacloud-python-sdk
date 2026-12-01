# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateKBSyncLinkRequest(DaraModel):
    def __init__(
        self,
        ai_table_mcp_endpoint: str = None,
        chat_member_stale_ttl_seconds: int = None,
        client_id: str = None,
        client_secret: str = None,
        feishu_chat_member_stale_ttl_seconds: int = None,
        knowledge_base_id: str = None,
        link_id: str = None,
        mcp_endpoint: str = None,
        region_id: str = None,
        selection_mode: str = None,
        selection_rules: str = None,
        sheet_mcp_endpoint: str = None,
        source_config: str = None,
        source_delete_sync_enabled: bool = None,
        sync_enabled: bool = None,
        sync_interval_minutes: int = None,
        user_access_token: str = None,
        user_id: str = None,
        user_refresh_token: str = None,
    ):
        # The MCP server endpoint for DingTalk AI Tables. An empty string indicates deletion.
        self.ai_table_mcp_endpoint = ai_table_mcp_endpoint
        # The validity period of the successful group member snapshot for fallback reuse, in seconds. This parameter is applicable to DINGTALK and FEISHU synchronization links. If this field is explicitly configured, it takes precedence. If it is not configured, Feishu uses FeishuChatMemberStaleTtlSeconds. A value of -1 indicates that the snapshot never expires. A value of 0 indicates that snapshot fallback reuse is disabled. A positive integer indicates the maximum age of successful snapshots in the same workspace, enterprise, and group allowed for reuse. If this parameter is omitted, the original value is retained. Explicitly specifying -1 restores the default behavior.
        self.chat_member_stale_ttl_seconds = chat_member_stale_ttl_seconds
        # The client identifier.
        self.client_id = client_id
        # The client secret information.
        self.client_secret = client_secret
        # The validity period of the successful Feishu group member snapshot for fallback reuse, in seconds. This parameter can only be explicitly set for FEISHU synchronization links. A value of -1 indicates that the snapshot never expires. A value of 0 indicates that snapshot fallback reuse is disabled. A positive integer indicates the maximum age of the snapshot allowed for reuse. If this parameter is omitted, the original value is retained. Explicitly specifying -1 restores the default behavior.
        self.feishu_chat_member_stale_ttl_seconds = feishu_chat_member_stale_ttl_seconds
        # The unique identifier of the knowledge base.
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # The ID of the synchronization link.
        # 
        # This parameter is required.
        self.link_id = link_id
        # The MCP server endpoint for DingTalk Docs.
        self.mcp_endpoint = mcp_endpoint
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # Applicable only to DingTalk sources (DINGTALK). Must be set together with SelectionRules. Valid values: ALL (synchronizes files in the source directory that are not excluded by excludes; includes must be an empty array), and SELECTED (synchronizes only files that match includes and are not excluded by excludes; if includes is empty, no files are selected). If this parameter is omitted, the original configuration is retained. If both parameters are provided, the original rules are replaced. This parameter cannot be modified together with SyncEnabled. The new configuration takes effect from the next synchronization task.
        self.selection_mode = selection_mode
        # The file path filtering rules in JSON format. It only contains two required string arrays: includes and excludes. Paths are relative to SourceDir, and exclusion rules take precedence. GLOB is supported: * and ? do not cross directories, and ** matches zero or more directory levels when it occupies a path segment alone. The two arrays can contain a maximum of 256 entries in total. Each entry must be 1 to 512 characters in length. The maximum size of the JSON text is 65,536 UTF-8 bytes. After a file is removed from the synchronization scope, the corresponding document imported by this synchronization link is cleaned up, which does not affect the source file or documents in other synchronization links.
        self.selection_rules = selection_rules
        # The MCP server endpoint for DingTalk Sheets.
        self.sheet_mcp_endpoint = sheet_mcp_endpoint
        # Supported only for DINGTALK_MINUTES. If this field is omitted, the original configuration is retained. If specified, it completely replaces the original scope JSON. Unspecified optional sub-fields are processed with default values. This field cannot be specified together with SyncEnabled. The scope parameter is required. Valid values: SPECIFIC (selects DingTalk Minutes by taskUuids; taskUuids must be a non-empty array of strings), TAG (selects DingTalk Minutes by tagIds; tagIds must be a non-empty array of strings; results from multiple tags are unioned and deduplicated), and ACCESSIBLE (synchronizes DingTalk Minutes created by the MCP-authorized identity and shared DingTalk Minutes; historyStartTime is required and serves as the lower limit for filtering by creation time; use ISO 8601 format with a time zone, such as 2026-01-01T00:00:00+08:00 or 2026-01-01T00:00:00Z). The selection fields for the three scope values cannot be mixed. The contentMode parameter is optional. Valid values: SUMMARY (default, summary only), TRANSCRIPT (transcript only), and SUMMARY_AND_TRANSCRIPT (summary and transcript merged into a single Markdown file). Each DingTalk Minute corresponds to one file within each link. Subsequent synchronization tasks re-read the content to detect changes. Narrowing the scope or removing tags does not automatically delete synchronized copies.
        self.source_config = source_config
        # Specifies whether to clean up copies in the current link following confirmed deletions at the source. If this parameter is omitted, the original configuration is retained. DINGTALK_MINUTES does not currently support this capability. Do not specify this parameter or set it to false. Removing DingTalk Minutes from tags or scopes does not automatically delete synchronized copies. For other sources, this parameter takes effect based on their supported capabilities. Subsequent synchronization tasks use the new value after the configuration is propagated.
        self.source_delete_sync_enabled = source_delete_sync_enabled
        # Specifies whether to enable automatic synchronization. This parameter can only be modified individually and cannot be changed together with other configurations.
        self.sync_enabled = sync_enabled
        # The automatic synchronization interval, in minutes.
        self.sync_interval_minutes = sync_interval_minutes
        # The new Feishu user access token.
        self.user_access_token = user_access_token
        # The ID of the DingTalk operation user.
        self.user_id = user_id
        # The new Feishu user refresh token. It must be passed together with UserAccessToken. Two empty strings indicate deletion.
        self.user_refresh_token = user_refresh_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_table_mcp_endpoint is not None:
            result['AiTableMcpEndpoint'] = self.ai_table_mcp_endpoint

        if self.chat_member_stale_ttl_seconds is not None:
            result['ChatMemberStaleTtlSeconds'] = self.chat_member_stale_ttl_seconds

        if self.client_id is not None:
            result['ClientId'] = self.client_id

        if self.client_secret is not None:
            result['ClientSecret'] = self.client_secret

        if self.feishu_chat_member_stale_ttl_seconds is not None:
            result['FeishuChatMemberStaleTtlSeconds'] = self.feishu_chat_member_stale_ttl_seconds

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.link_id is not None:
            result['LinkId'] = self.link_id

        if self.mcp_endpoint is not None:
            result['McpEndpoint'] = self.mcp_endpoint

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.selection_mode is not None:
            result['SelectionMode'] = self.selection_mode

        if self.selection_rules is not None:
            result['SelectionRules'] = self.selection_rules

        if self.sheet_mcp_endpoint is not None:
            result['SheetMcpEndpoint'] = self.sheet_mcp_endpoint

        if self.source_config is not None:
            result['SourceConfig'] = self.source_config

        if self.source_delete_sync_enabled is not None:
            result['SourceDeleteSyncEnabled'] = self.source_delete_sync_enabled

        if self.sync_enabled is not None:
            result['SyncEnabled'] = self.sync_enabled

        if self.sync_interval_minutes is not None:
            result['SyncIntervalMinutes'] = self.sync_interval_minutes

        if self.user_access_token is not None:
            result['UserAccessToken'] = self.user_access_token

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.user_refresh_token is not None:
            result['UserRefreshToken'] = self.user_refresh_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AiTableMcpEndpoint') is not None:
            self.ai_table_mcp_endpoint = m.get('AiTableMcpEndpoint')

        if m.get('ChatMemberStaleTtlSeconds') is not None:
            self.chat_member_stale_ttl_seconds = m.get('ChatMemberStaleTtlSeconds')

        if m.get('ClientId') is not None:
            self.client_id = m.get('ClientId')

        if m.get('ClientSecret') is not None:
            self.client_secret = m.get('ClientSecret')

        if m.get('FeishuChatMemberStaleTtlSeconds') is not None:
            self.feishu_chat_member_stale_ttl_seconds = m.get('FeishuChatMemberStaleTtlSeconds')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('LinkId') is not None:
            self.link_id = m.get('LinkId')

        if m.get('McpEndpoint') is not None:
            self.mcp_endpoint = m.get('McpEndpoint')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SelectionMode') is not None:
            self.selection_mode = m.get('SelectionMode')

        if m.get('SelectionRules') is not None:
            self.selection_rules = m.get('SelectionRules')

        if m.get('SheetMcpEndpoint') is not None:
            self.sheet_mcp_endpoint = m.get('SheetMcpEndpoint')

        if m.get('SourceConfig') is not None:
            self.source_config = m.get('SourceConfig')

        if m.get('SourceDeleteSyncEnabled') is not None:
            self.source_delete_sync_enabled = m.get('SourceDeleteSyncEnabled')

        if m.get('SyncEnabled') is not None:
            self.sync_enabled = m.get('SyncEnabled')

        if m.get('SyncIntervalMinutes') is not None:
            self.sync_interval_minutes = m.get('SyncIntervalMinutes')

        if m.get('UserAccessToken') is not None:
            self.user_access_token = m.get('UserAccessToken')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('UserRefreshToken') is not None:
            self.user_refresh_token = m.get('UserRefreshToken')

        return self

