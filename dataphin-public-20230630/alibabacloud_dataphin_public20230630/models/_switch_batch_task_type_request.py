# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class SwitchBatchTaskTypeRequest(DaraModel):
    def __init__(
        self,
        op_tenant_id: int = None,
        op_user_id: str = None,
        switch_command: main_models.SwitchBatchTaskTypeRequestSwitchCommand = None,
    ):
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # The command to switch the offline task type.
        self.switch_command = switch_command

    def validate(self):
        if self.switch_command:
            self.switch_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.switch_command is not None:
            result['SwitchCommand'] = self.switch_command.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('SwitchCommand') is not None:
            temp_model = main_models.SwitchBatchTaskTypeRequestSwitchCommand()
            self.switch_command = temp_model.from_map(m.get('SwitchCommand'))

        return self

class SwitchBatchTaskTypeRequestSwitchCommand(DaraModel):
    def __init__(
        self,
        file_id: int = None,
        project_id: int = None,
        target_schedule_type: int = None,
    ):
        # The ID of the file in the folder tree to which the node belongs.
        # 
        # This parameter is required.
        self.file_id = file_id
        # The project ID.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The target task type. Valid values:
        # - 1: Scheduled task.
        # - 3: Manual task.
        # 
        # This parameter is required.
        self.target_schedule_type = target_schedule_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.target_schedule_type is not None:
            result['TargetScheduleType'] = self.target_schedule_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('TargetScheduleType') is not None:
            self.target_schedule_type = m.get('TargetScheduleType')

        return self

