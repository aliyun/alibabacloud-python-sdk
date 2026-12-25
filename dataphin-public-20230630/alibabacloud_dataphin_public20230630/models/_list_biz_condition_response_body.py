# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListBizConditionResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListBizConditionResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. OK indicates that the request is successful.
        self.code = code
        # The paginated results of business conditions. The record list is in Data.Data, and the total count is in Data.TotalCount.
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
            temp_model = main_models.ListBizConditionResponseBodyData()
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

class ListBizConditionResponseBodyData(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListBizConditionResponseBodyDataData] = None,
        total_count: int = None,
    ):
        # The business condition records on the current page. The Id of each item can be used to query details. The last page may contain fewer records than the PageSize.
        self.data = data
        # The total number of records that meet the conditions. If DoNotCount is set to true, do not rely on this value to determine the last page.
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
                temp_model = main_models.ListBizConditionResponseBodyDataData()
                self.data.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListBizConditionResponseBodyDataData(DaraModel):
    def __init__(
        self,
        adjunct_word_logic: str = None,
        biz_condition_logics: List[main_models.ListBizConditionResponseBodyDataDataBizConditionLogics] = None,
        biz_condition_type: int = None,
        biz_entity: main_models.ListBizConditionResponseBodyDataDataBizEntity = None,
        biz_entity_id: int = None,
        biz_entity_type: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_unit_cn: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_domain: main_models.ListBizConditionResponseBodyDataDataDataDomain = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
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
        project_cn: str = None,
        project_id: int = None,
        project_name: str = None,
        source_model_project_id: int = None,
        source_path_attribute: str = None,
        status: int = None,
        tenant_id: int = None,
        used_attributes: List[str] = None,
        used_fields: List[str] = None,
    ):
        # The filter condition applied to statistics when met. For composite conditions, refer to the itemized logic tree to view the relationships.
        self.adjunct_word_logic = adjunct_word_logic
        # The condition logic organized by computing period. For basic conditions, view the filter expression. For composite conditions, view the parent condition ID and the composite logic tree.
        self.biz_condition_logics = biz_condition_logics
        # The business condition type. Valid values:
        # - 0: Basic business condition.
        # - 2: Composite business condition.
        # In legacy data, 1 indicates a derived business condition.
        self.biz_condition_type = biz_condition_type
        # The information about the associated business entity. Type distinguishes between business objects and business activities, and SubdividedType provides the subdivided type.
        self.biz_entity = biz_entity
        # The identifier of the associated business object or business activity. For the entity category, see BizEntity.Type.
        self.biz_entity_id = biz_entity_id
        # The entity category code in legacy records. This field may be empty. To distinguish between business objects and business activities, read BizEntity.Type.
        self.biz_entity_type = biz_entity_type
        # The user identifier of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The Chinese name used to display the business unit to which the entity belongs. Use BizUnitId for queries.
        self.biz_unit_cn = biz_unit_cn
        # The identifier of the business segment to which the entity belongs. This can be used to limit the scope of list queries.
        self.biz_unit_id = biz_unit_id
        # The Chinese name used to display the business modifier in the interface. For the corresponding English name, see Name.
        self.cn = cn
        # The information about the data domain to which the entity belongs, including the identifier and name of the current level and the identifier of the parent data domain. This can be used to locate the business ownership.
        self.data_domain = data_domain
        # The user identifier of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the business qualifier. This field can be empty if not specified.
        self.des = des
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The object ID used to query the details of the business qualifier. Pass this value to the Id parameter of GetBizCondition.
        self.id = id
        # The user identifier of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier of the record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # Specifies whether calculation logic is configured. If the value is true, view the itemized logic by period. If the value is false, queries from the same source may not have available groups.
        self.logic_switch = logic_switch
        # Select GetDimTable or GetFactTable based on ModelType, and pass this value as ModelId. Composite logic may not have a single source.
        self.model_id = model_id
        # The type of the source logical table. DIM indicates a dimension table, and DWD indicates a fact table. This is used to select the source details operation.
        self.model_type = model_type
        # The English name of the business qualifier. To display the Chinese name, read the Cn field.
        self.name = name
        # The user identifier of the person responsible for daily O&M.
        self.ops_owner = ops_owner
        # The display name of the O&M owner of the record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user identifier of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner of the record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The display name of the project to which the object belongs.
        self.project_cn = project_cn
        # The ID of the project to which the object belongs. Pass this value together with Env when querying the object.
        self.project_id = project_id
        # The English name of the project to which the object belongs. Use the corresponding project ID when calling the details API operation.
        self.project_name = project_name
        # The project to which the source logical table belongs. Use this value together with ModelId when querying the source table.
        self.source_model_project_id = source_model_project_id
        # The source path and attribute name of the logical reference. This field can be empty if no path is involved.
        self.source_path_attribute = source_path_attribute
        # The development status. Valid values: 0: Draft, 1: Submitting, 2: Submitted, and 100: Developing. Objects submitted in the development environment must be separately published to the production environment.
        self.status = status
        # The identifier of the tenant to which the record belongs.
        self.tenant_id = tenant_id
        # The list of attributes referenced by the calculation expression. This list is used to verify logical attribute dependencies.
        self.used_attributes = used_attributes
        # The list of field names referenced by the calculation expression. The field names may contain the source table prefix, such as fct_c21c3ac0af.rpc_amount.
        self.used_fields = used_fields

    def validate(self):
        if self.biz_condition_logics:
            for v1 in self.biz_condition_logics:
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
        if self.adjunct_word_logic is not None:
            result['AdjunctWordLogic'] = self.adjunct_word_logic

        result['BizConditionLogics'] = []
        if self.biz_condition_logics is not None:
            for k1 in self.biz_condition_logics:
                result['BizConditionLogics'].append(k1.to_map() if k1 else None)

        if self.biz_condition_type is not None:
            result['BizConditionType'] = self.biz_condition_type

        if self.biz_entity is not None:
            result['BizEntity'] = self.biz_entity.to_map()

        if self.biz_entity_id is not None:
            result['BizEntityId'] = self.biz_entity_id

        if self.biz_entity_type is not None:
            result['BizEntityType'] = self.biz_entity_type

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_unit_cn is not None:
            result['BizUnitCn'] = self.biz_unit_cn

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_domain is not None:
            result['DataDomain'] = self.data_domain.to_map()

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

        if self.used_attributes is not None:
            result['UsedAttributes'] = self.used_attributes

        if self.used_fields is not None:
            result['UsedFields'] = self.used_fields

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdjunctWordLogic') is not None:
            self.adjunct_word_logic = m.get('AdjunctWordLogic')

        self.biz_condition_logics = []
        if m.get('BizConditionLogics') is not None:
            for k1 in m.get('BizConditionLogics'):
                temp_model = main_models.ListBizConditionResponseBodyDataDataBizConditionLogics()
                self.biz_condition_logics.append(temp_model.from_map(k1))

        if m.get('BizConditionType') is not None:
            self.biz_condition_type = m.get('BizConditionType')

        if m.get('BizEntity') is not None:
            temp_model = main_models.ListBizConditionResponseBodyDataDataBizEntity()
            self.biz_entity = temp_model.from_map(m.get('BizEntity'))

        if m.get('BizEntityId') is not None:
            self.biz_entity_id = m.get('BizEntityId')

        if m.get('BizEntityType') is not None:
            self.biz_entity_type = m.get('BizEntityType')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizUnitCn') is not None:
            self.biz_unit_cn = m.get('BizUnitCn')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataDomain') is not None:
            temp_model = main_models.ListBizConditionResponseBodyDataDataDataDomain()
            self.data_domain = temp_model.from_map(m.get('DataDomain'))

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

        if m.get('UsedAttributes') is not None:
            self.used_attributes = m.get('UsedAttributes')

        if m.get('UsedFields') is not None:
            self.used_fields = m.get('UsedFields')

        return self

class ListBizConditionResponseBodyDataDataDataDomain(DaraModel):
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
        # The user identifier of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The identifier of the business segment to which the entity belongs. This can be used to limit the scope of list queries.
        self.biz_unit_id = biz_unit_id
        # The Chinese name used to display the data domain in the interface. For the corresponding English name, see Name.
        self.cn = cn
        # The user identifier of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the data domain. This field can be empty if not filled in.
        self.des = des
        # The Chinese path that includes the name of the parent data domain.
        self.full_cn = full_cn
        # The English path that includes the name of the parent data domain.
        self.full_name = full_name
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The unique identifier of the data domain within its scope.
        self.id = id
        # The user identifier of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier of the record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The English name that identifies the data domain. To display the Chinese name, use Cn.
        self.name = name
        # The user identifier of the person responsible for daily O&M.
        self.ops_owner = ops_owner
        # The display name of the O&M owner of the record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user identifier of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner of the record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The ID of the direct parent data domain in a data domain hierarchy. Top-level data domains may not have a parent.
        self.parent_data_domain_id = parent_data_domain_id
        # The identifier of the tenant to which the record belongs.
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

class ListBizConditionResponseBodyDataDataBizEntity(DaraModel):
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
        # The instance identity of the flow associated after entering the approval flow. This can be empty if no approval is initiated.
        self.approval_process_id = approval_process_id
        # The approval status, returned when an approval record exists. Valid values:
        # - INIT: Initial.
        # - APPROVING: Approving.
        # - AGREE: Approved.
        # - REJECT: Rejected.
        # - FAILED: Failed.
        # - REVOKE: Revoked.
        self.approval_status = approval_status
        # The user identifier of the business owner responsible for the business definition.
        self.biz_owner = biz_owner
        # The display name of the business owner for this record. Use BizOwner to identify the user.
        self.biz_owner_name = biz_owner_name
        # The identifier of the business segment to which the entity belongs. This can be used to limit the scope of list queries.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the business entity used for display in the interface. For the corresponding English name, see Name.
        self.cn = cn
        # The identifier of the data domain to which the entity belongs. This is used separately from the business segment ID.
        self.data_domain_id = data_domain_id
        # The user identifier of the data owner responsible for data management.
        self.data_owner = data_owner
        # The display name of the data owner for this record. Use DataOwner to identify the user.
        self.data_owner_name = data_owner_name
        # The business meaning or usage instructions of the business entity. This can be empty if not filled in.
        self.des = des
        # The time when the record was first created. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_create = gmt_create
        # The time when the record was last updated. The format is yyyy-MM-dd HH:mm:ss.
        self.gmt_modified = gmt_modified
        # The unique identifier of the business entity within its scope.
        self.id = id
        # The user identifier of the user who last modified this record.
        self.last_modifier = last_modifier
        # The display name of the last modifier of the record. Use LastModifier to identify the user.
        self.last_modifier_name = last_modifier_name
        # The English name that identifies the business entity. To display the Chinese name, use Cn.
        self.name = name
        # The online status. Valid values:
        # - SUBMITTED: Submitted.
        # - APPROVING: Under approval.
        # - PUBLISHED: Online.
        # - REJECT: Rejected.
        self.online_status = online_status
        # The user identifier of the person responsible for daily O&M.
        self.ops_owner = ops_owner
        # The display name of the O&M owner of the record. Use OpsOwner to identify the user.
        self.ops_owner_name = ops_owner_name
        # The user identifier of the current owner. This may differ from the creator after personnel changes.
        self.owner = owner
        # The display name of the owner of the record. Use Owner to identify the user.
        self.owner_name = owner_name
        # The status of the business entity. Valid values:
        # - 0: Draft.
        # - 1: Submitting.
        # - 2: Submitted.
        # - 100: Developing.
        # - 200: Publishing.
        # - 201: Published.
        # For the online status, see OnlineStatus.
        self.status = status
        # The subdivided type of the entity. For business objects, valid values are NORMAL (Normal), ENUM (Enumeration), VIRTUAL (Virtual), and HIERARCHY (Hierarchy). For business activities, valid values are BIZ_EVENT (Event), BIZ_SNAPSHOT (Snapshot), and BIZ_PROCESS (Process).
        self.subdivided_type = subdivided_type
        # The identifier of the tenant to which the record belongs.
        self.tenant_id = tenant_id
        # The category of the business entity. Valid values:
        # - BIZ_OBJECT: Business object.
        # - BIZ_PROCESS: Business activity.
        # For specific subtypes, see SubdividedType.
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

class ListBizConditionResponseBodyDataDataBizConditionLogics(DaraModel):
    def __init__(
        self,
        adjunct_word_logic: str = None,
        adjunct_word_logic_id: str = None,
        biz_condition_id: int = None,
        biz_condition_logic_tree_json: str = None,
        id: int = None,
        logic_source_ids: List[int] = None,
        model_id: int = None,
        model_name: str = None,
        model_project_id: int = None,
        model_type: str = None,
        parent_biz_condition_ids: List[int] = None,
        period_type: int = None,
        source_path_attribute: str = None,
        used_attributes: List[str] = None,
        used_fields: List[str] = None,
    ):
        # The filter condition applied to statistics when met. For composite conditions, refer to the itemized logic tree to view the relationships.
        self.adjunct_word_logic = adjunct_word_logic
        # A legacy reserved field. This value is not mapped for the current itemized logic. To query referenced business conditions, use ParentBizConditionIds or LogicSourceIds.
        self.adjunct_word_logic_id = adjunct_word_logic_id
        # The business condition associated with the current logic. Pass this value as the Id parameter to GetBizCondition when querying the condition.
        self.biz_condition_id = biz_condition_id
        # The nested relationships of composite conditions, returned as a JSON string. Parse the string first, and then view the referenced conditions and logical relationships by branch.
        self.biz_condition_logic_tree_json = biz_condition_logic_tree_json
        # The ID used to distinguish multiple computing logics of the same object. This cannot be used as the ID of the object itself.
        self.id = id
        # The list of business condition IDs directly referenced by the computing logic. You can query each item by using GetBizCondition.
        self.logic_source_ids = logic_source_ids
        # Select GetDimTable or GetFactTable based on ModelType, and pass this value as ModelId. Composite logic may not have a single source.
        self.model_id = model_id
        # The name of the source table used by the current computing logic. Combine this with ModelProjectId for location across projects.
        self.model_name = model_name
        # The ProjectId used when querying the table referenced by this logic. This may differ from the project to which the metric or condition belongs.
        self.model_project_id = model_project_id
        # The type of the source logical table. DIM indicates a dimension table, and DWD indicates a fact table. This is used to select the source details operation.
        self.model_type = model_type
        # The list of business condition IDs referenced by the composite logic. You can pass each item as the Id parameter to GetBizCondition to query the condition.
        self.parent_biz_condition_ids = parent_biz_condition_ids
        # The computing period type. Valid values:
        # - 1: Day.
        # - 2: Hour.
        # - 3: Minute.
        # Select the corresponding computing logic based on the period.
        self.period_type = period_type
        # A legacy field. This value is not populated for the current itemized logic. To view overall dependencies, read SourcePathAttribute on the business condition object.
        self.source_path_attribute = source_path_attribute
        # A legacy field. This value is not populated for the current itemized logic. To view overall dependencies, read UsedAttributes on the business condition object.
        self.used_attributes = used_attributes
        # A legacy field. This value is not populated for the current itemized logic. To view overall dependencies, read UsedFields on the business condition object.
        self.used_fields = used_fields

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.adjunct_word_logic is not None:
            result['AdjunctWordLogic'] = self.adjunct_word_logic

        if self.adjunct_word_logic_id is not None:
            result['AdjunctWordLogicId'] = self.adjunct_word_logic_id

        if self.biz_condition_id is not None:
            result['BizConditionId'] = self.biz_condition_id

        if self.biz_condition_logic_tree_json is not None:
            result['BizConditionLogicTreeJson'] = self.biz_condition_logic_tree_json

        if self.id is not None:
            result['Id'] = self.id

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

        if self.parent_biz_condition_ids is not None:
            result['ParentBizConditionIds'] = self.parent_biz_condition_ids

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.source_path_attribute is not None:
            result['SourcePathAttribute'] = self.source_path_attribute

        if self.used_attributes is not None:
            result['UsedAttributes'] = self.used_attributes

        if self.used_fields is not None:
            result['UsedFields'] = self.used_fields

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdjunctWordLogic') is not None:
            self.adjunct_word_logic = m.get('AdjunctWordLogic')

        if m.get('AdjunctWordLogicId') is not None:
            self.adjunct_word_logic_id = m.get('AdjunctWordLogicId')

        if m.get('BizConditionId') is not None:
            self.biz_condition_id = m.get('BizConditionId')

        if m.get('BizConditionLogicTreeJson') is not None:
            self.biz_condition_logic_tree_json = m.get('BizConditionLogicTreeJson')

        if m.get('Id') is not None:
            self.id = m.get('Id')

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

        if m.get('ParentBizConditionIds') is not None:
            self.parent_biz_condition_ids = m.get('ParentBizConditionIds')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('SourcePathAttribute') is not None:
            self.source_path_attribute = m.get('SourcePathAttribute')

        if m.get('UsedAttributes') is not None:
            self.used_attributes = m.get('UsedAttributes')

        if m.get('UsedFields') is not None:
            self.used_fields = m.get('UsedFields')

        return self

