# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class CreateBizConditionRequest(DaraModel):
    def __init__(
        self,
        command: main_models.CreateBizConditionRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. Pass the parameters as a JSON object. Example: {"Name":"is_paid","DisplayName":"Paid","BizEntityId":202,"Logics":[{"ModelId":301,"Expression":"pay_status = 1"}]}. Replace the IDs, names, and expressions in the example with actual values.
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
            temp_model = main_models.CreateBizConditionRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class CreateBizConditionRequestCommand(DaraModel):
    def __init__(
        self,
        biz_entity_id: int = None,
        description: str = None,
        display_name: str = None,
        logics: List[main_models.CreateBizConditionRequestCommandLogics] = None,
        name: str = None,
    ):
        # Required. The ID of the online business object or business activity in the current business unit. When a business object is selected, a dimension table is used. When a business activity is selected, a fact table is used.
        # 
        # This parameter is required.
        self.biz_entity_id = biz_entity_id
        # Optional. The business description.
        self.description = description
        # Required. The non-empty Chinese name. It is displayed in the product console and used for name-based searches.
        # 
        # This parameter is required.
        self.display_name = display_name
        # Required. A non-empty array. Configure each timeliness only once. Only full-time filtering logic is supported. Segmented logic is not supported.
        # 
        # This parameter is required.
        self.logics = logics
        # Required. The complete English name. Use a unique English name that complies with naming conventions. The English name is used for reference in subsequent expressions.
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        if self.logics:
            for v1 in self.logics:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_entity_id is not None:
            result['BizEntityId'] = self.biz_entity_id

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        result['Logics'] = []
        if self.logics is not None:
            for k1 in self.logics:
                result['Logics'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizEntityId') is not None:
            self.biz_entity_id = m.get('BizEntityId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        self.logics = []
        if m.get('Logics') is not None:
            for k1 in m.get('Logics'):
                temp_model = main_models.CreateBizConditionRequestCommandLogics()
                self.logics.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class CreateBizConditionRequestCommandLogics(DaraModel):
    def __init__(
        self,
        expression: str = None,
        model_id: int = None,
    ):
        # Required. The filter expression based on the source fields of this item, such as pay_status = 1. Do not include WHERE or a complete SELECT statement.
        # 
        # This parameter is required.
        self.expression = expression
        # Required. For a business object, select its associated dimension table. For a business activity, select its associated fact table. Pass the ID of a submitted logical table that you have permissions to view. Configure one logic for each timeliness. Streaming tables are not supported.
        # 
        # This parameter is required.
        self.model_id = model_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expression is not None:
            result['Expression'] = self.expression

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Expression') is not None:
            self.expression = m.get('Expression')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        return self

