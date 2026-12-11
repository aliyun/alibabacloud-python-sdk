# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SaveGraphDraftBatchDefineShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        draft_change_ids_shrink: str = None,
        graph_name: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        save_mode: str = None,
        tenant_id: str = None,
        yaml_edit: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is executed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The list of draft change IDs.
        self.draft_change_ids_shrink = draft_change_ids_shrink
        # The graph name.
        # 
        # This parameter is required.
        self.graph_name = graph_name
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. You must specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. You must specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The save mode.
        self.save_mode = save_mode
        # The tenant ID.
        self.tenant_id = tenant_id
        # The original YAML text of the graph schema trimmed based on READ permissions. The $ref references within the authorized subgraph are retained.
        # 
        # This parameter is required.
        self.yaml_edit = yaml_edit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.draft_change_ids_shrink is not None:
            result['draftChangeIds'] = self.draft_change_ids_shrink

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.save_mode is not None:
            result['saveMode'] = self.save_mode

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.yaml_edit is not None:
            result['yamlEdit'] = self.yaml_edit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('draftChangeIds') is not None:
            self.draft_change_ids_shrink = m.get('draftChangeIds')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('saveMode') is not None:
            self.save_mode = m.get('saveMode')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('yamlEdit') is not None:
            self.yaml_edit = m.get('yamlEdit')

        return self

