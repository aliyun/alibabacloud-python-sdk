# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class DeleteManageTableRequest(DaraModel):
    def __init__(
        self,
        delete_command: main_models.DeleteManageTableRequestDeleteCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: str = None,
    ):
        # The table deletion command.
        self.delete_command = delete_command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # The project ID.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        if self.delete_command:
            self.delete_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.delete_command is not None:
            result['DeleteCommand'] = self.delete_command.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeleteCommand') is not None:
            temp_model = main_models.DeleteManageTableRequestDeleteCommand()
            self.delete_command = temp_model.from_map(m.get('DeleteCommand'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class DeleteManageTableRequestDeleteCommand(DaraModel):
    def __init__(
        self,
        table_manage_id: str = None,
        table_name: str = None,
    ):
        # The table management ID (table GUID).
        self.table_manage_id = table_manage_id
        # The table name. This parameter is used for reverse lookup when the GUID is not provided.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.table_manage_id is not None:
            result['TableManageId'] = self.table_manage_id

        if self.table_name is not None:
            result['TableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TableManageId') is not None:
            self.table_manage_id = m.get('TableManageId')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        return self

