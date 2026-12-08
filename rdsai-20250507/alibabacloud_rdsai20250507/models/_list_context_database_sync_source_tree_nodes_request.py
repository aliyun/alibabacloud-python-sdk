# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListContextDatabaseSyncSourceTreeNodesRequest(DaraModel):
    def __init__(
        self,
        discovery_scope: str = None,
        page_size: int = None,
        parent_key: str = None,
        source_id: str = None,
        workspace_id: str = None,
    ):
        # The read scope. If set to full, a flat array of all discovered nodes in the entire data source is returned without pagination. If set to children, only the direct child nodes of the node specified by ParentKey are returned, and the number of returned nodes is limited by PageSize. Default value: full.
        self.discovery_scope = discovery_scope
        # The maximum number of nodes to return. This parameter takes effect only when DiscoveryScope is set to children. Default value: 200. Minimum value: 1. Maximum value: 1000. If a value greater than 1000 is passed, it is truncated to 1000. This operation does not support cursors, and you cannot paginate to read the excess nodes.
        self.page_size = page_size
        # The parent node identifier. This parameter takes effect only when DiscoveryScope is set to children. The value is the NodeKey of the target node, and the format varies based on the plugin. For example, the format for Lark is feishu:folder:<token>. If this parameter is omitted or an empty string is passed, the root level is queried. This parameter is ignored when DiscoveryScope is set to full.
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
        if self.discovery_scope is not None:
            result['DiscoveryScope'] = self.discovery_scope

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.parent_key is not None:
            result['ParentKey'] = self.parent_key

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiscoveryScope') is not None:
            self.discovery_scope = m.get('DiscoveryScope')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ParentKey') is not None:
            self.parent_key = m.get('ParentKey')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

