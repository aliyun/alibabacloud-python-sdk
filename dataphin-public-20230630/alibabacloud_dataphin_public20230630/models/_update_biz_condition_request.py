# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateBizConditionRequest(DaraModel):
    def __init__(
        self,
        biz_condition_id: int = None,
        command: main_models.UpdateBizConditionRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. The ID of the basic business condition. You can obtain this ID from the CreateBizCondition operation.
        # 
        # This parameter is required.
        self.biz_condition_id = biz_condition_id
        # Required. The command passed as a JSON object. You must provide at least one change in addition to BizEntityId. Example: {"BizEntityId":202,"Logics":[{"ModelId":301,"Expression":"pay_status = 1"}]}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the user who performs the operation.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In Basic mode, this operation applies to the production environment. In Standard mode, it applies to the development environment. You do not need to pass the Env parameter.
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
        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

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
        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        if m.get('Command') is not None:
            temp_model = main_models.UpdateBizConditionRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class UpdateBizConditionRequestCommand(DaraModel):
    def __init__(
        self,
        biz_entity_id: int = None,
        description: str = None,
        display_name: str = None,
        logics: List[main_models.UpdateBizConditionRequestCommandLogics] = None,
    ):
        # Required. The ID of the published business object or business activity in the current business unit. You must pass the original ID even if you only modify the description. You can switch entities only in the DRAFT state. When switching, you must pass the complete Logics.
        # 
        # This parameter is required.
        self.biz_entity_id = biz_entity_id
        # Optional. The business meaning. If omitted, the current description is retained.
        self.description = description
        # Optional. The new Chinese name. You must retain other required parameters even if you only modify the Chinese name.
        self.display_name = display_name
        # Optional. If omitted, the current logic is retained. If provided, it must be non-empty and fully replace the logic for each time period. Configure each time period only once. Only full-time filter logic is supported. Segmented logic is not supported.
        self.logics = logics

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
                temp_model = main_models.UpdateBizConditionRequestCommandLogics()
                self.logics.append(temp_model.from_map(k1))

        return self

class UpdateBizConditionRequestCommandLogics(DaraModel):
    def __init__(
        self,
        expression: str = None,
        model_id: int = None,
    ):
        # Required. The filter expression based on the source field of this item, such as pay_status = 1. Do not include WHERE or a complete SELECT statement.
        # 
        # This parameter is required.
        self.expression = expression
        # Required. For a business object, select its associated dimension table. For a business activity, select its associated fact table. Pass the ID of a submitted logical table that you have permissions to view. Configure one logic for each time period. Streaming tables are not supported.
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

