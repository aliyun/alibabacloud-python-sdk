# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StartContextDatabaseSyncSourceDiscoveryRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        discovery_scope: str = None,
        parent_key: str = None,
        source_id: str = None,
        workspace_id: str = None,
    ):
        # The idempotency token.
        self.client_token = client_token
        # The discovery scope. A value of full discovers the entire data source, and the expansion depth is determined by the datasource config. A value of children discovers only the direct child nodes of the node specified by ParentKey, with a fixed depth of 1. Default value: full.
        self.discovery_scope = discovery_scope
        # The parent node identifier. This parameter is valid only when DiscoveryScope is set to children. The value is the NodeKey of the target node, and the format varies depending on the plug-in. For example, the format for Lark is feishu:folder:<token>. If this parameter is omitted or an empty string is passed, the root level is used. If this parameter is passed when DiscoveryScope is set to full, a 400 error (InvalidParameter) is returned.
        self.parent_key = parent_key
        # The data source ID, which is a system-generated UUID.
        # 
        # This parameter is required.
        self.source_id = source_id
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

        if self.discovery_scope is not None:
            result['DiscoveryScope'] = self.discovery_scope

        if self.parent_key is not None:
            result['ParentKey'] = self.parent_key

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DiscoveryScope') is not None:
            self.discovery_scope = m.get('DiscoveryScope')

        if m.get('ParentKey') is not None:
            self.parent_key = m.get('ParentKey')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

