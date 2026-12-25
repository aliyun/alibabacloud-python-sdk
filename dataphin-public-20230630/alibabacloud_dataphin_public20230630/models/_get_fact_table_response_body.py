# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class GetFactTableResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetFactTableResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code. OK indicates that the request is successful.
        self.code = code
        # The query result for the fact table details, including the field list, fact table information, and scheduling configuration.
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
            temp_model = main_models.GetFactTableResponseBodyData()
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

class GetFactTableResponseBodyData(DaraModel):
    def __init__(
        self,
        attribute_list: List[main_models.GetFactTableResponseBodyDataAttributeList] = None,
        fact_table_dto: main_models.GetFactTableResponseBodyDataFactTableDTO = None,
        logical_table_schedule_config_json: str = None,
    ):
        # The list of fields in the fact table.
        self.attribute_list = attribute_list
        # The fact table information.
        self.fact_table_dto = fact_table_dto
        # The scheduling configuration string.
        self.logical_table_schedule_config_json = logical_table_schedule_config_json

    def validate(self):
        if self.attribute_list:
            for v1 in self.attribute_list:
                 if v1:
                    v1.validate()
        if self.fact_table_dto:
            self.fact_table_dto.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AttributeList'] = []
        if self.attribute_list is not None:
            for k1 in self.attribute_list:
                result['AttributeList'].append(k1.to_map() if k1 else None)

        if self.fact_table_dto is not None:
            result['FactTableDTO'] = self.fact_table_dto.to_map()

        if self.logical_table_schedule_config_json is not None:
            result['LogicalTableScheduleConfigJson'] = self.logical_table_schedule_config_json

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attribute_list = []
        if m.get('AttributeList') is not None:
            for k1 in m.get('AttributeList'):
                temp_model = main_models.GetFactTableResponseBodyDataAttributeList()
                self.attribute_list.append(temp_model.from_map(k1))

        if m.get('FactTableDTO') is not None:
            temp_model = main_models.GetFactTableResponseBodyDataFactTableDTO()
            self.fact_table_dto = temp_model.from_map(m.get('FactTableDTO'))

        if m.get('LogicalTableScheduleConfigJson') is not None:
            self.logical_table_schedule_config_json = m.get('LogicalTableScheduleConfigJson')

        return self

class GetFactTableResponseBodyDataFactTableDTO(DaraModel):
    def __init__(
        self,
        allow_rebuild: bool = None,
        biz_end_condition: str = None,
        biz_main_table: str = None,
        biz_main_table_condition: str = None,
        biz_main_table_logic: str = None,
        biz_main_table_logic_name: str = None,
        biz_main_table_type: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_process_dtos: List[main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOS] = None,
        biz_process_ids: List[int] = None,
        biz_time_column: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        compute_type: int = None,
        data_domain: main_models.GetFactTableResponseBodyDataFactTableDTODataDomain = None,
        data_owner: str = None,
        data_owner_name: str = None,
        derived_index_partition: str = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_event_time_attribute: bool = None,
        has_prod: bool = None,
        id: int = None,
        is_biz_main_table_param_view: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        main_table: main_models.GetFactTableResponseBodyDataFactTableDTOMainTable = None,
        model_lifecycle: int = None,
        model_type: int = None,
        name: str = None,
        need_publish: bool = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        period_type: int = None,
        pk_attribute: main_models.GetFactTableResponseBodyDataFactTableDTOPkAttribute = None,
        project_cn: str = None,
        project_id: int = None,
        project_name: str = None,
        status: int = None,
        suffix_type: int = None,
        tenant_id: int = None,
    ):
        # Indicates whether a version upgrade is allowed.
        self.allow_rebuild = allow_rebuild
        # The business end condition.
        self.biz_end_condition = biz_end_condition
        # The name of the business main table.
        self.biz_main_table = biz_main_table
        # The filter condition for the business main table.
        self.biz_main_table_condition = biz_main_table_condition
        # The query statement for the main table.
        self.biz_main_table_logic = biz_main_table_logic
        # The alias for the main table query.
        self.biz_main_table_logic_name = biz_main_table_logic_name
        # The type of the business main table.
        self.biz_main_table_type = biz_main_table_type
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The list of business process information associated with the fact table.
        self.biz_process_dtos = biz_process_dtos
        # The list of business activity IDs associated with the fact table.
        self.biz_process_ids = biz_process_ids
        # The business time column.
        self.biz_time_column = biz_time_column
        # The business unit ID.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the fact table.
        self.cn = cn
        # The calculation method of the fact table.
        self.compute_type = compute_type
        # The information about the data domain to which the fact table belongs.
        self.data_domain = data_domain
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The partitioning strategy for derived metrics.
        self.derived_index_partition = derived_index_partition
        # The fact table description.
        self.des = des
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Indicates whether an event time field is included.
        self.has_event_time_attribute = has_event_time_attribute
        # Indicates whether a production version is available.
        self.has_prod = has_prod
        # The ID of the fact table.
        self.id = id
        # Specifies whether the main table is a parameterized view.
        self.is_biz_main_table_param_view = is_biz_main_table_param_view
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The main table information of the fact table.
        self.main_table = main_table
        # The lifecycle of the fact table.
        self.model_lifecycle = model_lifecycle
        # The model type of the fact table.
        self.model_type = model_type
        # The English name of the fact table.
        self.name = name
        # Indicates whether publishing is required.
        self.need_publish = need_publish
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The calculation period type.
        self.period_type = period_type
        # The primary key field information of the fact table.
        self.pk_attribute = pk_attribute
        # The Chinese name of the project.
        self.project_cn = project_cn
        # The ID of the associated project.
        self.project_id = project_id
        # The English name of the project.
        self.project_name = project_name
        # The development status.
        self.status = status
        # The suffix type of the table name.
        self.suffix_type = suffix_type
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id

    def validate(self):
        if self.biz_process_dtos:
            for v1 in self.biz_process_dtos:
                 if v1:
                    v1.validate()
        if self.data_domain:
            self.data_domain.validate()
        if self.main_table:
            self.main_table.validate()
        if self.pk_attribute:
            self.pk_attribute.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_rebuild is not None:
            result['AllowRebuild'] = self.allow_rebuild

        if self.biz_end_condition is not None:
            result['BizEndCondition'] = self.biz_end_condition

        if self.biz_main_table is not None:
            result['BizMainTable'] = self.biz_main_table

        if self.biz_main_table_condition is not None:
            result['BizMainTableCondition'] = self.biz_main_table_condition

        if self.biz_main_table_logic is not None:
            result['BizMainTableLogic'] = self.biz_main_table_logic

        if self.biz_main_table_logic_name is not None:
            result['BizMainTableLogicName'] = self.biz_main_table_logic_name

        if self.biz_main_table_type is not None:
            result['BizMainTableType'] = self.biz_main_table_type

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        result['BizProcessDTOS'] = []
        if self.biz_process_dtos is not None:
            for k1 in self.biz_process_dtos:
                result['BizProcessDTOS'].append(k1.to_map() if k1 else None)

        if self.biz_process_ids is not None:
            result['BizProcessIds'] = self.biz_process_ids

        if self.biz_time_column is not None:
            result['BizTimeColumn'] = self.biz_time_column

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.compute_type is not None:
            result['ComputeType'] = self.compute_type

        if self.data_domain is not None:
            result['DataDomain'] = self.data_domain.to_map()

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.derived_index_partition is not None:
            result['DerivedIndexPartition'] = self.derived_index_partition

        if self.des is not None:
            result['Des'] = self.des

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_event_time_attribute is not None:
            result['HasEventTimeAttribute'] = self.has_event_time_attribute

        if self.has_prod is not None:
            result['HasProd'] = self.has_prod

        if self.id is not None:
            result['Id'] = self.id

        if self.is_biz_main_table_param_view is not None:
            result['IsBizMainTableParamView'] = self.is_biz_main_table_param_view

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.main_table is not None:
            result['MainTable'] = self.main_table.to_map()

        if self.model_lifecycle is not None:
            result['ModelLifecycle'] = self.model_lifecycle

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.name is not None:
            result['Name'] = self.name

        if self.need_publish is not None:
            result['NeedPublish'] = self.need_publish

        if self.ops_owner is not None:
            result['OpsOwner'] = self.ops_owner

        if self.ops_owner_name is not None:
            result['OpsOwnerName'] = self.ops_owner_name

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.pk_attribute is not None:
            result['PkAttribute'] = self.pk_attribute.to_map()

        if self.project_cn is not None:
            result['ProjectCn'] = self.project_cn

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.status is not None:
            result['Status'] = self.status

        if self.suffix_type is not None:
            result['SuffixType'] = self.suffix_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowRebuild') is not None:
            self.allow_rebuild = m.get('AllowRebuild')

        if m.get('BizEndCondition') is not None:
            self.biz_end_condition = m.get('BizEndCondition')

        if m.get('BizMainTable') is not None:
            self.biz_main_table = m.get('BizMainTable')

        if m.get('BizMainTableCondition') is not None:
            self.biz_main_table_condition = m.get('BizMainTableCondition')

        if m.get('BizMainTableLogic') is not None:
            self.biz_main_table_logic = m.get('BizMainTableLogic')

        if m.get('BizMainTableLogicName') is not None:
            self.biz_main_table_logic_name = m.get('BizMainTableLogicName')

        if m.get('BizMainTableType') is not None:
            self.biz_main_table_type = m.get('BizMainTableType')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        self.biz_process_dtos = []
        if m.get('BizProcessDTOS') is not None:
            for k1 in m.get('BizProcessDTOS'):
                temp_model = main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOS()
                self.biz_process_dtos.append(temp_model.from_map(k1))

        if m.get('BizProcessIds') is not None:
            self.biz_process_ids = m.get('BizProcessIds')

        if m.get('BizTimeColumn') is not None:
            self.biz_time_column = m.get('BizTimeColumn')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('ComputeType') is not None:
            self.compute_type = m.get('ComputeType')

        if m.get('DataDomain') is not None:
            temp_model = main_models.GetFactTableResponseBodyDataFactTableDTODataDomain()
            self.data_domain = temp_model.from_map(m.get('DataDomain'))

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('DerivedIndexPartition') is not None:
            self.derived_index_partition = m.get('DerivedIndexPartition')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasEventTimeAttribute') is not None:
            self.has_event_time_attribute = m.get('HasEventTimeAttribute')

        if m.get('HasProd') is not None:
            self.has_prod = m.get('HasProd')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsBizMainTableParamView') is not None:
            self.is_biz_main_table_param_view = m.get('IsBizMainTableParamView')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('MainTable') is not None:
            temp_model = main_models.GetFactTableResponseBodyDataFactTableDTOMainTable()
            self.main_table = temp_model.from_map(m.get('MainTable'))

        if m.get('ModelLifecycle') is not None:
            self.model_lifecycle = m.get('ModelLifecycle')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NeedPublish') is not None:
            self.need_publish = m.get('NeedPublish')

        if m.get('OpsOwner') is not None:
            self.ops_owner = m.get('OpsOwner')

        if m.get('OpsOwnerName') is not None:
            self.ops_owner_name = m.get('OpsOwnerName')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('PkAttribute') is not None:
            temp_model = main_models.GetFactTableResponseBodyDataFactTableDTOPkAttribute()
            self.pk_attribute = temp_model.from_map(m.get('PkAttribute'))

        if m.get('ProjectCn') is not None:
            self.project_cn = m.get('ProjectCn')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SuffixType') is not None:
            self.suffix_type = m.get('SuffixType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetFactTableResponseBodyDataFactTableDTOPkAttribute(DaraModel):
    def __init__(
        self,
        attribute_data_type: str = None,
        attribute_is_partition: bool = None,
        attribute_logic: str = None,
        attribute_scope: str = None,
        attribute_seq: int = None,
        attribute_type: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_process_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        dim_relation_dtolist: List[main_models.GetFactTableResponseBodyDataFactTableDTOPkAttributeDimRelationDTOList] = None,
        dimension_id: int = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_child_dependence: bool = None,
        has_online: bool = None,
        hot_val: float = None,
        id: int = None,
        is_fk: bool = None,
        is_not_null: bool = None,
        is_physical: bool = None,
        is_pk: bool = None,
        is_repeat: bool = None,
        is_unique: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        model_id: int = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        partition_seq: int = None,
        partition_type: int = None,
        recommend: bool = None,
        remark: str = None,
        status: int = None,
        table: str = None,
        tenant_id: int = None,
        type: int = None,
    ):
        # The data type of the field.
        self.attribute_data_type = attribute_data_type
        # Indicates whether the field is a partition field.
        self.attribute_is_partition = attribute_is_partition
        # The calculation logic of the field.
        self.attribute_logic = attribute_logic
        # The scope of the field.
        self.attribute_scope = attribute_scope
        # The order of the field.
        self.attribute_seq = attribute_seq
        # The code of the attribute type.
        self.attribute_type = attribute_type
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the business activity to which the event belongs.
        self.biz_process_id = biz_process_id
        # The Chinese name of the field.
        self.cn = cn
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the field.
        self.des = des
        # The list of dimension association information for the primary key field.
        self.dim_relation_dtolist = dim_relation_dtolist
        # The dimension ID.
        self.dimension_id = dimension_id
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Indicates whether a downstream dependency exists.
        self.has_child_dependence = has_child_dependence
        # Indicates whether online attributes exist.
        self.has_online = has_online
        # The popularity of the field.
        self.hot_val = hot_val
        # The ID of the field.
        self.id = id
        # Indicates whether the field is a foreign key.
        self.is_fk = is_fk
        # Indicates whether the field has a non-null constraint.
        self.is_not_null = is_not_null
        # Indicates whether the field is a physical field.
        self.is_physical = is_physical
        # Indicates whether the field is a primary key.
        self.is_pk = is_pk
        # Indicates whether the field is duplicated with the parent dimension.
        self.is_repeat = is_repeat
        # Indicates whether the field has a unique constraint.
        self.is_unique = is_unique
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The ID of the model to which the field belongs.
        self.model_id = model_id
        # The English name of the field.
        self.name = name
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The partition sequence.
        self.partition_seq = partition_seq
        # The time partition type.
        self.partition_type = partition_type
        # Indicates whether the field is a recommended field.
        self.recommend = recommend
        # The remark of the field.
        self.remark = remark
        # The validation status of the field.
        self.status = status
        # The name of the source table.
        self.table = table
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id
        # The dimension attribute type.
        self.type = type

    def validate(self):
        if self.dim_relation_dtolist:
            for v1 in self.dim_relation_dtolist:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_data_type is not None:
            result['AttributeDataType'] = self.attribute_data_type

        if self.attribute_is_partition is not None:
            result['AttributeIsPartition'] = self.attribute_is_partition

        if self.attribute_logic is not None:
            result['AttributeLogic'] = self.attribute_logic

        if self.attribute_scope is not None:
            result['AttributeScope'] = self.attribute_scope

        if self.attribute_seq is not None:
            result['AttributeSeq'] = self.attribute_seq

        if self.attribute_type is not None:
            result['AttributeType'] = self.attribute_type

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_process_id is not None:
            result['BizProcessId'] = self.biz_process_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        result['DimRelationDTOList'] = []
        if self.dim_relation_dtolist is not None:
            for k1 in self.dim_relation_dtolist:
                result['DimRelationDTOList'].append(k1.to_map() if k1 else None)

        if self.dimension_id is not None:
            result['DimensionId'] = self.dimension_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_child_dependence is not None:
            result['HasChildDependence'] = self.has_child_dependence

        if self.has_online is not None:
            result['HasOnline'] = self.has_online

        if self.hot_val is not None:
            result['HotVal'] = self.hot_val

        if self.id is not None:
            result['Id'] = self.id

        if self.is_fk is not None:
            result['IsFk'] = self.is_fk

        if self.is_not_null is not None:
            result['IsNotNull'] = self.is_not_null

        if self.is_physical is not None:
            result['IsPhysical'] = self.is_physical

        if self.is_pk is not None:
            result['IsPk'] = self.is_pk

        if self.is_repeat is not None:
            result['IsRepeat'] = self.is_repeat

        if self.is_unique is not None:
            result['IsUnique'] = self.is_unique

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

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

        if self.partition_seq is not None:
            result['PartitionSeq'] = self.partition_seq

        if self.partition_type is not None:
            result['PartitionType'] = self.partition_type

        if self.recommend is not None:
            result['Recommend'] = self.recommend

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.status is not None:
            result['Status'] = self.status

        if self.table is not None:
            result['Table'] = self.table

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDataType') is not None:
            self.attribute_data_type = m.get('AttributeDataType')

        if m.get('AttributeIsPartition') is not None:
            self.attribute_is_partition = m.get('AttributeIsPartition')

        if m.get('AttributeLogic') is not None:
            self.attribute_logic = m.get('AttributeLogic')

        if m.get('AttributeScope') is not None:
            self.attribute_scope = m.get('AttributeScope')

        if m.get('AttributeSeq') is not None:
            self.attribute_seq = m.get('AttributeSeq')

        if m.get('AttributeType') is not None:
            self.attribute_type = m.get('AttributeType')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizProcessId') is not None:
            self.biz_process_id = m.get('BizProcessId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        self.dim_relation_dtolist = []
        if m.get('DimRelationDTOList') is not None:
            for k1 in m.get('DimRelationDTOList'):
                temp_model = main_models.GetFactTableResponseBodyDataFactTableDTOPkAttributeDimRelationDTOList()
                self.dim_relation_dtolist.append(temp_model.from_map(k1))

        if m.get('DimensionId') is not None:
            self.dimension_id = m.get('DimensionId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasChildDependence') is not None:
            self.has_child_dependence = m.get('HasChildDependence')

        if m.get('HasOnline') is not None:
            self.has_online = m.get('HasOnline')

        if m.get('HotVal') is not None:
            self.hot_val = m.get('HotVal')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsFk') is not None:
            self.is_fk = m.get('IsFk')

        if m.get('IsNotNull') is not None:
            self.is_not_null = m.get('IsNotNull')

        if m.get('IsPhysical') is not None:
            self.is_physical = m.get('IsPhysical')

        if m.get('IsPk') is not None:
            self.is_pk = m.get('IsPk')

        if m.get('IsRepeat') is not None:
            self.is_repeat = m.get('IsRepeat')

        if m.get('IsUnique') is not None:
            self.is_unique = m.get('IsUnique')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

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

        if m.get('PartitionSeq') is not None:
            self.partition_seq = m.get('PartitionSeq')

        if m.get('PartitionType') is not None:
            self.partition_type = m.get('PartitionType')

        if m.get('Recommend') is not None:
            self.recommend = m.get('Recommend')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetFactTableResponseBodyDataFactTableDTOPkAttributeDimRelationDTOList(DaraModel):
    def __init__(
        self,
        attribute_default_value: str = None,
        attribute_id: int = None,
        dim_id: int = None,
        have_denepency: bool = None,
        ref_biz_object_id: int = None,
        ref_dim_id: int = None,
        ref_dim_role: str = None,
        ref_dim_role_cn: str = None,
        ref_dimension_partition_mapping_type: str = None,
        relation_type: int = None,
        tenant_id: int = None,
    ):
        # The default value for the association.
        self.attribute_default_value = attribute_default_value
        # The ID of the logical attribute.
        self.attribute_id = attribute_id
        # The ID of the dimension to which it belongs.
        self.dim_id = dim_id
        # Indicates whether a dependency exists.
        self.have_denepency = have_denepency
        # The ID of the referenced business object.
        self.ref_biz_object_id = ref_biz_object_id
        # The ID of the referenced dimension.
        self.ref_dim_id = ref_dim_id
        # The associated dimension role.
        self.ref_dim_role = ref_dim_role
        # The Chinese name of the associated dimension role.
        self.ref_dim_role_cn = ref_dim_role_cn
        # The mapping method for the dimension partition.
        self.ref_dimension_partition_mapping_type = ref_dimension_partition_mapping_type
        # The handling method for unmatched associations.
        self.relation_type = relation_type
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_default_value is not None:
            result['AttributeDefaultValue'] = self.attribute_default_value

        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.dim_id is not None:
            result['DimId'] = self.dim_id

        if self.have_denepency is not None:
            result['HaveDenepency'] = self.have_denepency

        if self.ref_biz_object_id is not None:
            result['RefBizObjectId'] = self.ref_biz_object_id

        if self.ref_dim_id is not None:
            result['RefDimId'] = self.ref_dim_id

        if self.ref_dim_role is not None:
            result['RefDimRole'] = self.ref_dim_role

        if self.ref_dim_role_cn is not None:
            result['RefDimRoleCn'] = self.ref_dim_role_cn

        if self.ref_dimension_partition_mapping_type is not None:
            result['RefDimensionPartitionMappingType'] = self.ref_dimension_partition_mapping_type

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDefaultValue') is not None:
            self.attribute_default_value = m.get('AttributeDefaultValue')

        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('DimId') is not None:
            self.dim_id = m.get('DimId')

        if m.get('HaveDenepency') is not None:
            self.have_denepency = m.get('HaveDenepency')

        if m.get('RefBizObjectId') is not None:
            self.ref_biz_object_id = m.get('RefBizObjectId')

        if m.get('RefDimId') is not None:
            self.ref_dim_id = m.get('RefDimId')

        if m.get('RefDimRole') is not None:
            self.ref_dim_role = m.get('RefDimRole')

        if m.get('RefDimRoleCn') is not None:
            self.ref_dim_role_cn = m.get('RefDimRoleCn')

        if m.get('RefDimensionPartitionMappingType') is not None:
            self.ref_dimension_partition_mapping_type = m.get('RefDimensionPartitionMappingType')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

class GetFactTableResponseBodyDataFactTableDTOMainTable(DaraModel):
    def __init__(
        self,
        desc: str = None,
        guid: str = None,
        is_param_view: bool = None,
        last_modifier_time: int = None,
        project_id: int = None,
        table_id: str = None,
        table_name: str = None,
        table_type: int = None,
    ):
        # The main table description.
        self.desc = desc
        # The globally unique identifier of the main table.
        self.guid = guid
        # Indicates whether it is a parameterized view.
        self.is_param_view = is_param_view
        # The modification timestamp of the main table.
        self.last_modifier_time = last_modifier_time
        # The ID of the associated project.
        self.project_id = project_id
        # The ID of the source main table.
        self.table_id = table_id
        # The name of the main table.
        self.table_name = table_name
        # The type of the source logical table.
        self.table_type = table_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.desc is not None:
            result['Desc'] = self.desc

        if self.guid is not None:
            result['Guid'] = self.guid

        if self.is_param_view is not None:
            result['IsParamView'] = self.is_param_view

        if self.last_modifier_time is not None:
            result['LastModifierTime'] = self.last_modifier_time

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.table_id is not None:
            result['TableId'] = self.table_id

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.table_type is not None:
            result['TableType'] = self.table_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Desc') is not None:
            self.desc = m.get('Desc')

        if m.get('Guid') is not None:
            self.guid = m.get('Guid')

        if m.get('IsParamView') is not None:
            self.is_param_view = m.get('IsParamView')

        if m.get('LastModifierTime') is not None:
            self.last_modifier_time = m.get('LastModifierTime')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('TableId') is not None:
            self.table_id = m.get('TableId')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('TableType') is not None:
            self.table_type = m.get('TableType')

        return self

class GetFactTableResponseBodyDataFactTableDTODataDomain(DaraModel):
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
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The business unit ID.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the data domain.
        self.cn = cn
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The data domain description.
        self.des = des
        # The full Chinese name of the data domain.
        self.full_cn = full_cn
        # The full English name of the data domain.
        self.full_name = full_name
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The data domain ID.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The English name of the data domain.
        self.name = name
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The ID of the parent data domain.
        self.parent_data_domain_id = parent_data_domain_id
        # The ID of the tenant to which it belongs.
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

class GetFactTableResponseBodyDataFactTableDTOBizProcessDTOS(DaraModel):
    def __init__(
        self,
        approval_process_id: str = None,
        approval_status: int = None,
        biz_unit_cn: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        contained_biz_events: List[main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSContainedBizEvents] = None,
        data_domain_id: int = None,
        deleting: bool = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_dependcy: bool = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        node_cns: List[str] = None,
        node_names: List[str] = None,
        nodes: List[int] = None,
        offlining: bool = None,
        online_status: int = None,
        owner: str = None,
        owner_name: str = None,
        precursor_biz_processes: List[main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSPrecursorBizProcesses] = None,
        project_id: int = None,
        publishing: bool = None,
        ref_fact_table_count: int = None,
        ref_relations: List[main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSRefRelations] = None,
        status: int = None,
        submit_comment: str = None,
        submitting: bool = None,
        tenant_id: int = None,
        type: int = None,
    ):
        # The ID of the approval process.
        self.approval_process_id = approval_process_id
        # The approval status code.
        self.approval_status = approval_status
        # The Chinese name of the business unit.
        self.biz_unit_cn = biz_unit_cn
        # The business unit ID.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the business process.
        self.cn = cn
        # The list of business events contained in the business process.
        self.contained_biz_events = contained_biz_events
        # The data domain ID.
        self.data_domain_id = data_domain_id
        # Indicates whether the business event is being deleted.
        self.deleting = deleting
        # The description of the business process.
        self.des = des
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Indicates whether the business process has dependents.
        self.has_dependcy = has_dependcy
        # The ID of the business process.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The English name of the business process.
        self.name = name
        # The list of Chinese names of the nodes.
        self.node_cns = node_cns
        # The node names.
        self.node_names = node_names
        # The list of node IDs.
        self.nodes = nodes
        # Indicates whether the business event is going offline.
        self.offlining = offlining
        # The online status code.
        self.online_status = online_status
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The list of precursor business processes.
        self.precursor_biz_processes = precursor_biz_processes
        # The ID of the associated project.
        self.project_id = project_id
        # Indicates whether the business event is being published.
        self.publishing = publishing
        # The number of referenced fact tables.
        self.ref_fact_table_count = ref_fact_table_count
        # The list of referenced entities for the business process.
        self.ref_relations = ref_relations
        # The status of the business entity.
        self.status = status
        # The submission comment.
        self.submit_comment = submit_comment
        # Indicates whether the business event is being submitted.
        self.submitting = submitting
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id
        # The type of the business activity.
        self.type = type

    def validate(self):
        if self.contained_biz_events:
            for v1 in self.contained_biz_events:
                 if v1:
                    v1.validate()
        if self.precursor_biz_processes:
            for v1 in self.precursor_biz_processes:
                 if v1:
                    v1.validate()
        if self.ref_relations:
            for v1 in self.ref_relations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.approval_process_id is not None:
            result['ApprovalProcessId'] = self.approval_process_id

        if self.approval_status is not None:
            result['ApprovalStatus'] = self.approval_status

        if self.biz_unit_cn is not None:
            result['BizUnitCn'] = self.biz_unit_cn

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        result['ContainedBizEvents'] = []
        if self.contained_biz_events is not None:
            for k1 in self.contained_biz_events:
                result['ContainedBizEvents'].append(k1.to_map() if k1 else None)

        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.deleting is not None:
            result['Deleting'] = self.deleting

        if self.des is not None:
            result['Des'] = self.des

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_dependcy is not None:
            result['HasDependcy'] = self.has_dependcy

        if self.id is not None:
            result['Id'] = self.id

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.name is not None:
            result['Name'] = self.name

        if self.node_cns is not None:
            result['NodeCns'] = self.node_cns

        if self.node_names is not None:
            result['NodeNames'] = self.node_names

        if self.nodes is not None:
            result['Nodes'] = self.nodes

        if self.offlining is not None:
            result['Offlining'] = self.offlining

        if self.online_status is not None:
            result['OnlineStatus'] = self.online_status

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        result['PrecursorBizProcesses'] = []
        if self.precursor_biz_processes is not None:
            for k1 in self.precursor_biz_processes:
                result['PrecursorBizProcesses'].append(k1.to_map() if k1 else None)

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.publishing is not None:
            result['Publishing'] = self.publishing

        if self.ref_fact_table_count is not None:
            result['RefFactTableCount'] = self.ref_fact_table_count

        result['RefRelations'] = []
        if self.ref_relations is not None:
            for k1 in self.ref_relations:
                result['RefRelations'].append(k1.to_map() if k1 else None)

        if self.status is not None:
            result['Status'] = self.status

        if self.submit_comment is not None:
            result['SubmitComment'] = self.submit_comment

        if self.submitting is not None:
            result['Submitting'] = self.submitting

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

        if m.get('BizUnitCn') is not None:
            self.biz_unit_cn = m.get('BizUnitCn')

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        self.contained_biz_events = []
        if m.get('ContainedBizEvents') is not None:
            for k1 in m.get('ContainedBizEvents'):
                temp_model = main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSContainedBizEvents()
                self.contained_biz_events.append(temp_model.from_map(k1))

        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('Deleting') is not None:
            self.deleting = m.get('Deleting')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasDependcy') is not None:
            self.has_dependcy = m.get('HasDependcy')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NodeCns') is not None:
            self.node_cns = m.get('NodeCns')

        if m.get('NodeNames') is not None:
            self.node_names = m.get('NodeNames')

        if m.get('Nodes') is not None:
            self.nodes = m.get('Nodes')

        if m.get('Offlining') is not None:
            self.offlining = m.get('Offlining')

        if m.get('OnlineStatus') is not None:
            self.online_status = m.get('OnlineStatus')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        self.precursor_biz_processes = []
        if m.get('PrecursorBizProcesses') is not None:
            for k1 in m.get('PrecursorBizProcesses'):
                temp_model = main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSPrecursorBizProcesses()
                self.precursor_biz_processes.append(temp_model.from_map(k1))

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Publishing') is not None:
            self.publishing = m.get('Publishing')

        if m.get('RefFactTableCount') is not None:
            self.ref_fact_table_count = m.get('RefFactTableCount')

        self.ref_relations = []
        if m.get('RefRelations') is not None:
            for k1 in m.get('RefRelations'):
                temp_model = main_models.GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSRefRelations()
                self.ref_relations.append(temp_model.from_map(k1))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubmitComment') is not None:
            self.submit_comment = m.get('SubmitComment')

        if m.get('Submitting') is not None:
            self.submitting = m.get('Submitting')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSRefRelations(DaraModel):
    def __init__(
        self,
        approval_process_id: str = None,
        approval_status: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_domain_id: int = None,
        deleting: bool = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        offlining: bool = None,
        online_status: str = None,
        owner: str = None,
        owner_name: str = None,
        publishing: bool = None,
        status: int = None,
        subdivided_type: str = None,
        submitting: bool = None,
        tenant_id: int = None,
        type: str = None,
    ):
        # The ID of the approval process.
        self.approval_process_id = approval_process_id
        # The approval status.
        self.approval_status = approval_status
        # The business unit ID.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the referenced entity.
        self.cn = cn
        # The data domain ID.
        self.data_domain_id = data_domain_id
        # Indicates whether the business event is being deleted.
        self.deleting = deleting
        # The description of the referenced entity.
        self.des = des
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The ID of the referenced entity.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The English name of the referenced entity.
        self.name = name
        # Indicates whether the business event is going offline.
        self.offlining = offlining
        # The online status.
        self.online_status = online_status
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # Indicates whether the business event is being published.
        self.publishing = publishing
        # The status of the business entity.
        self.status = status
        # The subdivision type of the entity.
        self.subdivided_type = subdivided_type
        # Indicates whether the business event is being submitted.
        self.submitting = submitting
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id
        # The category of the business entity.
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

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.deleting is not None:
            result['Deleting'] = self.deleting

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

        if self.offlining is not None:
            result['Offlining'] = self.offlining

        if self.online_status is not None:
            result['OnlineStatus'] = self.online_status

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.publishing is not None:
            result['Publishing'] = self.publishing

        if self.status is not None:
            result['Status'] = self.status

        if self.subdivided_type is not None:
            result['SubdividedType'] = self.subdivided_type

        if self.submitting is not None:
            result['Submitting'] = self.submitting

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

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('Deleting') is not None:
            self.deleting = m.get('Deleting')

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

        if m.get('Offlining') is not None:
            self.offlining = m.get('Offlining')

        if m.get('OnlineStatus') is not None:
            self.online_status = m.get('OnlineStatus')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('Publishing') is not None:
            self.publishing = m.get('Publishing')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubdividedType') is not None:
            self.subdivided_type = m.get('SubdividedType')

        if m.get('Submitting') is not None:
            self.submitting = m.get('Submitting')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSPrecursorBizProcesses(DaraModel):
    def __init__(
        self,
        approval_process_id: str = None,
        approval_status: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_domain_id: int = None,
        deleting: bool = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        offlining: bool = None,
        online_status: str = None,
        owner: str = None,
        owner_name: str = None,
        publishing: bool = None,
        status: int = None,
        subdivided_type: str = None,
        submitting: bool = None,
        tenant_id: int = None,
        type: str = None,
    ):
        # The ID of the approval process.
        self.approval_process_id = approval_process_id
        # The approval status.
        self.approval_status = approval_status
        # The business unit ID.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the precursor business process.
        self.cn = cn
        # The data domain ID.
        self.data_domain_id = data_domain_id
        # Indicates whether the business event is being deleted.
        self.deleting = deleting
        # The description of the precursor business process.
        self.des = des
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The ID of the precursor business process.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The English name of the precursor business process.
        self.name = name
        # Indicates whether the business event is going offline.
        self.offlining = offlining
        # The online status.
        self.online_status = online_status
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # Indicates whether the business event is being published.
        self.publishing = publishing
        # The status of the business entity.
        self.status = status
        # The subdivision type of the entity.
        self.subdivided_type = subdivided_type
        # Indicates whether the business event is being submitted.
        self.submitting = submitting
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id
        # The category of the business entity.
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

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.deleting is not None:
            result['Deleting'] = self.deleting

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

        if self.offlining is not None:
            result['Offlining'] = self.offlining

        if self.online_status is not None:
            result['OnlineStatus'] = self.online_status

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.publishing is not None:
            result['Publishing'] = self.publishing

        if self.status is not None:
            result['Status'] = self.status

        if self.subdivided_type is not None:
            result['SubdividedType'] = self.subdivided_type

        if self.submitting is not None:
            result['Submitting'] = self.submitting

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

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('Deleting') is not None:
            self.deleting = m.get('Deleting')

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

        if m.get('Offlining') is not None:
            self.offlining = m.get('Offlining')

        if m.get('OnlineStatus') is not None:
            self.online_status = m.get('OnlineStatus')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('Publishing') is not None:
            self.publishing = m.get('Publishing')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubdividedType') is not None:
            self.subdivided_type = m.get('SubdividedType')

        if m.get('Submitting') is not None:
            self.submitting = m.get('Submitting')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetFactTableResponseBodyDataFactTableDTOBizProcessDTOSContainedBizEvents(DaraModel):
    def __init__(
        self,
        approval_process_id: str = None,
        approval_status: str = None,
        biz_unit_id: int = None,
        cn: str = None,
        data_domain_id: int = None,
        deleting: bool = None,
        des: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        id: int = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        name: str = None,
        offlining: bool = None,
        online_status: str = None,
        owner: str = None,
        owner_name: str = None,
        publishing: bool = None,
        status: int = None,
        subdivided_type: str = None,
        submitting: bool = None,
        tenant_id: int = None,
        type: str = None,
    ):
        # The ID of the approval process.
        self.approval_process_id = approval_process_id
        # The approval status.
        self.approval_status = approval_status
        # The business unit ID.
        self.biz_unit_id = biz_unit_id
        # The Chinese name of the contained business event.
        self.cn = cn
        # The data domain ID.
        self.data_domain_id = data_domain_id
        # Indicates whether the business event is being deleted.
        self.deleting = deleting
        # The description of the contained business event.
        self.des = des
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # The ID of the contained business event.
        self.id = id
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The English name of the contained business event.
        self.name = name
        # Indicates whether the business event is going offline.
        self.offlining = offlining
        # The online status.
        self.online_status = online_status
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # Indicates whether the business event is being published.
        self.publishing = publishing
        # The status of the business entity.
        self.status = status
        # The subdivision type of the entity.
        self.subdivided_type = subdivided_type
        # Indicates whether the business event is being submitted.
        self.submitting = submitting
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id
        # The category of the business entity.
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

        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.deleting is not None:
            result['Deleting'] = self.deleting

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

        if self.offlining is not None:
            result['Offlining'] = self.offlining

        if self.online_status is not None:
            result['OnlineStatus'] = self.online_status

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.owner_name is not None:
            result['OwnerName'] = self.owner_name

        if self.publishing is not None:
            result['Publishing'] = self.publishing

        if self.status is not None:
            result['Status'] = self.status

        if self.subdivided_type is not None:
            result['SubdividedType'] = self.subdivided_type

        if self.submitting is not None:
            result['Submitting'] = self.submitting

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

        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('Deleting') is not None:
            self.deleting = m.get('Deleting')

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

        if m.get('Offlining') is not None:
            self.offlining = m.get('Offlining')

        if m.get('OnlineStatus') is not None:
            self.online_status = m.get('OnlineStatus')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('OwnerName') is not None:
            self.owner_name = m.get('OwnerName')

        if m.get('Publishing') is not None:
            self.publishing = m.get('Publishing')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubdividedType') is not None:
            self.subdivided_type = m.get('SubdividedType')

        if m.get('Submitting') is not None:
            self.submitting = m.get('Submitting')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetFactTableResponseBodyDataAttributeList(DaraModel):
    def __init__(
        self,
        attribute_data_type: str = None,
        attribute_is_partition: bool = None,
        attribute_logic: str = None,
        attribute_scope: str = None,
        attribute_seq: int = None,
        attribute_type: int = None,
        biz_owner: str = None,
        biz_owner_name: str = None,
        biz_process_id: int = None,
        cn: str = None,
        data_owner: str = None,
        data_owner_name: str = None,
        des: str = None,
        dim_relation_dtolist: List[main_models.GetFactTableResponseBodyDataAttributeListDimRelationDTOList] = None,
        dimension_id: int = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        has_child_dependence: bool = None,
        has_online: bool = None,
        hot_val: float = None,
        id: int = None,
        is_fk: bool = None,
        is_not_null: bool = None,
        is_physical: bool = None,
        is_pk: bool = None,
        is_repeat: bool = None,
        is_unique: bool = None,
        last_modifier: str = None,
        last_modifier_name: str = None,
        model_id: int = None,
        name: str = None,
        ops_owner: str = None,
        ops_owner_name: str = None,
        owner: str = None,
        owner_name: str = None,
        partition_seq: int = None,
        partition_type: int = None,
        recommend: bool = None,
        remark: str = None,
        status: int = None,
        table: str = None,
        tenant_id: int = None,
        type: int = None,
    ):
        # The data type of the field.
        self.attribute_data_type = attribute_data_type
        # Indicates whether the field is a partition field.
        self.attribute_is_partition = attribute_is_partition
        # The calculation logic of the field.
        self.attribute_logic = attribute_logic
        # The scope of the field.
        self.attribute_scope = attribute_scope
        # The order of the field.
        self.attribute_seq = attribute_seq
        # The code of the attribute type.
        self.attribute_type = attribute_type
        # The ID of the business owner.
        self.biz_owner = biz_owner
        # The name of the business owner.
        self.biz_owner_name = biz_owner_name
        # The ID of the business activity to which the event belongs.
        self.biz_process_id = biz_process_id
        # The Chinese name of the field.
        self.cn = cn
        # The ID of the data owner.
        self.data_owner = data_owner
        # The name of the data owner.
        self.data_owner_name = data_owner_name
        # The description of the field.
        self.des = des
        # The list of dimension association information for the field.
        self.dim_relation_dtolist = dim_relation_dtolist
        # The dimension ID.
        self.dimension_id = dimension_id
        # The creation time.
        self.gmt_create = gmt_create
        # The last modification time.
        self.gmt_modified = gmt_modified
        # Indicates whether a downstream dependency exists.
        self.has_child_dependence = has_child_dependence
        # Indicates whether online attributes exist.
        self.has_online = has_online
        # The popularity of the field.
        self.hot_val = hot_val
        # The ID of the field.
        self.id = id
        # Indicates whether the field is a foreign key.
        self.is_fk = is_fk
        # Indicates whether the field has a non-null constraint.
        self.is_not_null = is_not_null
        # Indicates whether the field is a physical field.
        self.is_physical = is_physical
        # Indicates whether the field is a primary key.
        self.is_pk = is_pk
        # Indicates whether the field is duplicated with the parent dimension.
        self.is_repeat = is_repeat
        # Indicates whether the field has a unique constraint.
        self.is_unique = is_unique
        # The ID of the last modifier.
        self.last_modifier = last_modifier
        # The name of the last modifier.
        self.last_modifier_name = last_modifier_name
        # The ID of the model to which the field belongs.
        self.model_id = model_id
        # The English name of the field.
        self.name = name
        # The ID of the O&M owner.
        self.ops_owner = ops_owner
        # The name of the O&M owner.
        self.ops_owner_name = ops_owner_name
        # The ID of the owner.
        self.owner = owner
        # The name of the owner.
        self.owner_name = owner_name
        # The partition sequence.
        self.partition_seq = partition_seq
        # The time partition type.
        self.partition_type = partition_type
        # Indicates whether the field is a recommended field.
        self.recommend = recommend
        # The remark of the field.
        self.remark = remark
        # The validation status of the field.
        self.status = status
        # The name of the source table.
        self.table = table
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id
        # The dimension attribute type.
        self.type = type

    def validate(self):
        if self.dim_relation_dtolist:
            for v1 in self.dim_relation_dtolist:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_data_type is not None:
            result['AttributeDataType'] = self.attribute_data_type

        if self.attribute_is_partition is not None:
            result['AttributeIsPartition'] = self.attribute_is_partition

        if self.attribute_logic is not None:
            result['AttributeLogic'] = self.attribute_logic

        if self.attribute_scope is not None:
            result['AttributeScope'] = self.attribute_scope

        if self.attribute_seq is not None:
            result['AttributeSeq'] = self.attribute_seq

        if self.attribute_type is not None:
            result['AttributeType'] = self.attribute_type

        if self.biz_owner is not None:
            result['BizOwner'] = self.biz_owner

        if self.biz_owner_name is not None:
            result['BizOwnerName'] = self.biz_owner_name

        if self.biz_process_id is not None:
            result['BizProcessId'] = self.biz_process_id

        if self.cn is not None:
            result['Cn'] = self.cn

        if self.data_owner is not None:
            result['DataOwner'] = self.data_owner

        if self.data_owner_name is not None:
            result['DataOwnerName'] = self.data_owner_name

        if self.des is not None:
            result['Des'] = self.des

        result['DimRelationDTOList'] = []
        if self.dim_relation_dtolist is not None:
            for k1 in self.dim_relation_dtolist:
                result['DimRelationDTOList'].append(k1.to_map() if k1 else None)

        if self.dimension_id is not None:
            result['DimensionId'] = self.dimension_id

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.has_child_dependence is not None:
            result['HasChildDependence'] = self.has_child_dependence

        if self.has_online is not None:
            result['HasOnline'] = self.has_online

        if self.hot_val is not None:
            result['HotVal'] = self.hot_val

        if self.id is not None:
            result['Id'] = self.id

        if self.is_fk is not None:
            result['IsFk'] = self.is_fk

        if self.is_not_null is not None:
            result['IsNotNull'] = self.is_not_null

        if self.is_physical is not None:
            result['IsPhysical'] = self.is_physical

        if self.is_pk is not None:
            result['IsPk'] = self.is_pk

        if self.is_repeat is not None:
            result['IsRepeat'] = self.is_repeat

        if self.is_unique is not None:
            result['IsUnique'] = self.is_unique

        if self.last_modifier is not None:
            result['LastModifier'] = self.last_modifier

        if self.last_modifier_name is not None:
            result['LastModifierName'] = self.last_modifier_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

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

        if self.partition_seq is not None:
            result['PartitionSeq'] = self.partition_seq

        if self.partition_type is not None:
            result['PartitionType'] = self.partition_type

        if self.recommend is not None:
            result['Recommend'] = self.recommend

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.status is not None:
            result['Status'] = self.status

        if self.table is not None:
            result['Table'] = self.table

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDataType') is not None:
            self.attribute_data_type = m.get('AttributeDataType')

        if m.get('AttributeIsPartition') is not None:
            self.attribute_is_partition = m.get('AttributeIsPartition')

        if m.get('AttributeLogic') is not None:
            self.attribute_logic = m.get('AttributeLogic')

        if m.get('AttributeScope') is not None:
            self.attribute_scope = m.get('AttributeScope')

        if m.get('AttributeSeq') is not None:
            self.attribute_seq = m.get('AttributeSeq')

        if m.get('AttributeType') is not None:
            self.attribute_type = m.get('AttributeType')

        if m.get('BizOwner') is not None:
            self.biz_owner = m.get('BizOwner')

        if m.get('BizOwnerName') is not None:
            self.biz_owner_name = m.get('BizOwnerName')

        if m.get('BizProcessId') is not None:
            self.biz_process_id = m.get('BizProcessId')

        if m.get('Cn') is not None:
            self.cn = m.get('Cn')

        if m.get('DataOwner') is not None:
            self.data_owner = m.get('DataOwner')

        if m.get('DataOwnerName') is not None:
            self.data_owner_name = m.get('DataOwnerName')

        if m.get('Des') is not None:
            self.des = m.get('Des')

        self.dim_relation_dtolist = []
        if m.get('DimRelationDTOList') is not None:
            for k1 in m.get('DimRelationDTOList'):
                temp_model = main_models.GetFactTableResponseBodyDataAttributeListDimRelationDTOList()
                self.dim_relation_dtolist.append(temp_model.from_map(k1))

        if m.get('DimensionId') is not None:
            self.dimension_id = m.get('DimensionId')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('HasChildDependence') is not None:
            self.has_child_dependence = m.get('HasChildDependence')

        if m.get('HasOnline') is not None:
            self.has_online = m.get('HasOnline')

        if m.get('HotVal') is not None:
            self.hot_val = m.get('HotVal')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IsFk') is not None:
            self.is_fk = m.get('IsFk')

        if m.get('IsNotNull') is not None:
            self.is_not_null = m.get('IsNotNull')

        if m.get('IsPhysical') is not None:
            self.is_physical = m.get('IsPhysical')

        if m.get('IsPk') is not None:
            self.is_pk = m.get('IsPk')

        if m.get('IsRepeat') is not None:
            self.is_repeat = m.get('IsRepeat')

        if m.get('IsUnique') is not None:
            self.is_unique = m.get('IsUnique')

        if m.get('LastModifier') is not None:
            self.last_modifier = m.get('LastModifier')

        if m.get('LastModifierName') is not None:
            self.last_modifier_name = m.get('LastModifierName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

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

        if m.get('PartitionSeq') is not None:
            self.partition_seq = m.get('PartitionSeq')

        if m.get('PartitionType') is not None:
            self.partition_type = m.get('PartitionType')

        if m.get('Recommend') is not None:
            self.recommend = m.get('Recommend')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetFactTableResponseBodyDataAttributeListDimRelationDTOList(DaraModel):
    def __init__(
        self,
        attribute_default_value: str = None,
        attribute_id: int = None,
        dim_id: int = None,
        have_denepency: bool = None,
        ref_biz_object_id: int = None,
        ref_dim_id: int = None,
        ref_dim_role: str = None,
        ref_dim_role_cn: str = None,
        ref_dimension_partition_mapping_type: str = None,
        relation_type: int = None,
        tenant_id: int = None,
    ):
        # The default value for the association.
        self.attribute_default_value = attribute_default_value
        # The ID of the logical attribute.
        self.attribute_id = attribute_id
        # The ID of the dimension to which it belongs.
        self.dim_id = dim_id
        # Indicates whether a dependency exists.
        self.have_denepency = have_denepency
        # The ID of the referenced business object.
        self.ref_biz_object_id = ref_biz_object_id
        # The ID of the referenced dimension.
        self.ref_dim_id = ref_dim_id
        # The associated dimension role.
        self.ref_dim_role = ref_dim_role
        # The Chinese name of the associated dimension role.
        self.ref_dim_role_cn = ref_dim_role_cn
        # The mapping method for the dimension partition.
        self.ref_dimension_partition_mapping_type = ref_dimension_partition_mapping_type
        # The handling method for unmatched associations.
        self.relation_type = relation_type
        # The ID of the tenant to which it belongs.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attribute_default_value is not None:
            result['AttributeDefaultValue'] = self.attribute_default_value

        if self.attribute_id is not None:
            result['AttributeId'] = self.attribute_id

        if self.dim_id is not None:
            result['DimId'] = self.dim_id

        if self.have_denepency is not None:
            result['HaveDenepency'] = self.have_denepency

        if self.ref_biz_object_id is not None:
            result['RefBizObjectId'] = self.ref_biz_object_id

        if self.ref_dim_id is not None:
            result['RefDimId'] = self.ref_dim_id

        if self.ref_dim_role is not None:
            result['RefDimRole'] = self.ref_dim_role

        if self.ref_dim_role_cn is not None:
            result['RefDimRoleCn'] = self.ref_dim_role_cn

        if self.ref_dimension_partition_mapping_type is not None:
            result['RefDimensionPartitionMappingType'] = self.ref_dimension_partition_mapping_type

        if self.relation_type is not None:
            result['RelationType'] = self.relation_type

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttributeDefaultValue') is not None:
            self.attribute_default_value = m.get('AttributeDefaultValue')

        if m.get('AttributeId') is not None:
            self.attribute_id = m.get('AttributeId')

        if m.get('DimId') is not None:
            self.dim_id = m.get('DimId')

        if m.get('HaveDenepency') is not None:
            self.have_denepency = m.get('HaveDenepency')

        if m.get('RefBizObjectId') is not None:
            self.ref_biz_object_id = m.get('RefBizObjectId')

        if m.get('RefDimId') is not None:
            self.ref_dim_id = m.get('RefDimId')

        if m.get('RefDimRole') is not None:
            self.ref_dim_role = m.get('RefDimRole')

        if m.get('RefDimRoleCn') is not None:
            self.ref_dim_role_cn = m.get('RefDimRoleCn')

        if m.get('RefDimensionPartitionMappingType') is not None:
            self.ref_dimension_partition_mapping_type = m.get('RefDimensionPartitionMappingType')

        if m.get('RelationType') is not None:
            self.relation_type = m.get('RelationType')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        return self

