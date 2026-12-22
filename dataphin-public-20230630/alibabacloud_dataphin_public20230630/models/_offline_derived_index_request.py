# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class OfflineDerivedIndexRequest(DaraModel):
    def __init__(
        self,
        command: main_models.OfflineDerivedIndexRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # The request command.
        # 
        # This parameter is required.
        self.command = command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operation user.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. All derived metrics must belong to this project. Basic mode operates on the production environment, and standard mode operates on the development environment. You do not need to pass Env.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        if self.command:
            self.command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command is not None:
            result['Command'] = self.command.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            temp_model = main_models.OfflineDerivedIndexRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class OfflineDerivedIndexRequestCommand(DaraModel):
    def __init__(
        self,
        derived_index_id_list: List[int] = None,
        offline_comment: str = None,
    ):
        # The list of derived metric IDs.
        # 
        # This parameter is required.
        self.derived_index_id_list = derived_index_id_list
        # Optional. The reason for taking offline or the change description. Up to 128 characters. An empty string is used when omitted.
        self.offline_comment = offline_comment

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.derived_index_id_list is not None:
            result['DerivedIndexIdList'] = self.derived_index_id_list

        if self.offline_comment is not None:
            result['OfflineComment'] = self.offline_comment

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DerivedIndexIdList') is not None:
            self.derived_index_id_list = m.get('DerivedIndexIdList')

        if m.get('OfflineComment') is not None:
            self.offline_comment = m.get('OfflineComment')

        return self

