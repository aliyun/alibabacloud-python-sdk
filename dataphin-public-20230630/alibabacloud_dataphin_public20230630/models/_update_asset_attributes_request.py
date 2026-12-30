# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateAssetAttributesRequest(DaraModel):
    def __init__(
        self,
        op_tenant_id: int = None,
        op_user_id: str = None,
        update_command: main_models.UpdateAssetAttributesRequestUpdateCommand = None,
    ):
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the user who performs the operation.
        self.op_user_id = op_user_id
        # The update command.
        # 
        # This parameter is required.
        self.update_command = update_command

    def validate(self):
        if self.update_command:
            self.update_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.update_command is not None:
            result['UpdateCommand'] = self.update_command.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('UpdateCommand') is not None:
            temp_model = main_models.UpdateAssetAttributesRequestUpdateCommand()
            self.update_command = temp_model.from_map(m.get('UpdateCommand'))

        return self

class UpdateAssetAttributesRequestUpdateCommand(DaraModel):
    def __init__(
        self,
        asset_attribute_update_list: List[main_models.UpdateAssetAttributesRequestUpdateCommandAssetAttributeUpdateList] = None,
    ):
        # The list of asset attributes to update. You can update up to 50 assets at a time.
        # 
        # This parameter is required.
        self.asset_attribute_update_list = asset_attribute_update_list

    def validate(self):
        if self.asset_attribute_update_list:
            for v1 in self.asset_attribute_update_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AssetAttributeUpdateList'] = []
        if self.asset_attribute_update_list is not None:
            for k1 in self.asset_attribute_update_list:
                result['AssetAttributeUpdateList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.asset_attribute_update_list = []
        if m.get('AssetAttributeUpdateList') is not None:
            for k1 in m.get('AssetAttributeUpdateList'):
                temp_model = main_models.UpdateAssetAttributesRequestUpdateCommandAssetAttributeUpdateList()
                self.asset_attribute_update_list.append(temp_model.from_map(k1))

        return self

class UpdateAssetAttributesRequestUpdateCommandAssetAttributeUpdateList(DaraModel):
    def __init__(
        self,
        attribute_list: List[main_models.UpdateAssetAttributesRequestUpdateCommandAssetAttributeUpdateListAttributeList] = None,
        guid: str = None,
    ):
        # The list of attributes to update. The same attribute code cannot be repeated. Asset and profiling report attributes are configured separately. When you modify one group, you must pass the scope options for that group. The unmodified group retains its original values.
        # 
        # This parameter is required.
        self.attribute_list = attribute_list
        # The globally unique identifier (GUID) of the asset. You can obtain the GUID by calling operations such as ListCatalogAssets and GetTableColumnByTableGuids.
        # 
        # This parameter is required.
        self.guid = guid

    def validate(self):
        if self.attribute_list:
            for v1 in self.attribute_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AttributeList'] = []
        if self.attribute_list is not None:
            for k1 in self.attribute_list:
                result['AttributeList'].append(k1.to_map() if k1 else None)

        if self.guid is not None:
            result['Guid'] = self.guid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attribute_list = []
        if m.get('AttributeList') is not None:
            for k1 in m.get('AttributeList'):
                temp_model = main_models.UpdateAssetAttributesRequestUpdateCommandAssetAttributeUpdateListAttributeList()
                self.attribute_list.append(temp_model.from_map(k1))

        if m.get('Guid') is not None:
            self.guid = m.get('Guid')

        return self

class UpdateAssetAttributesRequestUpdateCommandAssetAttributeUpdateListAttributeList(DaraModel):
    def __init__(
        self,
        attribute_code: str = None,
        values: List[str] = None,
    ):
        # The attribute code. The code is case-sensitive. You can query common attributes by calling GetAssetTypeAttributeCodes. The codes for the asset visibility scope options, user IDs, and user group IDs are shelve_view_scope_type, shelve_view_scope_user_ids, and shelve_view_scope_user_groups. The codes for the data profiling report visibility scope are profiling_report_view_scope_type, profiling_report_view_scope_user_ids, and profiling_report_view_scope_user_groups. The attribute code must match the AttributeCode returned by GetAssetTypeAttributeCodes.
        # 
        # This parameter is required.
        self.attribute_code = attribute_code
        # The list of attribute values. Pass values for common attributes according to the original rules. Pass only one value for scope options. Both assets and reports support ALL_USERS_CAN_VIEW (visible to all users) and PART_USERS_CAN_VIEW (visible to some users). Only assets support PART_USERS_CAN_NOT_VIEW (invisible to some users). Only reports support ALL_USERS_CAN_NOT_VIEW (invisible to all users). The list for each group is replaced as a whole. Omitting the user or user group list is equivalent to passing an empty array [], which clears the corresponding list. For the partial users option, you must specify at least one user or user group, with a maximum of 500 items in total for each group. The all users option does not allow a non-empty list. For single-value attributes, pass one element. For multi-value attributes, you can pass multiple elements. Pass an empty array [] to clear the attribute value.
        # 
        # This parameter is required.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_code is not None:
            result['AttributeCode'] = self.attribute_code

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeCode') is not None:
            self.attribute_code = m.get('AttributeCode')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

