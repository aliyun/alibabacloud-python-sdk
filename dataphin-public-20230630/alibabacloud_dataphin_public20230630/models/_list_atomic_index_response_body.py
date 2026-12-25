# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListAtomicIndexResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListAtomicIndexResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. A value of OK indicates that the request is normal.
        self.code = code
        # The paginated results of atomic metrics. The record list is in Data.Data, and the total count is in Data.TotalCount.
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
            temp_model = main_models.ListAtomicIndexResponseBodyData()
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

class ListAtomicIndexResponseBodyData(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListAtomicIndexResponseBodyDataData] = None,
        total_count: int = None,
    ):
        # The atomic metric records on the current page. The Id of each item can be used to query details. The last page may contain fewer records than the PageSize value.
        self.data = data
        # The total number of records that meet the conditions. If DoNotCount is set to true, this value is not used to determine the last page.
        self.total_count = total_count

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListAtomicIndexResponseBodyDataData()
                self.data.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAtomicIndexResponseBodyDataData(DaraModel):
    def __init__(
        self,
        approval_process_id: int = None,
        approval_status: str = None,
        atom_index_logic: str = None,
        atom_index_type: str = None,
        atomic_index_logics: List[main_models.ListAtomicIndexResponseBodyDataDataAtomicIndexLogics] = None,
        biz_entity: main_models.ListAtomicIndexResponseBodyDataDataBizEntity = None,
        biz_entity_id: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_cn: str = None,
        biz_unit_id: int = None,
        biz_unit_name: str = None,
        cn: str = None,
        data_domain: main_models.ListAtomicIndexResponseBodyDataDataDataDomain = None,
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
        # The flow instance identity associated after entering the approval flow. This parameter can be empty if no approval is initiated.
        self.approval_process_id = approval_process_id
        # Returned when an approval record exists. Valid values:
        # - INIT: Initial.
        # - APPROVING: Approving.
        # - AGREE: Approved.
        # - REJECT: Rejected.
        # - FAILED: Failed.
        # - REVOKE: Revoked.
        self.approval_status = approval_status
        # Describes the aggregation or derivation calculation method. If multiple calculation logics exist, refer to the items in AtomicIndexLogics.
        self.atom_index_logic = atom_index_logic
        # The type of the atomic metric. Valid values:
        # - PROTO: Common atomic metric.
        # - DERIVED: Derived atomic metric.
        self.atom_index_type = atom_index_type
        # The calculation logics of the atomic metric for each period. Select the corresponding item based on PeriodType. For common metrics, view the source table. For derived atomic metrics, view the referenced parent metrics.
        self.atomic_index_logics = atomic_index_logics
        # The information about the associated business entity. Type distinguishes between business objects and business processes, and SubdividedType provides the subdivided type.
        self.biz_entity = biz_entity
        # The identifier of the associated business object or business activity. For entity categories, refer to BizEntity.Type.
        self.biz_entity_id = biz_entity_id
        # The user ID of the business owner responsible for the business logic.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The Chinese name of the business unit used for display purposes. Use BizUnitId for queries.
        self.biz_unit_cn = biz_unit_cn
        # The ID of the business unit to which the entity belongs. This can be used to restrict the list query scope.
        self.biz_unit_id = biz_unit_id
        # The English name of the business unit to which the object belongs. This may differ from the project name.
        self.biz_unit_name = biz_unit_name
        # The Chinese name of the atomic metric used for UI display. For the corresponding English name, refer to Name.
        self.cn = cn
        # The information about the data domain to which the entity belongs, including the ID and name of the current level and the ID of the parent data domain. This can be used to determine business ownership.
        self.data_domain = data_domain
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The data type of the calculation result, such as BIGINT, DOUBLE, or STRING. The specific type is determined by the metric definition and the computing engine.
        self.data_type = data_type
        # The business meaning or usage instructions of the atomic metric. This field can be empty if not specified.
        self.des = des
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The object ID used to query the details of the atomic metric. Pass this value to the Id parameter of GetAtomicIndex.
        self.id = id
        # Specifies whether this calculation logic supports accumulation. A value of true indicates that accumulation is supported. A value of false indicates that the calculation results cannot be directly accumulated.
        self.is_acc_sum = is_acc_sum
        # The ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the user who last modified this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # Specifies whether calculation logic is configured. If the value is true, view the itemized logic by period. If the value is false, queries from the same source may not have available groups.
        self.logic_switch = logic_switch
        # Select GetDimTable or GetFactTable based on ModelType, and pass this value as ModelId. Composite logics may not have a single source.
        self.model_id = model_id
        # The type of the source logical table. Used to select the source details API operation. Valid values:
        # - DIM: Dimension table.
        # - DWD: Fact table.
        self.model_type = model_type
        # The English name that identifies the atomic metric. To display the Chinese name, read the Cn field.
        self.name = name
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The list of parent atomic metric IDs associated with a derived atomic metric. This field can be empty for regular metrics. For period-based dependencies, refer to AtomicIndexLogics.
        self.parent_ids = parent_ids
        # The list of available calculation period types for the metric, such as 1 day, 2 hours, or 3 minutes. The specific logic is distinguished by PeriodType in AtomicIndexLogics.
        self.period_types = period_types
        # The display name of the project to which the object belongs.
        self.project_cn = project_cn
        # The identifier of the project to which the object belongs. Pass this value together with Env when querying the object.
        self.project_id = project_id
        # The name of the project to which the object belongs. Use the corresponding project ID when calling the details API operation.
        self.project_name = project_name
        # The project to which the source logical table belongs. It is used together with ModelId when querying source tables.
        self.source_model_project_id = source_model_project_id
        # Identifies the source path and attribute name referenced by the logic. This can be empty if no path is involved.
        self.source_path_attribute = source_path_attribute
        # The development status. Valid values: 0: Draft. 1: Submitting. 2: Submitted. 100: In development. After a task is submitted in the development environment, it must be separately published to the production environment.
        self.status = status
        # The ID of the tenant to which this record belongs.
        self.tenant_id = tenant_id
        # The ID of the attribute used as the business time in the source logical table. It corresponds to Id in AttributeList.
        self.time_col_attribute_id = time_col_attribute_id
        # The date and time format used when reading the business time field.
        self.time_col_format = time_col_format
        # The identifier of the measurement unit configured for the metric. It may be empty if no unit is configured.
        self.unit_id = unit_id
        # The display unit used for result values. It may be empty if no unit is configured.
        self.unit_name = unit_name
        # The default value in the current modeling creation process is 0. For the specific unit, refer to UnitId and UnitName.
        self.unit_type = unit_type
        # The list of attributes referenced by the calculation expression. This is used to verify the logical attribute dependencies.
        self.used_attributes = used_attributes
        # The list of field names referenced by the calculation expression. The field names may include the source table prefix, such as fct_c21c3ac0af.rpc_amount.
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
                temp_model = main_models.ListAtomicIndexResponseBodyDataDataAtomicIndexLogics()
                self.atomic_index_logics.append(temp_model.from_map(k1))

        if m.get('BizEntity') is not None:
            temp_model = main_models.ListAtomicIndexResponseBodyDataDataBizEntity()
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
            temp_model = main_models.ListAtomicIndexResponseBodyDataDataDataDomain()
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

class ListAtomicIndexResponseBodyDataDataDataDomain(DaraModel):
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
        # The English abbreviation configured for the data domain. This can be used to identify the data domain part in naming.
        self.abbreviation = abbreviation
        # The user ID of the business owner responsible for the business logic.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The ID of the business unit to which the entity belongs. This can be used to restrict the list query scope.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the data domain used for UI display. For the corresponding English name, refer to Name.
        self.cn = cn
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the data domain. This field can be empty if not specified.
        self.des = des
        # The Chinese path that includes the names of parent data domains.
        self.full_cn = full_cn
        # The English path that includes the names of parent data domains.
        self.full_name = full_name
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The unique identifier of the data domain within its scope.
        self.id = id
        # The ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the user who last modified this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The English name that identifies the data domain. To display the Chinese name, read the Cn field.
        self.name = name
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The ID of the direct parent used to build the data domain hierarchy. Top-level domains may not have a parent.
        self.parent_data_domain_id = parent_data_domain_id
        # The ID of the tenant to which this record belongs.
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

class ListAtomicIndexResponseBodyDataDataBizEntity(DaraModel):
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
        # The flow instance identity associated after entering the approval flow. This parameter can be empty if no approval is initiated.
        self.approval_process_id = approval_process_id
        # Returned when an approval record exists. Valid values:
        # - INIT: Initial.
        # - APPROVING: Approving.
        # - AGREE: Approved.
        # - REJECT: Rejected.
        # - FAILED: Failed.
        # - REVOKE: Revoked.
        self.approval_status = approval_status
        # The user ID of the business owner responsible for the business logic.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The ID of the business unit to which the entity belongs. This can be used to restrict the list query scope.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the business entity displayed in the console. For the English name, see Name.
        self.cn = cn
        # The ID of the data domain to which the entity belongs. This field is used separately from the business unit ID.
        self.data_domain_id = data_domain_id
        # The user ID of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the business entity. This field can be empty if not specified.
        self.des = des
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The unique identifier of the business entity within its scope.
        self.id = id
        # The ID of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the user who last modified this record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The English name of the business entity. To display the Chinese name, read the Cn field.
        self.name = name
        # Valid values:
        # - SUBMITTED: Submitted.
        # - APPROVING: Under approval.
        # - PUBLISHED: Published.
        # - REJECT: Rejected.
        self.online_status = online_status
        # The user ID of the O&M owner responsible for daily operations and maintenance.
        self.ops_owner = ops_owner
        # The display name of the O&M owner for this record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user ID of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner for this record. Use Owner to identify the user.
        self.owner_name = owner_name
        # Valid values:
        # - 0: Draft.
        # - 1: Submitting.
        # - 2: Submitted.
        # - 100: Developing.
        # - 200: Publishing.
        # - 201: Published.
        # For the online status, refer to OnlineStatus.
        self.status = status
        # Valid values for business objects:
        # - NORMAL: Normal.
        # - ENUM: Enumeration.
        # - VIRTUAL: Virtual.
        # - HIERARCHY: Hierarchy.
        # Valid values for business activities:
        # - BIZ_EVENT: Event.
        # - BIZ_SNAPSHOT: Snapshot.
        # - BIZ_PROCESS: Process.
        self.subdivided_type = subdivided_type
        # The ID of the tenant to which this record belongs.
        self.tenant_id = tenant_id
        # Valid values:
        # - BIZ_OBJECT: Business object.
        # - BIZ_PROCESS: Business activity.
        # For specific subtypes, refer to SubdividedType.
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

class ListAtomicIndexResponseBodyDataDataAtomicIndexLogics(DaraModel):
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
        # The ID of the associated atomic metric. You can pass this value to the Id parameter of GetAtomicIndex.
        self.atom_index_id = atom_index_id
        # Describes the aggregation or derivation calculation method. If multiple calculation logics exist, refer to the items in AtomicIndexLogics.
        self.atom_index_logic = atom_index_logic
        # Represents the referenced metric by using the business unit and atomic metric names. This can be used to distinguish references with the same name across different business units.
        self.atom_index_logic_by_biz_unit_and_name = atom_index_logic_by_biz_unit_and_name
        # Displays the referenced atomic metrics by name to facilitate the understanding of the derivation calculation logic.
        self.atom_index_logic_by_name = atom_index_logic_by_name
        # The time column configured for the associated business process. This may differ from the time column specified for the metric.
        self.biz_process_time_column_name = biz_process_time_column_name
        # Distinguishes multiple calculation logics for the same object. This cannot be used as the ID of the object itself.
        self.id = id
        # Specifies whether this calculation logic supports accumulation. A value of true indicates that accumulation is supported. A value of false indicates that the calculation results cannot be directly accumulated.
        self.is_acc_sum = is_acc_sum
        # The list of atomic metric IDs directly referenced by the calculation logic. You can use GetAtomicIndex to query each item.
        self.logic_source_ids = logic_source_ids
        # Select GetDimTable or GetFactTable based on ModelType, and pass this value as ModelId. Composite logics may not have a single source.
        self.model_id = model_id
        # The name of the source table used by the current calculation logic. When crossing projects, use this in combination with ModelProjectId for positioning.
        self.model_name = model_name
        # The project ID used when querying the table referenced by this logic. This may differ from the project to which the metric or restriction belongs.
        self.model_project_id = model_project_id
        # The type of the source logical table. Used to select the source details API operation. Valid values:
        # - DIM: Dimension table.
        # - DWD: Fact table.
        self.model_type = model_type
        # The list of parent atomic metric IDs referenced by this logic. You can call GetAtomicIndex for each item to view the upstream calculation logic.
        self.parent_atomic_index_ids = parent_atomic_index_ids
        # The calculation period type. Select the corresponding calculation logic based on the period. Valid values:
        # - 1: Day.
        # - 2: Hour.
        # - 3: Minute.
        self.period_type = period_type
        # Identifies the source path and attribute name referenced by the logic. This can be empty if no path is involved.
        self.source_path_attribute = source_path_attribute
        # The time field identifier for the current logic, which corresponds to the attribute ID of the source table.
        self.time_column = time_column
        # The English name of the source field used by the current logic to divide the statistical time.
        self.time_column_name = time_column_name
        # The format used when interpreting the values of the time field for this logic.
        self.time_format = time_format
        # The list of attributes referenced by the calculation expression. This is used to verify the logical attribute dependencies.
        self.used_attributes = used_attributes
        # The list of field names referenced by the calculation expression. The field names may include the source table prefix, such as fct_c21c3ac0af.rpc_amount.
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

