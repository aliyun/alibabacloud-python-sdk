# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateEnumDimTableRequest(DaraModel):
    def __init__(
        self,
        command: main_models.UpdateEnumDimTableRequestCommand = None,
        model_id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. Pass this parameter as a JSON object. Specify at least one field to be modified. Fields that are not passed retain their original values. Example: {"EnumValues":[{"Value":"1","Description":"Valid"},{"Value":"0","Description":"Invalid"}]}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command = command
        # Required. The ModelId of the enumeration dimension table. You can obtain this value from the DIM row in the response of CreateDimTable or ListLogicalTables. This parameter is only applicable to ENUM_DIM.
        # 
        # This parameter is required.
        self.model_id = model_id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator user ID.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In basic mode, operations are performed in the production environment. In standard mode, operations are performed in the development environment. You do not need to pass the Env parameter.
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

        if self.model_id is not None:
            result['ModelId'] = self.model_id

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
            temp_model = main_models.UpdateEnumDimTableRequestCommand()
            self.command = temp_model.from_map(m.get('Command'))

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

class UpdateEnumDimTableRequestCommand(DaraModel):
    def __init__(
        self,
        description: str = None,
        display_name: str = None,
        enum_values: List[main_models.UpdateEnumDimTableRequestCommandEnumValues] = None,
    ):
        # Optional. The business meaning. If omitted, the current description is retained. You can pass an empty string to clear it. Maximum length: 1,000 characters.
        self.description = description
        # Optional. The new Chinese name. If you only modify the Chinese name, you must still retain other required parameters. Maximum length: 128 characters.
        self.display_name = display_name
        # Optional. If omitted, the original values are retained. If passed, it must be non-empty and contain all values to be retained. Values not listed will be removed. Each item contains Value and Description, for example, [{"Value":"1","Description":"Valid"}].
        self.enum_values = enum_values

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
        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        result['EnumValues'] = []
        if self.enum_values is not None:
            for k1 in self.enum_values:
                result['EnumValues'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        self.enum_values = []
        if m.get('EnumValues') is not None:
            for k1 in m.get('EnumValues'):
                temp_model = main_models.UpdateEnumDimTableRequestCommandEnumValues()
                self.enum_values.append(temp_model.from_map(k1))

        return self

class UpdateEnumDimTableRequestCommandEnumValues(DaraModel):
    def __init__(
        self,
        description: str = None,
        value: str = None,
    ):
        # Required. The non-empty business meaning of the current enumeration value, such as "Paid". Fill this in separately from the description of the dimension itself.
        # 
        # This parameter is required.
        self.description = description
        # Required. A non-empty and unique string for the enumeration value, such as "1". When updating the description of an existing value, retain the original Value.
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

