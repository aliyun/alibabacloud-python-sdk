# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class CreateFactTableRequest(DaraModel):
    def __init__(
        self,
        command: main_models.CreateFactTableRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. Pass this parameter as a JSON object. Example: {"BizProcessId":202,"Name":"fct_payment","DisplayName":"Payment fact table","PeriodType":"DAY"}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator user ID.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In Basic mode, operations are performed in the production environment. In Standard mode, operations are performed in the development environment. You do not need to specify the Env parameter.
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
            temp_model = main_models.CreateFactTableRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class CreateFactTableRequestCommand(DaraModel):
    def __init__(
        self,
        biz_process_id: int = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
        period_type: str = None,
    ):
        # Required. The ID of a single online event, snapshot, or process business activity in the current business unit. Combining multiple business activities to create a multi-transaction fact table is not supported.
        # 
        # This parameter is required.
        self.biz_process_id = biz_process_id
        # Optional. The business meaning of the fact table.
        self.description = description
        # Required. The non-empty Chinese name. This name is displayed in the product console and used for name-based searches.
        # 
        # This parameter is required.
        self.display_name = display_name
        # Required. The full English name. Follow the table naming conventions of the target project and include the required prefixes to avoid name conflicts with existing tables.
        # 
        # This parameter is required.
        self.name = name
        # Required. The time granularity. For event and snapshot tables, valid values are DAY, HOUR, and MINUTE. For process tables, only DAY is supported. AnalyticDB for PostgreSQL, OushuDB, and GaussDB support only DAY. SelectDB and Doris do not support MINUTE.
        # 
        # This parameter is required.
        self.period_type = period_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_process_id is not None:
            result['BizProcessId'] = self.biz_process_id

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizProcessId') is not None:
            self.biz_process_id = m.get('BizProcessId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        return self

