# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class UpdateBizEntityRequest(DaraModel):
    def __init__(
        self,
        op_tenant_id: int = None,
        op_user_id: str = None,
        update_command: main_models.UpdateBizEntityRequestUpdateCommand = None,
    ):
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The user ID of the operator.
        self.op_user_id = op_user_id
        # The update request.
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
            temp_model = main_models.UpdateBizEntityRequestUpdateCommand()
            self.update_command = temp_model.from_map(m.get('UpdateCommand'))

        return self

class UpdateBizEntityRequestUpdateCommand(DaraModel):
    def __init__(
        self,
        biz_object: main_models.UpdateBizEntityRequestUpdateCommandBizObject = None,
        biz_process: main_models.UpdateBizEntityRequestUpdateCommandBizProcess = None,
        biz_unit_id: int = None,
        data_domain_id: int = None,
        id: int = None,
        type: str = None,
    ):
        # The business object.
        self.biz_object = biz_object
        # The business activity.
        self.biz_process = biz_process
        # The ID of the business unit to which the business activity belongs.
        # 
        # This parameter is required.
        self.biz_unit_id = biz_unit_id
        # The ID of the data domain to which the business activity belongs.
        # 
        # This parameter is required.
        self.data_domain_id = data_domain_id
        # The business entity ID.
        # 
        # This parameter is required.
        self.id = id
        # The business entity type. Refer to the Create business entity operation.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.biz_object:
            self.biz_object.validate()
        if self.biz_process:
            self.biz_process.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_object is not None:
            result['BizObject'] = self.biz_object.to_map()

        if self.biz_process is not None:
            result['BizProcess'] = self.biz_process.to_map()

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.id is not None:
            result['Id'] = self.id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizObject') is not None:
            temp_model = main_models.UpdateBizEntityRequestUpdateCommandBizObject()
            self.biz_object = temp_model.from_map(m.get('BizObject'))

        if m.get('BizProcess') is not None:
            temp_model = main_models.UpdateBizEntityRequestUpdateCommandBizProcess()
            self.biz_process = temp_model.from_map(m.get('BizProcess'))

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class UpdateBizEntityRequestUpdateCommandBizProcess(DaraModel):
    def __init__(
        self,
        biz_event_entity_id_list: List[int] = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
        owner_user_id: str = None,
        pre_biz_process_id_list: List[int] = None,
        ref_biz_entity_id_list: List[int] = None,
    ):
        # Valid only when the current entity is a business flow activity. The list of IDs of business event activities included in the business flow activity.
        self.biz_event_entity_id_list = biz_event_entity_id_list
        # The description of the business activity. The description can be up to 128 characters in length.
        self.description = description
        # The name of the business activity. The name can be up to 64 characters in length and can contain only Chinese characters, letters, digits, underscores, and hyphens.
        # 
        # This parameter is required.
        self.display_name = display_name
        # The code name of the business activity. The name can be up to 64 characters in length and can contain only letters, digits, and underscores. For the ADB_PG engine, the code name can be up to 40 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The user ID of the business activity owner.
        # 
        # This parameter is required.
        self.owner_user_id = owner_user_id
        # The preceding business flow activities of the business flow activity.
        self.pre_biz_process_id_list = pre_biz_process_id_list
        # The list of IDs of associated online business entities. If this parameter is not specified, the original values are cleared.
        self.ref_biz_entity_id_list = ref_biz_entity_id_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_event_entity_id_list is not None:
            result['BizEventEntityIdList'] = self.biz_event_entity_id_list

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_user_id is not None:
            result['OwnerUserId'] = self.owner_user_id

        if self.pre_biz_process_id_list is not None:
            result['PreBizProcessIdList'] = self.pre_biz_process_id_list

        if self.ref_biz_entity_id_list is not None:
            result['RefBizEntityIdList'] = self.ref_biz_entity_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizEventEntityIdList') is not None:
            self.biz_event_entity_id_list = m.get('BizEventEntityIdList')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerUserId') is not None:
            self.owner_user_id = m.get('OwnerUserId')

        if m.get('PreBizProcessIdList') is not None:
            self.pre_biz_process_id_list = m.get('PreBizProcessIdList')

        if m.get('RefBizEntityIdList') is not None:
            self.ref_biz_entity_id_list = m.get('RefBizEntityIdList')

        return self

class UpdateBizEntityRequestUpdateCommandBizObject(DaraModel):
    def __init__(
        self,
        clear_parent: bool = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
        owner_user_id: str = None,
        parent_id: int = None,
        ref_biz_entity_id_list: List[int] = None,
    ):
        # Specifies whether to remove the parent-child relationship. Set this parameter to true only when removing the inheritance of a common business object, and omit ParentId. Specifying both is rejected. If this parameter is omitted or set to false, the inheritance is not actively removed. Inheritance cannot be removed if a logical table is associated.
        self.clear_parent = clear_parent
        # The description of the business object. The description can be up to 128 characters in length.
        self.description = description
        # The name of the business object. The name can be up to 64 characters in length and can contain only Chinese characters, letters, digits, underscores, and hyphens.
        # 
        # This parameter is required.
        self.display_name = display_name
        # The code name of the business object. The name can be up to 64 characters in length and can contain only letters, digits, and underscores. For the ADB_PG engine, the code name can be up to 40 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The user ID of the business object owner.
        # 
        # This parameter is required.
        self.owner_user_id = owner_user_id
        # The inheritance entity information of the business object. Only common business objects can be configured with inheritance entities, and they can only inherit online business objects.
        self.parent_id = parent_id
        # The list of IDs of associated online business entities. If this parameter is not specified, the original values are cleared.
        self.ref_biz_entity_id_list = ref_biz_entity_id_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clear_parent is not None:
            result['ClearParent'] = self.clear_parent

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        if self.owner_user_id is not None:
            result['OwnerUserId'] = self.owner_user_id

        if self.parent_id is not None:
            result['ParentId'] = self.parent_id

        if self.ref_biz_entity_id_list is not None:
            result['RefBizEntityIdList'] = self.ref_biz_entity_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClearParent') is not None:
            self.clear_parent = m.get('ClearParent')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OwnerUserId') is not None:
            self.owner_user_id = m.get('OwnerUserId')

        if m.get('ParentId') is not None:
            self.parent_id = m.get('ParentId')

        if m.get('RefBizEntityIdList') is not None:
            self.ref_biz_entity_id_list = m.get('RefBizEntityIdList')

        return self

