# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ClearKgDataRequest(DaraModel):
    def __init__(
        self,
        clear_command: main_models.ClearKgDataRequestClearCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
    ):
        # The command to clear the knowledge graph data.
        # 
        # This parameter is required.
        self.clear_command = clear_command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id

    def validate(self):
        if self.clear_command:
            self.clear_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clear_command is not None:
            result['ClearCommand'] = self.clear_command.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClearCommand') is not None:
            temp_model = main_models.ClearKgDataRequestClearCommand()
            self.clear_command = temp_model.from_map(m.get('ClearCommand'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        return self

class ClearKgDataRequestClearCommand(DaraModel):
    def __init__(
        self,
        entity_type_codes: List[str] = None,
        is_retry: bool = None,
        relation_type_codes: List[str] = None,
        workspace_id: str = None,
    ):
        # The selected entity type codes.
        self.entity_type_codes = entity_type_codes
        # Specifies whether to resume the failed original tasks in the current workspace.
        self.is_retry = is_retry
        # The selected relation type codes.
        self.relation_type_codes = relation_type_codes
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
        if self.entity_type_codes is not None:
            result['EntityTypeCodes'] = self.entity_type_codes

        if self.is_retry is not None:
            result['IsRetry'] = self.is_retry

        if self.relation_type_codes is not None:
            result['RelationTypeCodes'] = self.relation_type_codes

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EntityTypeCodes') is not None:
            self.entity_type_codes = m.get('EntityTypeCodes')

        if m.get('IsRetry') is not None:
            self.is_retry = m.get('IsRetry')

        if m.get('RelationTypeCodes') is not None:
            self.relation_type_codes = m.get('RelationTypeCodes')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

