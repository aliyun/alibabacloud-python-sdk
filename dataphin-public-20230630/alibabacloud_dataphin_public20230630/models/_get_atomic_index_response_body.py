# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetAtomicIndexResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetAtomicIndexResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. A value of OK indicates that the request is successful.
        self.code = code
        # The atomic metric details.
        self.data = data
        # The HTTP status code returned by the backend.
        self.http_status_code = http_status_code
        # The error message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetAtomicIndexResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetAtomicIndexResponseBodyData(DaraModel):
    def __init__(
        self,
        approval_process_id: int = None,
        approval_status: str = None,
        atom_index_logic: str = None,
        atom_index_type: str = None,
        atomic_index_logics: List[main_models.GetAtomicIndexResponseBodyDataAtomicIndexLogics] = None,
        biz_entity: main_models.GetAtomicIndexResponseBodyDataBizEntity = None,
        biz_entity_id: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_cn: str = None,
        biz_unit_id: int = None,
        biz_unit_name: str = None,
        cn: str = None,
        data_domain: main_models.GetAtomicIndexResponseBodyDataDataDomain = None,
        data_owner: str = None,
        data_owner_name: str = None,
        data_type: str = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        is_acc_sum: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        logic_switch: bool = None,
        model_id: int = None,
        model_type: str = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        parent_ids: List[int] = None,
        period_types: List[int] = None,
        project_cn: str = None,
        project_id: int = None,
        project_name: str = None,
        source_model_project_id: int = None,
        source_path_attribute: str = None,
        status: int = None,
        tenant_id: int = None,
        time_col_attribute_id: int = None,
        time_col_format: str = None,
        unit_id: int = None,
        unit_name: str = None,
        unit_type: int = None,
        used_attributes: List[str] = None,
        used_fields: List[str] = None,
    ):
        # The approval ID.
        self.approval_process_id = approval_process_id
        # The approval status.
        self.approval_status = approval_status
        # The calculation logic of the atomic metric.
        self.atom_index_logic = atom_index_logic
        # The atomic metric type. Valid values: PROTO (atomic metric) and DERIVED (derived atomic metric).
        self.atom_index_type = atom_index_type
        # The list of calculation logics for each period of the atomic metric.
        self.atomic_index_logics = atomic_index_logics
        # The business entity to which the atomic metric belongs.
        self.biz_entity = biz_entity
        # The ID of the associated business entity.
        self.biz_entity_id = biz_entity_id
        # The identifier of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The Chinese name of the associated business unit.
        self.biz_unit_cn = biz_unit_cn
        # The ID of the associated business unit.
        self.biz_unit_id = biz_unit_id
        # The name of the associated business unit.
        self.biz_unit_name = biz_unit_name
        # The Chinese name of the atomic metric.
        self.cn = cn
        # The data domain to which the atomic metric belongs.
        self.data_domain = data_domain
        # The identifier of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The data type of the atomic metric.
        self.data_type = data_type
        # The description of the atomic metric.
        self.des = des
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The ID of the atomic metric.
        self.id = id
        # Specifies whether the atomic metric is accumulative.
        self.is_acc_sum = is_acc_sum
        # The identifier of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The compute logic switch.
        self.logic_switch = logic_switch
        # The ID of the source model.
        self.model_id = model_id
        # The type of the source model.
        self.model_type = model_type
        # The name of the atomic metric.
        self.name = name
        # The identifier of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The identifier of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The list of parent atomic metric IDs.
        self.parent_ids = parent_ids
        # The list of period type codes for the atomic metric.
        self.period_types = period_types
        # The Chinese name of the associated project.
        self.project_cn = project_cn
        # The ID of the associated project.
        self.project_id = project_id
        # The name of the associated project.
        self.project_name = project_name
        # The ID of the project to which the source model belongs.
        self.source_model_project_id = source_model_project_id
        # The source attribute path.
        self.source_path_attribute = source_path_attribute
        # The status code of the atomic metric.
        self.status = status
        # The ID of the tenant.
        self.tenant_id = tenant_id
        # The attribute ID of the time column.
        self.time_col_attribute_id = time_col_attribute_id
        # The format of the time column.
        self.time_col_format = time_col_format
        # The ID of the measurement unit.
        self.unit_id = unit_id
        # The name of the measurement unit.
        self.unit_name = unit_name
        # The measurement unit type code.
        self.unit_type = unit_type
        # The list of attributes used by the atomic metric.
        self.used_attributes = used_attributes
        # The list of fields used by the atomic metric.
        self.used_fields = used_fields

    def validate(self):
        if self.atomic_index_logics:
            for v1 in self.atomic_index_logics:
                 if v1:
                    v1.validate()
        if self.biz_entity:
            self.biz_entity.validate()
        if self.data_domain:
            self.data_domain.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_process_id is not None:
            result['ApprovalProcessId'] = self.approval_process_id

        if self.approval_status is not None:
            result['ApprovalStatus'] = self.approval_status

        if self.atom_index_logic is not None:
            result['AtomIndexLogic'] = self.atom_index_logic

        if self.atom_index_type is not None:
            result['AtomIndexType'] = self.atom_index_type

        result['AtomicIndexLogics'] = []
        if self.atomic_index_logics is not None:
            for k1 in self.atomic_index_logics:
                result['AtomicIndexLogics'].append(k1.to_map() if k1 else None)

        if self.biz_entity is not None:
            result['BizEntity'] = self.biz_entity.to_map()

        if self.biz_entity_id is not None:
            result['BizEntityId'] = self.biz_entity_id

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_unit_cn is not None:
            result['BizUnitCn'] = self.biz_unit_cn

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.biz_unit_name is not None:
            result['BizUnitName'] = self.biz_unit_name

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_domain is not None:
            result['DataDomain'] = self.data_domain.to_map()

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.des is not None:
            result['Des'] = self.des

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.is_acc_sum is not None:
            result['IsAccSum'] = self.is_acc_sum

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.logic_switch is not None:
            result['LogicSwitch'] = self.logic_switch

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.name is not None:
            result['Name'] = self.name

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.parent_ids is not None:
            result['ParentIds'] = self.parent_ids

        if self.period_types is not None:
            result['PeriodTypes'] = self.period_types

        if self.project_cn is not None:
            result['ProjectCn'] = self.project_cn

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.source_model_project_id is not None:
            result['SourceModelProjectId'] = self.source_model_project_id

        if self.source_path_attribute is not None:
            result['SourcePathAttribute'] = self.source_path_attribute

        if self.status is not None:
            result['Status'] = self.status

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.time_col_attribute_id is not None:
            result['TimeColAttributeId'] = self.time_col_attribute_id

        if self.time_col_format is not None:
            result['TimeColFormat'] = self.time_col_format

        if self.unit_id is not None:
            result['UnitId'] = self.unit_id

        if self.unit_name is not None:
            result['UnitName'] = self.unit_name

        if self.unit_type is not None:
            result['UnitType'] = self.unit_type

        if self.used_attributes is not None:
            result['UsedAttributes'] = self.used_attributes

        if self.used_fields is not None:
            result['UsedFields'] = self.used_fields

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalProcessId') is not None:
            self.approval_process_id = m.get('ApprovalProcessId')

        if m.get('ApprovalStatus') is not None:
            self.approval_status = m.get('ApprovalStatus')

        if m.get('AtomIndexLogic') is not None:
            self.atom_index_logic = m.get('AtomIndexLogic')

        if m.get('AtomIndexType') is not None:
            self.atom_index_type = m.get('AtomIndexType')

        self.atomic_index_logics = []
        if m.get('AtomicIndexLogics') is not None:
            for k1 in m.get('AtomicIndexLogics'):
                temp_model = main_models.GetAtomicIndexResponseBodyDataAtomicIndexLogics()
                self.atomic_index_logics.append(temp_model.from_map(k1))

        if m.get('BizEntity') is not None:
            temp_model = main_models.GetAtomicIndexResponseBodyDataBizEntity()
            self.biz_entity = temp_model.from_map(m.get('BizEntity'))

        if m.get('BizEntityId') is not None:
            self.biz_entity_id = m.get('BizEntityId')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizUnitCn') is not None:
            self.biz_unit_cn = m.get('BizUnitCn')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('BizUnitName') is not None:
            self.biz_unit_name = m.get('BizUnitName')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataDomain') is not None:
            temp_model = main_models.GetAtomicIndexResponseBodyDataDataDomain()
            self.data_domain = temp_model.from_map(m.get('DataDomain'))

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsAccSum') is not None:
            self.is_acc_sum = m.get('IsAccSum')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('LogicSwitch') is not None:
            self.logic_switch = m.get('LogicSwitch')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('ParentIds') is not None:
            self.parent_ids = m.get('ParentIds')

        if m.get('PeriodTypes') is not None:
            self.period_types = m.get('PeriodTypes')

        if m.get('ProjectCn') is not None:
            self.project_cn = m.get('ProjectCn')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('SourceModelProjectId') is not None:
            self.source_model_project_id = m.get('SourceModelProjectId')

        if m.get('SourcePathAttribute') is not None:
            self.source_path_attribute = m.get('SourcePathAttribute')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('TimeColAttributeId') is not None:
            self.time_col_attribute_id = m.get('TimeColAttributeId')

        if m.get('TimeColFormat') is not None:
            self.time_col_format = m.get('TimeColFormat')

        if m.get('UnitId') is not None:
            self.unit_id = m.get('UnitId')

        if m.get('UnitName') is not None:
            self.unit_name = m.get('UnitName')

        if m.get('UnitType') is not None:
            self.unit_type = m.get('UnitType')

        if m.get('UsedAttributes') is not None:
            self.used_attributes = m.get('UsedAttributes')

        if m.get('UsedFields') is not None:
            self.used_fields = m.get('UsedFields')

        return self

class GetAtomicIndexResponseBodyDataDataDomain(DaraModel):
    def __init__(
        self,
        abbreviation: str = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        full_cn: str = None,
        full_name: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        parent_data_domain_id: int = None,
        tenant_id: int = None,
    ):
        # The abbreviation of the data domain.
        self.abbreviation = abbreviation
        # The identifier of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the associated business unit.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the data domain.
        self.cn = cn
        # The identifier of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the data domain.
        self.des = des
        # The full Chinese name of the data domain.
        self.full_cn = full_cn
        # The full name of the data domain.
        self.full_name = full_name
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The data domain ID.
        self.id = id
        # The identifier of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The name of the data endpoint.
        self.name = name
        # The identifier of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The identifier of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The ID of the parent data domain.
        self.parent_data_domain_id = parent_data_domain_id
        # The ID of the tenant.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.abbreviation is not None:
            result['Abbreviation'] = self.abbreviation

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        if self.full_cn is not None:
            result['FullCn'] = self.full_cn

        if self.full_name is not None:
            result['FullName'] = self.full_name

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.name is not None:
            result['Name'] = self.name

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.parent_data_domain_id is not None:
            result['ParentDataDomainId'] = self.parent_data_domain_id

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Abbreviation') is not None:
            self.abbreviation = m.get('Abbreviation')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('FullCn') is not None:
            self.full_cn = m.get('FullCn')

        if m.get('FullName') is not None:
            self.full_name = m.get('FullName')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('ParentDataDomainId') is not None:
            self.parent_data_domain_id = m.get('ParentDataDomainId')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetAtomicIndexResponseBodyDataBizEntity(DaraModel):
    def __init__(
        self,
        approval_process_id: str = None,
        approval_status: str = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_domain_id: int = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        online_status: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        status: int = None,
        subdivided_type: str = None,
        tenant_id: int = None,
        type: str = None,
    ):
        # The approval process ID.
        self.approval_process_id = approval_process_id
        # The approval status.
        self.approval_status = approval_status
        # The identifier of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the associated business unit.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the business entity.
        self.cn = cn
        # The ID of the data domain to which the business entity belongs.
        self.data_domain_id = data_domain_id
        # The identifier of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the business entity.
        self.des = des
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The ID of the business entity.
        self.id = id
        # The identifier of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The name of the business entity.
        self.name = name
        # The online status of the business entity.
        self.online_status = online_status
        # The identifier of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The identifier of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The status code of the business entity.
        self.status = status
        # The subdivided type of the business entity.
        self.subdivided_type = subdivided_type
        # The ID of the tenant.
        self.tenant_id = tenant_id
        # The type of the business entity.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_process_id is not None:
            result['ApprovalProcessId'] = self.approval_process_id

        if self.approval_status is not None:
            result['ApprovalStatus'] = self.approval_status

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.name is not None:
            result['Name'] = self.name

        if self.online_status is not None:
            result['OnlineStatus'] = self.online_status

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.status is not None:
            result['Status'] = self.status

        if self.subdivided_type is not None:
            result['SubdividedType'] = self.subdivided_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApprovalProcessId') is not None:
            self.approval_process_id = m.get('ApprovalProcessId')

        if m.get('ApprovalStatus') is not None:
            self.approval_status = m.get('ApprovalStatus')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OnlineStatus') is not None:
            self.online_status = m.get('OnlineStatus')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubdividedType') is not None:
            self.subdivided_type = m.get('SubdividedType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetAtomicIndexResponseBodyDataAtomicIndexLogics(DaraModel):
    def __init__(
        self,
        atom_index_id: int = None,
        atom_index_logic: str = None,
        atom_index_logic_by_biz_unit_and_name: str = None,
        atom_index_logic_by_name: str = None,
        biz_process_time_column_name: str = None,
        id: int = None,
        is_acc_sum: bool = None,
        logic_source_ids: List[int] = None,
        model_id: int = None,
        model_name: str = None,
        model_project_id: int = None,
        model_type: str = None,
        parent_atomic_index_ids: List[int] = None,
        period_type: int = None,
        source_path_attribute: str = None,
        time_column: int = None,
        time_column_name: str = None,
        time_format: str = None,
        used_attributes: List[str] = None,
        used_fields: List[str] = None,
    ):
        # The ID of the associated atomic metric.
        self.atom_index_id = atom_index_id
        # The calculation logic of the atomic metric.
        self.atom_index_logic = atom_index_logic
        # The calculation logic of the atomic metric represented by the business unit and name.
        self.atom_index_logic_by_biz_unit_and_name = atom_index_logic_by_biz_unit_and_name
        # The calculation logic of the atomic metric represented by the name.
        self.atom_index_logic_by_name = atom_index_logic_by_name
        # The name of the time column for the business process.
        self.biz_process_time_column_name = biz_process_time_column_name
        # The ID of the calculation logic.
        self.id = id
        # Specifies whether the calculation logic is accumulative.
        self.is_acc_sum = is_acc_sum
        # The list of source IDs for the calculation logic.
        self.logic_source_ids = logic_source_ids
        # The ID of the source model for the calculation logic.
        self.model_id = model_id
        # The name of the source model for the calculation logic.
        self.model_name = model_name
        # The ID of the project to which the source model of the calculation logic belongs.
        self.model_project_id = model_project_id
        # The type of the source model for the calculation logic.
        self.model_type = model_type
        # The list of parent atomic metric IDs.
        self.parent_atomic_index_ids = parent_atomic_index_ids
        # The code of the period type corresponding to the calculation logic.
        self.period_type = period_type
        # The source attribute path of the calculation logic.
        self.source_path_attribute = source_path_attribute
        # The ID of the time column for the calculation logic.
        self.time_column = time_column
        # The name of the time column for the calculation logic.
        self.time_column_name = time_column_name
        # The format of the time column for the calculation logic.
        self.time_format = time_format
        # The list of attributes used by the calculation logic.
        self.used_attributes = used_attributes
        # The list of fields used by the calculation logic.
        self.used_fields = used_fields

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.atom_index_id is not None:
            result['AtomIndexId'] = self.atom_index_id

        if self.atom_index_logic is not None:
            result['AtomIndexLogic'] = self.atom_index_logic

        if self.atom_index_logic_by_biz_unit_and_name is not None:
            result['AtomIndexLogicByBizUnitAndName'] = self.atom_index_logic_by_biz_unit_and_name

        if self.atom_index_logic_by_name is not None:
            result['AtomIndexLogicByName'] = self.atom_index_logic_by_name

        if self.biz_process_time_column_name is not None:
            result['BizProcessTimeColumnName'] = self.biz_process_time_column_name

        if self.id is not None:
            result['Id'] = self.id

        if self.is_acc_sum is not None:
            result['IsAccSum'] = self.is_acc_sum

        if self.logic_source_ids is not None:
            result['LogicSourceIds'] = self.logic_source_ids

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_project_id is not None:
            result['ModelProjectId'] = self.model_project_id

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.parent_atomic_index_ids is not None:
            result['ParentAtomicIndexIds'] = self.parent_atomic_index_ids

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.source_path_attribute is not None:
            result['SourcePathAttribute'] = self.source_path_attribute

        if self.time_column is not None:
            result['TimeColumn'] = self.time_column

        if self.time_column_name is not None:
            result['TimeColumnName'] = self.time_column_name

        if self.time_format is not None:
            result['TimeFormat'] = self.time_format

        if self.used_attributes is not None:
            result['UsedAttributes'] = self.used_attributes

        if self.used_fields is not None:
            result['UsedFields'] = self.used_fields

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomIndexId') is not None:
            self.atom_index_id = m.get('AtomIndexId')

        if m.get('AtomIndexLogic') is not None:
            self.atom_index_logic = m.get('AtomIndexLogic')

        if m.get('AtomIndexLogicByBizUnitAndName') is not None:
            self.atom_index_logic_by_biz_unit_and_name = m.get('AtomIndexLogicByBizUnitAndName')

        if m.get('AtomIndexLogicByName') is not None:
            self.atom_index_logic_by_name = m.get('AtomIndexLogicByName')

        if m.get('BizProcessTimeColumnName') is not None:
            self.biz_process_time_column_name = m.get('BizProcessTimeColumnName')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsAccSum') is not None:
            self.is_acc_sum = m.get('IsAccSum')

        if m.get('LogicSourceIds') is not None:
            self.logic_source_ids = m.get('LogicSourceIds')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelProjectId') is not None:
            self.model_project_id = m.get('ModelProjectId')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('ParentAtomicIndexIds') is not None:
            self.parent_atomic_index_ids = m.get('ParentAtomicIndexIds')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('SourcePathAttribute') is not None:
            self.source_path_attribute = m.get('SourcePathAttribute')

        if m.get('TimeColumn') is not None:
            self.time_column = m.get('TimeColumn')

        if m.get('TimeColumnName') is not None:
            self.time_column_name = m.get('TimeColumnName')

        if m.get('TimeFormat') is not None:
            self.time_format = m.get('TimeFormat')

        if m.get('UsedAttributes') is not None:
            self.used_attributes = m.get('UsedAttributes')

        if m.get('UsedFields') is not None:
            self.used_fields = m.get('UsedFields')

        return self

