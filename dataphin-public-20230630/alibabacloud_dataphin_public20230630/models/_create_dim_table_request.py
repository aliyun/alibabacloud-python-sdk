# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class CreateDimTableRequest(DaraModel):
    def __init__(
        self,
        command: main_models.CreateDimTableRequestCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. Pass as a JSON object. Example: {"BizObjectId":101,"Name":"dim_customer","DisplayName":"Customer Dimension","PeriodType":"DAY"}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator ID.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the destination project. Basic mode operates on the production environment, and standard mode operates on the development environment. You do not need to specify Env.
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
            temp_model = main_models.CreateDimTableRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class CreateDimTableRequestCommand(DaraModel):
    def __init__(
        self,
        biz_object_id: int = None,
        description: str = None,
        display_name: str = None,
        enum_values: List[main_models.CreateDimTableRequestCommandEnumValues] = None,
        name: str = None,
        period_type: str = None,
    ):
        # Required. The ID of an online common, enumeration, or virtual business object in the current business unit. Do not pass a dimension table ID or a hierarchical business object.
        # 
        # This parameter is required.
        self.biz_object_id = biz_object_id
        # Optional. The business meaning.
        self.description = description
        # Required. A non-empty Chinese name used for display in the product interface and search by name.
        # 
        # This parameter is required.
        self.display_name = display_name
        # Required and non-empty for enumeration dimensions. Omit this parameter for common and virtual dimensions. Do not pass a non-empty list. Each item contains Value and Description. Example: [{"Value":"1","Description":"Valid"}].
        self.enum_values = enum_values
        # Required. The complete English name. Use the table naming conventions of the destination project, include the required prefixes, and avoid duplicating existing table names.
        # 
        # This parameter is required.
        self.name = name
        # Required for common dimensions. Valid values: DAY, HOUR, and MINUTE. The actual valid values depend on the project settings. Enumeration and virtual dimensions only use DAY. We recommend that you omit this parameter for enumeration and virtual dimensions. Default value: DAY.
        self.period_type = period_type

    def validate(self):
        if self.enum_values:
            for v1 in self.enum_values:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_object_id is not None:
            result['BizObjectId'] = self.biz_object_id

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        result['EnumValues'] = []
        if self.enum_values is not None:
            for k1 in self.enum_values:
                result['EnumValues'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizObjectId') is not None:
            self.biz_object_id = m.get('BizObjectId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        self.enum_values = []
        if m.get('EnumValues') is not None:
            for k1 in m.get('EnumValues'):
                temp_model = main_models.CreateDimTableRequestCommandEnumValues()
                self.enum_values.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        return self

class CreateDimTableRequestCommandEnumValues(DaraModel):
    def __init__(
        self,
        description: str = None,
        value: str = None,
    ):
        # Required. The non-empty business meaning of the current enumeration value, such as "Paid". Enter this separately from the description of the dimension itself.
        # 
        # This parameter is required.
        self.description = description
        # Required. A non-empty and unique string for the enumeration value, such as "1". Retain the original Value when updating the description of an existing value.
        # 
        # This parameter is required.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

