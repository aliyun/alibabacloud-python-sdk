# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateContextDatabaseSyncConnectionShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        connection_id: str = None,
        display_name: str = None,
        egress_allowlist_shrink: str = None,
        workspace_id: str = None,
    ):
        # The idempotency token.
        self.client_token = client_token
        # The connection ID, which is a system-generated UUID.
        # 
        # This parameter is required.
        self.connection_id = connection_id
        # The display name.
        self.display_name = display_name
        # The connection-level additional egress whitelist. Pass an empty array to clear the user configuration. Elements must be bare HTTPS origins without paths, query parameters, or fragments. A maximum of 20 elements are allowed, and the host must resolve to a public IP address. The origins are merged back into the SourceDomain origins upon saving. You must specify at least one of this field and DisplayName. This field can be modified only when the plugin supports UserEgressAllowlist.
        self.egress_allowlist_shrink = egress_allowlist_shrink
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

        if self.connection_id is not None:
            result['ConnectionId'] = self.connection_id

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.egress_allowlist_shrink is not None:
            result['EgressAllowlist'] = self.egress_allowlist_shrink

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ConnectionId') is not None:
            self.connection_id = m.get('ConnectionId')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('EgressAllowlist') is not None:
            self.egress_allowlist_shrink = m.get('EgressAllowlist')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

