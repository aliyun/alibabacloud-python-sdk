# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateKBSyncLinkRequest(DaraModel):
    def __init__(
        self,
        ai_table_mcp_endpoint: str = None,
        chat_member_stale_ttl_seconds: int = None,
        client_id: str = None,
        client_secret: str = None,
        description: str = None,
        feishu_chat_member_stale_ttl_seconds: int = None,
        knowledge_base_id: str = None,
        link_name: str = None,
        mcp_endpoint: str = None,
        region_id: str = None,
        selection_mode: str = None,
        selection_rules: str = None,
        sheet_mcp_endpoint: str = None,
        source_config: str = None,
        source_delete_sync_enabled: bool = None,
        source_dir: str = None,
        source_type: str = None,
        sync_interval_minutes: int = None,
        tenant_id: str = None,
        user_access_token: str = None,
        user_id: str = None,
        user_refresh_token: str = None,
    ):
        # The endpoint of the DingTalk AI Tables MCP server.
        self.ai_table_mcp_endpoint = ai_table_mcp_endpoint
        # The validity period of the successful chat member snapshot for fallback reuse, in seconds. Applicable to DINGTALK and FEISHU synchronization links. If this field is explicitly configured, it takes precedence. If not configured, FEISHU falls back to FeishuChatMemberStaleTtlSeconds. A value of -1 indicates that the snapshot never expires. A value of 0 disables snapshot fallback reuse. A positive integer indicates the maximum age of a successful snapshot in the same workspace, enterprise, and chat group allowed for reuse. If omitted, FEISHU falls back to the legacy dedicated field. If neither is configured, the default value is -1.
        self.chat_member_stale_ttl_seconds = chat_member_stale_ttl_seconds
        # The client identifier.
        self.client_id = client_id
        # The client secret.
        self.client_secret = client_secret
        # The description of the synchronization link.
        self.description = description
        # The validity period of the successful Feishu chat member snapshot for fallback reuse, in seconds. Can be explicitly set only for FEISHU synchronization links. A value of -1 indicates that the snapshot never expires. A value of 0 disables snapshot fallback reuse. A positive integer indicates the maximum age of a snapshot allowed for reuse. Default value: -1. If omitted, -1 takes effect.
        self.feishu_chat_member_stale_ttl_seconds = feishu_chat_member_stale_ttl_seconds
        # The unique identifier of the knowledge base.
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # The name of the synchronization link.
        # 
        # This parameter is required.
        self.link_name = link_name
        # The endpoint of the DingTalk Docs MCP server.
        self.mcp_endpoint = mcp_endpoint
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # Applicable only to the DINGTALK source. Must be set together with SelectionRules. Valid values: ALL (synchronizes files in the source directory that are not excluded by excludes; includes must be an empty array) and SELECTED (synchronizes only files that match includes and are not excluded by excludes; if includes is empty, no files are selected). New configurations take effect starting from the next synchronization.
        self.selection_mode = selection_mode
        # The file path filtering rules in JSON format. Contains only two required string arrays: includes and excludes. Paths are relative to SourceDir. Exclusion rules take precedence. GLOB is supported: * and ? do not cross directories, and ** matches zero or more directory levels when it occupies a path segment alone. The two arrays can contain a combined maximum of 256 entries. Each entry must be 1 to 512 characters in length. The maximum size of the JSON text is 65,536 UTF-8 bytes. After a file is removed from the synchronization scope, the corresponding document imported by this synchronization link is cleaned up. This does not affect the source file or documents in other synchronization links.
        self.selection_rules = selection_rules
        # The endpoint of the DingTalk Sheets MCP server.
        self.sheet_mcp_endpoint = sheet_mcp_endpoint
        # Required only for DINGTALK_MINUTES. The value is a JSON string. The scope field is required. Valid values for scope: SPECIFIC (selects DingTalk Minutes by taskUuids, which must be a non-empty string array), TAG (selects DingTalk Minutes by tagIds, which must be a non-empty string array; results from multiple tags are unioned and deduplicated), and ACCESSIBLE (synchronizes DingTalk Minutes created by and shared with the MCP-authorized identity; historyStartTime is required as the lower bound for the creation time filter, using ISO 8601 format with a time zone, such as 2026-01-01T00:00:00+08:00 or 2026-01-01T00:00:00Z). The selection fields for the three scope values cannot be mixed. The contentMode field is optional. Valid values: SUMMARY (default, summary only), TRANSCRIPT (transcript only), and SUMMARY_AND_TRANSCRIPT (summary and transcript merged into a single Markdown file). Each DingTalk Minute corresponds to one file within each link. Subsequent synchronizations re-read content to detect changes. Narrowing the scope or removing tags does not automatically delete synchronized copies. SPECIFIC example: {"scope":"SPECIFIC","taskUuids":["313233343536373839305f393837363534333231305f31"],"contentMode":"SUMMARY_AND_TRANSCRIPT"}. TAG example: {"scope":"TAG","tagIds":["80f11c70-1d15-4f2f-86d4-b294af913262"],"contentMode":"SUMMARY"}. ACCESSIBLE example: {"scope":"ACCESSIBLE","historyStartTime":"2026-01-01T00:00:00+08:00","contentMode":"TRANSCRIPT"}.
        self.source_config = source_config
        # Specifies whether to clean up copies in the current link following confirmed deletions at the source. Default value: false. DINGTALK_MINUTES does not support this feature. Do not pass this parameter or set it to false. Removing a DingTalk Minute from a tag or scope does not automatically delete the synchronized copy. For other sources, this parameter takes effect based on their respective capabilities. Subsequent synchronizations after configuration propagation use the new value.
        self.source_delete_sync_enabled = source_delete_sync_enabled
        # The address of the source directory for synchronization.
        self.source_dir = source_dir
        # The type of the data source. Valid values: OSS, DINGTALK, FEISHU, and SHAREPOINT.
        # 
        # This parameter is required.
        self.source_type = source_type
        # The synchronization interval, in minutes.
        self.sync_interval_minutes = sync_interval_minutes
        # The source tenant ID. Required when SourceType is SHAREPOINT (Entra tenant ID), FEISHU (tenant_key), or DINGTALK (corpId). Not required when SourceType is OSS.
        self.tenant_id = tenant_id
        # The Feishu user access token. Used only when the application identity cannot expand chat members because the bot is not in the chat group.
        self.user_access_token = user_access_token
        # The ID of the DingTalk operation user.
        self.user_id = user_id
        # The Feishu user refresh token. Must be provided together with UserAccessToken to automatically rotate the fallback identity for chat member expansion.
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

        if self.description is not None:
            result['Description'] = self.description

        if self.feishu_chat_member_stale_ttl_seconds is not None:
            result['FeishuChatMemberStaleTtlSeconds'] = self.feishu_chat_member_stale_ttl_seconds

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.link_name is not None:
            result['LinkName'] = self.link_name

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

        if self.source_dir is not None:
            result['SourceDir'] = self.source_dir

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        if self.sync_interval_minutes is not None:
            result['SyncIntervalMinutes'] = self.sync_interval_minutes

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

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

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FeishuChatMemberStaleTtlSeconds') is not None:
            self.feishu_chat_member_stale_ttl_seconds = m.get('FeishuChatMemberStaleTtlSeconds')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('LinkName') is not None:
            self.link_name = m.get('LinkName')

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

        if m.get('SourceDir') is not None:
            self.source_dir = m.get('SourceDir')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        if m.get('SyncIntervalMinutes') is not None:
            self.sync_interval_minutes = m.get('SyncIntervalMinutes')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('UserAccessToken') is not None:
            self.user_access_token = m.get('UserAccessToken')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('UserRefreshToken') is not None:
            self.user_refresh_token = m.get('UserRefreshToken')

        return self

